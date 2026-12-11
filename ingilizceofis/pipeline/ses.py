"""İngilizceofis İKİ SESLİ seslendirme (Enes, 11 Aralık): ÖĞRENCİ = erkek, Türkçe, hata yapan · HOCA = kadın, öğreten
(Türkçe anlatır, İngilizce kalıpları doğru telaffuz eder). Bütün diyalog TEK istekte üretilir (eleven_v3 text-to-dialogue):
doğal akar, kredi az gider. Her satırın sesteki başlangıcı zaman.json'a yazılır, video buna göre render edilir.

Kullanım (anahtar SADECE ortam değişkeni; depoya/dosyaya ASLA yazılmaz):
  ELEVENLABS_API_KEY=... python3 ses.py sesler            -> Türkçe erkek/kadın ses adayları listesi (kredi harcamaz)
  ELEVENLABS_API_KEY=... python3 ses.py uret <klasör>     -> <klasör>/ses.mp3 + zaman.json  (icerik.json satırlarının 3. alanı söylenir)
  python3 ses.py mix <klasör> sessiz.mp4 cikti.mp4         -> ses + efektler + limiter (0 dBFS üstü örnek yok kontrolü)
Ses kimlikleri sesler.json'da ({"ogr": "...", "hoca": "..."}); Enes seçer."""
import base64, json, os, subprocess, sys, urllib.request, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "eleven_v3"
LEAD = 0.0           # Enes: video konuşmayla başlar, önde efekt/sessizlik yok
TAIL = 0.9           # son cümleden sonra kapanış bandı süresi
SFX = os.path.join(HERE, "..", "..", "sesler")


def api(path, body=None):
    key = os.environ["ELEVENLABS_API_KEY"]
    req = urllib.request.Request("https://api.elevenlabs.io" + path, data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.loads(r.read()), r.headers


def list_voices():
    for g in ("male", "female"):
        d, _ = api(f"/v1/shared-voices?page_size=15&language=tr&gender={g}&sort=usage_character_count_1y")
        print(f"\n== {g} ==")
        for v in d.get("voices", []):
            print(v["voice_id"], "|", v.get("name"), "|", v.get("accent"), "|", v.get("age"), "|", (v.get("description") or "")[:70],
                  "|", v.get("preview_url"))


def log(n, cost):
    with open(os.path.join(HERE, "kullanim.jsonl"), "a") as f:
        f.write(json.dumps({"tarih": datetime.date.today().isoformat(), "karakter": n, "kredi": cost}, ensure_ascii=False) + "\n")


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def uret(folder):
    V = json.load(open(os.path.join(HERE, "sesler.json")))
    c = json.load(open(os.path.join(folder, "icerik.json")))
    inputs = [{"text": r[2], "voice_id": V[r[0]]} for r in c["satirlar"]]
    out = os.path.join(folder, "ses.mp3")
    if os.path.exists(out):
        print("ses zaten var, yeniden üretilmedi (kredi)"); return
    n = sum(len(i["text"]) for i in inputs)
    try:
        d, h = api("/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", {"inputs": inputs, "model_id": MODEL})
        open(out, "wb").write(base64.b64decode(d["audio_base64"]))
        segs = d.get("voice_segments") or []
        starts = {}
        for s in segs:
            i = s.get("dialogue_input_index")
            if i is not None and i not in starts: starts[i] = s["start_time_seconds"]
        if len(starts) < len(inputs):  # yedek: hizalamadan karakter konumuyla
            al = d["alignment"]["character_start_times_seconds"]; pos = 0
            for i, inp in enumerate(inputs):
                starts.setdefault(i, al[min(pos, len(al) - 1)]); pos += len(inp["text"]) + 1
        st = [starts[i] for i in range(len(inputs))]
        log(n, h.get("character-cost"))
    except urllib.error.HTTPError as e:
        print("diyalog uç noktası olmadı:", e.code, e.read()[:300]); raise
    total = dur(out)
    z = [round(LEAD + s, 2) for s in st]; z[0] = 0.0
    z.append(round(LEAD + total + TAIL, 2))
    json.dump(z, open(os.path.join(folder, "zaman.json"), "w"))
    print("ses", round(total, 2), "sn · video", z[-1], "sn · satır başları", z[:-1])


def sikistir(folder, hiz=1.2, max_es=0.12):
    """Enes (11 Aralık): "mesajlar pat pat gelsin", 15-20 sn. Sesi YENİDEN ÜRETMEDEN: cümle aralarındaki ve içindeki
    0,15 sn'den uzun sessizlikleri max_es'e indirir, sonra perdeyi bozmadan hız (atempo) uygular. ses_kurgu.wav + zaman.json
    (orijinal zaman zaman_ham.json olarak saklanır)."""
    import re
    src = os.path.join(folder, "ses.mp3"); zp = os.path.join(folder, "zaman.json"); zh = os.path.join(folder, "zaman_ham.json")
    if not os.path.exists(zh): os.replace(zp, zh)
    z = json.load(open(zh)); total = dur(src)
    r = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-38dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    sil = [(a, b) for a, b in zip(st, en)]
    # konuşma parçaları (her sessizlikten max_es/2 kenar payı bırak)
    keep, cur = [], 0.0
    for a, b in sil:
        a2 = max(cur, a + max_es / 2); 
        if a2 > cur: keep.append((cur, a2))
        cur = max(cur, b - max_es / 2)
    keep.append((cur, total))
    def mapt(t):  # orijinal ses zamanı -> kırpılmış ses zamanı
        out = 0.0
        for a, b in keep:
            if t <= a: return out
            if t < b: return out + (t - a)
            out += b - a
        return out
    sel = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in keep)
    outp = os.path.join(folder, "ses_kurgu.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af",
                    f"aselect='{sel}',asetpts=N/SR/TB,atempo={hiz}", "-ar", "44100", outp], check=True)
    new = [0.0] + [round(LEAD + mapt(t - LEAD) / hiz, 2) for t in z[1:-1]]
    new.append(round(LEAD + dur(outp) + TAIL, 2))
    json.dump(new, open(zp, "w"))
    print("kırpılmış+hızlı ses", round(dur(outp), 2), "sn · video", new[-1], "sn · satır başları", new[:-1])


