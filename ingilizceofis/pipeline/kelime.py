"""İngilizceofis KELİME TESTİ formatı (Enes, 11 Aralık 19:27: 'hikayeli ENGLISH' 20 kelime referansı -> kelimeleri değiştir, bizim formata uyarla).
Tahta + kız öğretmen + KK başlık dili. Her kelime: hoca İngilizcesini söyler, tahtaya büyük yeşil yazılır, 3-2-1 geri sayım (tik),
hoca Türkçesini söyler, pembe kalemle yazılır; kelime alttaki listeye iner (izleyici skoru sayar). Sonda 'KAÇINI BİLDİN? __/20'.
icerik.json: satirlar = giriş satırları + (EN, TR) çiftleri + kapanış; kelimeler = [[en, tr], ...]. Ses tek istek (ses.py uret).
Kullanım: python3 kelime.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=0.5,9 ile kare önizleme)"""
import json, math, os, re, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import tahta as T
from tahta import KX, W, H, FPS, ease, dur, glow_text, girl, wall, BX0, BY0, BX1, BY1, GRN, PNK, ACC, HAND, FIRA, SFX, F

SAYIM = 3.0      # her kelimeye 3 sn
ARA_TR_EN = 0.45  # Türkçe cevaptan sonraki kelimeye geçiş
BCX = (BX0 + BX1) / 2


def chunks_of(src):
    total = dur(src)
    r = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-38dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    ch, cur = [], 0.0
    for a, b in zip(st, en):
        if a > cur + .05: ch.append((cur, a))
        cur = b
    if total > cur + .05: ch.append((cur, total))
    return ch


def audio(folder, n, SAYIM=SAYIM, drop=None, sira=None):
    """giriş parçaları + 2n kelime parçası + kapanış; EN->TR arası tam SAYIM sn (geri sayım)"""
    src = os.path.join(folder, "ses.mp3"); ch = chunks_of(src)
    n_intro = int(os.environ.get("N_INTRO", "0")) or None
    # giriş/kapanış: kelime parçaları kısa ve düzenli; giriş = ilk uzun cümle parçaları. Kapanış sayısı = kalan.
    if n_intro is None:
        # kelime satır başları zaman.json'da: ilk kelime satırının başından önce bitenler giriştir
        z = json.load(open(os.path.join(folder, "zaman.json")))
        t1 = z["starts"][1] if isinstance(z, dict) else z[1]
        n_intro = sum(1 for a, b in ch if (a + b) / 2 < t1 - 0.1)
    n_out = len(ch) - n_intro - 2 * n
    assert n_out >= 1, (len(ch), n_intro, n)
    # sesi yeniden üretmeden düzenleme (kredi yok): giriş parçası atla, kelime sırasını değiştir
    if drop or sira:
        intro_c = [x for j, x in enumerate(ch[:n_intro]) if j not in (drop or [])]
        pairs = [ch[n_intro + 2 * i: n_intro + 2 * i + 2] for i in range(n)]
        if sira: pairs = [pairs[i] for i in sira]
        ch = intro_c + [x for pr in pairs for x in pr] + ch[n_intro + 2 * n:]
        n_intro = len(intro_c)
    plan, t = [], 0.0
    items, newt = [], []
    for i, (a, b) in enumerate(ch):
        if i:
            k = i - n_intro
            if 0 <= k < 2 * n: gap = SAYIM if k % 2 == 1 else (0.35 if k == 0 else ARA_TR_EN)
            elif k == 2 * n: gap = 0.6
            else: gap = min(0.3, a - ch[i - 1][1])
            items.append(("sil", gap)); t += gap
        items.append(("seg", a, b)); newt.append((t, t + b - a)); t += b - a
    flt, parts = [], []
    for k, it in enumerate(items):
        if it[0] == "seg": flt.append(f"[0:a]atrim={it[1]:.3f}:{it[2]:.3f},asetpts=N/SR/TB[s{k}]")
        else: flt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{it[1]:.3f}[s{k}]")
        parts.append(f"[s{k}]")
    flt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[a]")
    out = os.path.join(folder, "ses_kelime.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", ";".join(flt), "-map", "[a]", "-ac", "1", "-ar", "44100", out], check=True)
    words = [(newt[n_intro + 2 * i], newt[n_intro + 2 * i + 1]) for i in range(n)]
    return out, newt[:n_intro], words, newt[n_intro + 2 * n:], dur(out)