def mix(folder, video, outp, muzik=None):
    z = json.load(open(os.path.join(folder, "zaman.json"))); c = json.load(open(os.path.join(folder, "icerik.json")))
    sk = os.path.join(folder, "ses_kurgu.wav")
    ins = ["-i", video, "-i", sk if os.path.exists(sk) else os.path.join(folder, "ses.mp3")]
    flt = [f"[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,adelay={int(LEAD*1000)}|{int(LEAD*1000)}[v]"]
    k = 2; lab = ["[v]"]
    ev = [(t, "pop.mp3", 0.25) for t in z[1:-1]] + [(z[int(i)], "vuus.mp3", 0.25) for i in c["kartlar"] if z[int(i)] > 0.5]  # ilk saniyede efekt yok
    for t, f, vol in ev:
        p = os.path.join(SFX, f)
        if not os.path.exists(p): continue
        ins += ["-i", p]; d = int(t * 1000); flt.append(f"[{k}:a]adelay={d}|{d},volume={vol}[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik and os.path.exists(muzik):
        # müzik (Enes: 'aura'): ses konuşurken kısılır (sidechain), başta/sonda yumuşak geçiş
        ins += ["-i", muzik]; mi = k; k += 1
        flt[0] = flt[0].replace("[v]", "[v0]") + ";[v0]asplit=2[v][vsc]"
        flt.append(f"[{mi}:a]atrim=0:{z[-1]},asetpts=N/SR/TB,volume=0.32,afade=t=in:d=0.6,afade=t=out:st={max(0, z[-1]-1.2)}:d=1.2[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{z[-1]},"
               "loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", outp], check=True)
    # 0 dBFS üstü örnek kontrolü
    r = subprocess.run(["ffmpeg", "-i", outp, "-af", "astats=metadata=0", "-f", "null", "-"], capture_output=True, text=True).stderr
    peak = [l for l in r.splitlines() if "Peak level dB" in l]
    print("ok", outp, round(dur(outp), 2), "sn ·", peak[-1].strip() if peak else "")


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sesler": list_voices()
    elif a[1] == "uret": uret(a[2])
    elif a[1] == "mix": mix(a[2], a[3], a[4], a[5] if len(a) > 5 else None)
    elif a[1] == "sikistir": sikistir(a[2], float(a[3]) if len(a) > 3 else 1.2)