def ring(img, cx, cy, num, frac, a=1.0):
    col = {3: (60, 200, 110), 2: (255, 170, 40), 1: (230, 60, 60)}[num]
    L = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((20, 20, 200, 200), fill=(30, 32, 32), outline=(70, 70, 74), width=10)
    d.arc((20, 20, 200, 200), -90, -90 + 360 * frac, fill=col, width=14)
    f = KX.B(110); s = str(num); d.text((110 - d.textlength(s, font=f) / 2, 42), s, font=f, fill=(246, 234, 214))
    if a < 1: L.putalpha(Image.fromarray((np.asarray(L.getchannel("A")) * a).astype(np.uint8)))
    img.alpha_composite(L, (int(cx - 110), int(cy - 110)))


def ctext(d, cx, y, s, f, fill):
    d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    WD = c["kelimeler"]; n = len(WD); sira = c.get("sira")
    if sira: WD = [WD[i] for i in sira]
    SR_ = float(c.get("sure", SAYIM)); audio_p, intro, words, outro, AT = audio(folder, n, SR_, c.get("giris_atla"), sira)
    TT = round(AT + 1.2, 2)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    ENV = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(ENV) or 1; ENV = [min(1, v / (m * .55)) for v in ENV] + [0] * 400
    BG = wall()
    fBig = F(HAND, 128); fAns = F(HAND, 100); fQ = F(FIRA, 36)
    # alt liste: 2 sütun x 10
    LY0, LH = 905, 54; NC = 1 if n <= 10 else 2; colw = (BX1 - BX0 - 80) / NC
    SORU = c.get("soru", "Türkçesi ne?"); MAXW = BX1 - BX0 - 70
    fL = F(HAND, 34)
    dd = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    while max(dd.textlength(e + "  " + t, font=fL) for e, t in WD) > colw - 10: fL = F(HAND, fL.size - 1)
    fr = "/tmp/kelime_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(N)
    rr = random.Random(5); blinks = sorted(rr.uniform(0, TT) for _ in range(int(TT / 3)))
    sfx = []
    for (e0, e1), (t0, t1) in words:
        for k in range(int(SR_)): sfx.append((e1 + k, "tick.mp3", .45))
        sfx.append((t0, "marker.mp3", .3))
    for i in idxs:
        t = i / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
        cur = max([k for k, ((e0, e1), _) in enumerate(words) if t >= e0 - 0.05], default=-1)
        done = sum(1 for (_, (t0, t1)) in words if t >= t1 + 0.6)
        # sayaç + ilerleme çubuğu
        shown = cur + 1 if cur >= 0 else 0
        chip = f"{max(1, shown)} / {n}"; fc = KX.B(46)
        d.rounded_rectangle((BX0 + 40, BY0 + 30, BX0 + 70 + d.textlength(chip, font=fc), BY0 + 88), 18, fill=(246, 234, 214))
        d.text((BX0 + 55, BY0 + 32), chip, font=fc, fill=(34, 24, 20))
        bx0, bx1, by = BX0 + 200, BX1 - 40, BY0 + 52
        d.rounded_rectangle((bx0, by, bx1, by + 14), 7, fill=(60, 62, 64))
        pr = (done + (0 if cur < done else 0)) / n
        if pr > 0: d.rounded_rectangle((bx0, by, bx0 + (bx1 - bx0) * pr, by + 14), 7, fill=ACC)
        hand = None
        if cur >= 0 and cur < n:
            en, tr = WD[cur]; (e0, e1), (t0, t1) = words[cur]
            vis_end = t1 + 0.6
            if t < vis_end + 0.25:
                fade = 1 - ease((t - vis_end) / .25) if t > vis_end else 1
                k = KX.back((t - e0 + .05) / .3)
                fBig = F(HAND, 128)
                while dd.textlength(en, font=fBig) > MAXW: fBig = F(HAND, fBig.size - 4)
                L = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); glow_text(L, (BCX - dd.textlength(en, font=fBig) / 2, 40), en, fBig, GRN)
                if k != 1 or fade < 1:
                    sc = max(.05, k); L2 = L.resize((max(1, int(W * sc)), max(1, int(260 * sc))), Image.LANCZOS)
                    if fade < 1: L2.putalpha(Image.fromarray((np.asarray(L2.getchannel("A")) * fade).astype(np.uint8)))
                    img.alpha_composite(L2, (int(BCX - BCX * sc), int(BY0 + 130 + 130 * (1 - sc))))
                else:
                    img.alpha_composite(L, (0, BY0 + 130))
                d = ImageDraw.Draw(img)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text((BCX - dd.textlength(SORU, font=fQ) / 2, BY0 + 345), SORU, font=fQ, fill=(220, 215, 205, int(255 * fade)))
                img.alpha_composite(lay); d = ImageDraw.Draw(img)
                if e1 <= t < t0:
                    q = t - e1; num = int(SR_) - int(min(SR_ - .001, q)); frac = 1 - (q % 1)
                    ring(img, BCX, BY0 + 520, num, frac)
                elif t >= t0:
                    rv = min(1, (t - t0 + .05) / max(.35, (t1 - t0) * .9))
                    fAns = F(HAND, 100)
                    while dd.textlength(tr, font=fAns) > MAXW: fAns = F(HAND, fAns.size - 4)
                    tw = dd.textlength(tr, font=fAns); x0 = BCX - tw / 2
                    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                    xe = glow_text(lay, (x0, BY0 + 450), tr, fAns, PNK, rv)
                    if fade < 1: lay.putalpha(Image.fromarray((np.asarray(lay.getchannel("A")) * fade).astype(np.uint8)))
                    img.alpha_composite(lay); d = ImageDraw.Draw(img)
                    if rv < 1: hand = (min(xe, BX1 - 60), BY0 + 510)
        if cur < 0 and intro:  # giriş: tahtada kuralı yaz (ölü an olmasın)
            for j, (txt, size, col, y) in enumerate([(c.get("birim", f"{n} KELİME"), 150, ACC, BY0 + 190), ("HER BİRİNE", 80, KX.CREAM, BY0 + 370), (f"{int(SR_)} SANİYE", 130, PNK, BY0 + 450)]):
                st = intro[min(j, len(intro) - 1)][0] + (0.0 if j < 2 else 0.4)
                if t >= st:
                    k = KX.back((t - st) / .3); f = KX.B(int(size * max(.05, k)))
                    ctext(d, BCX, y + size * (1 - k) / 2, txt, f, col)
        # ayraç + biriken liste
        d.line((BX0 + 40, LY0 - 30, BX1 - 40, LY0 - 30), fill=(90, 90, 94), width=3)
        for j in range(max(0, done - 20), done):  # 20'den fazlaysa son 20
            en, tr = WD[j]; col, row = divmod(j - max(0, done - 20), 10)
            x = BX0 + 45 + col * (colw + 10); y = LY0 + row * LH
            ka = ease((t - words[j][1][1] - .6) / .3)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.text((x, y + (1 - ka) * 20), en, font=fL, fill=GRN + (int(255 * ka),))
            ld.text((x + ld.textlength(en + "  ", font=fL), y + (1 - ka) * 20), tr, font=fL, fill=PNK + (int(255 * ka),))
            img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        env = ENV[min(i, len(ENV) - 1)]
        img.alpha_composite(girl(min(1, env * 1.7), any(0 <= t - b < .12 for b in blinks), hand, t))
        # KK başlıkları
        if t < 3.2:
            KX.slide(img, 40, c["ust"], KX.B(104), KX.CREAM, t, 0, 1)
            hs = 112
            while KX._D.textlength(c["kanca_ekran"], font=KX.B(hs)) > 900: hs -= 4
            KX.hook_box(img, 165, c["kanca_ekran"], t, size=hs, shake=(0.5, 0.8))
        else:
            KX.slide(img, 70, c["ust"], KX.B(96), KX.CREAM, t - 3.2, 0, -1)
        if outro and t >= outro[0][0] - 0.3:
            lo = t - outro[0][0] + 0.3
            KX.hook_box(img, 1515, "KAÇINI BİLDİN?", lo + 1.0, size=120, shake=(1.1, 1.4))
            KX.slide(img, 1690, f"SKORUN: __ / {n}", KX.B(64), KX.CREAM, lo, .25, 1)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme"); return
    vid = "/tmp/kelime_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    # sesler: tikler + kalemler tek parça (az girdi) -> python'da float karıştır
    sr = 44100; base = np.zeros(int((TT + 1) * sr), np.float32)
    def load(p):
        r_ = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-t", "0.9", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
        return np.frombuffer(r_, np.float32)
    cache = {}
    for (tt, f, vol) in sfx:
        if f not in cache: cache[f] = load(SFX + f)
        s = cache[f]; k = int(tt * sr); base[k:k + len(s)] += s[:len(base) - k] * vol
    sfxw = "/tmp/kelime_sfx.wav"
    import wave
    with wave.open(sfxw, "wb") as w_:
        w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr); w_.writeframes((np.clip(base, -1, 1) * 32767).astype(np.int16).tobytes())
    ins = ["-i", vid, "-i", audio_p, "-i", sfxw]
    flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,alimiter=limit=0.9:level=false,asplit=2[v][vsc]"]
    lab = ["[v]", "[2:a]"]
    if muzik:
        ins += ["-stream_loop", "-1", "-i", muzik]
        flt.append(f"[3:a]atrim=0:{TT},asetpts=N/SR/TB,volume=0.28,afade=t=out:st={TT - 1.2}:d=1.2[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{TT},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
