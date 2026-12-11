"""İngilizceofis "TÜRKÇE KAFAYLA İNGİLİZCE + 3 SANİYEDE SÖYLE" formatı (Enes, 11 Aralık: 1 ve 3 numaralı fikirler; sayfa ileride
özel ders satacak -> izleyiciye "buradan her gün bilgi alıyorum" alışkanlığı + öğretmen otoritesi).
Akış (her kalıp için): öğrenci Türkçe kafayla birebir çevirir (komik canlandırma + buzzer) -> hoca soruyu sorar ->
3-2-1 sayaç (tik sesi; izleyici kafasından cevap verir) -> doğrusu pat diye gelir (ding + parıltı) + tek cümle kural.
Ekran: tek odak, her 0,5-1 sn'de bir şey değişir; gerçek ses efektleri. Ses: ses.py uret + sikistir, sonra burada sayaç boşlukları eklenir.
Kullanım: python3 quiz.py <klasör> <cikti.mp4> [muzik.mp3]"""
import json, math, os, subprocess, sys, random
from PIL import Image, ImageDraw
import reel as R
import sahne as S

W, H, FPS = 1080, 1920, 30
FD = R.FD; S.FD = FD
BEBAS = FD + "bebas-neue.ttf"; FIRA = R.FIRA; FIRA_B = R.FIRA_B
CREAM = (246, 241, 232); TEAL = (16, 108, 110); COR = (226, 92, 66); RED = (206, 44, 44); GRN = (30, 140, 90); INK = (30, 30, 30)
SFX = "/home/claude/sfx/"
GAP = 2.1  # sayaç süresi (3-2-1)
PAD = 0.35  # satırlar arası nefes
PAD_HATA = 0.75  # öğrencinin hatalı cümlesinden sonra (buzzer + şaşkınlık)


def F(p, s): return R.F(p, s)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):  # hafif taşan giriş
    x = max(0, min(1, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def build_audio(folder, c):
    """ses_kurgu.wav'a sayaç boşluklarını ekler -> ses_quiz.wav; satır başları + sayaç başları"""
    z = json.load(open(os.path.join(folder, "zaman.json")))
    starts = z[:-1]; src = os.path.join(folder, "ses_kurgu.wav"); total = dur(src)
    # Enes (11 Aralık): "cümleler birbirine giriyor" -> her satır arasına nefes (PAD), öğrenci hatasından sonra
    # buzzer payı (PAD_HATA), sayaç satırlarından sonra GAP. Ses yeniden üretilmez, sadece araya sessizlik girer.
    ins = ["-i", src]; flt = []; parts = []; t0 = 0.0; k = 0
    gaps = {}
    for i in range(1, len(starts)):
        g = PAD
        if c["satirlar"][i - 1][0] == "ogr": g = PAD_HATA
        if (i - 1) in c["sayac_sonra"]: g = GAP
        gaps[i] = g
    for i in range(1, len(starts)):
        cu = starts[i]
        flt.append(f"[0:a]atrim={t0}:{cu},asetpts=N/SR/TB[p{k}]"); parts.append(f"[p{k}]")
        flt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gaps[i]}[g{k}]"); parts.append(f"[g{k}]"); t0 = cu; k += 1
    flt.append(f"[0:a]atrim={t0}:{total},asetpts=N/SR/TB[pe]"); parts.append("[pe]")
    flt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[a]")
    out = os.path.join(folder, "ses_quiz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "[a]", "-ac", "1", "-ar", "44100", out], check=True)
    new, sayac, acc = [], [], 0.0
    for i, s in enumerate(starts):
        if i: acc += gaps[i]
        new.append(round(s + acc, 2))
        if (i - 1) in c["sayac_sonra"] and i: sayac.append(round(s + acc - GAP, 2))
    T = round(dur(out) + 1.2, 2)
    return new, sayac, T, out


# ---------- çizim yardımcıları ----------
def title_box(img, txt, y, a=1.0, size=78):
    d = ImageDraw.Draw(img); f = F(BEBAS, size); t = "“" + txt + "”"; tw = d.textlength(t, font=f)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(((W - tw) / 2 - 34, y, (W + tw) / 2 + 34, y + size + 30), 26, fill=(255, 255, 255, int(255 * a)))
    ld.text(((W - tw) / 2, y + 12), t, font=f, fill=(15, 15, 15, int(255 * a))); img.alpha_composite(lay)


def big_text(img, txt, cy, col, size=150, scale=1.0, rot=0, maxw=980):
    d0 = ImageDraw.Draw(Image.new("RGB", (8, 8))); f = F(BEBAS, size)
    while d0.textlength(txt, font=f) > maxw and f.size > 60: f = F(BEBAS, f.size - 6)
    tw = d0.textlength(txt, font=f)
    L = Image.new("RGBA", (int(tw + 40), int(f.size * 1.25)), (0, 0, 0, 0)); ImageDraw.Draw(L).text((20, 0), txt, font=f, fill=col)
    if scale != 1: L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))), Image.BICUBIC)
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(W / 2 - L.width / 2), int(cy - L.height / 2)))


def bubble_big(img, txt, cx, cy, col, k, strike=False):
    S_ = S.speech(txt, False if strike else (True if col == GRN else None), 120, max_w=900)
    s = (0.5 + 0.5 * back(k)) * 1.45
    S2 = S_.resize((max(1, int(S_.width * s)), max(1, int(S_.height * s))), Image.BICUBIC)
    img.alpha_composite(S2, (int(cx - S2.width / 2), int(cy - S2.height / 2)))


def red_x(img, cx, cy, k):
    if k <= 0: return
    s = 1.6 - 0.6 * ease(k); r = 150 * s; d = ImageDraw.Draw(img)
    for sgn in (1, -1):
        d.line((cx - r, cy - sgn * r, cx + r, cy + sgn * r), fill=RED, width=int(34 * s))


def plate(img, cx, cy, full=1.0, heart=0.0):
    d = ImageDraw.Draw(img)
    d.ellipse((cx - 230, cy - 70, cx + 230, cy + 70), fill=(255, 255, 255), outline=S.OUTL, width=6)
    d.ellipse((cx - 160, cy - 44, cx + 160, cy + 44), outline=(220, 214, 204), width=4)
    if full > 0:
        rr = random.Random(2)
        for i in range(int(14 * full)):
            x = cx + rr.uniform(-120, 120); y = cy + rr.uniform(-30, 20)
            d.ellipse((x - 30, y - 18, x + 30, y + 18), fill=rr.choice([(220, 120, 60), (240, 200, 90), (120, 170, 80)]), outline=S.OUTL, width=3)
    if heart > 0:
        s = 60 * back(heart); hy = cy - 150 - 30 * heart
        d.ellipse((cx - s, hy - s * .6, cx, hy + s * .4), fill=COR); d.ellipse((cx, hy - s * .6, cx + s, hy + s * .4), fill=COR)
        d.polygon([(cx - s * .98, hy), (cx + s * .98, hy), (cx, hy + s * 1.1)], fill=COR)


def health_hand(img, cx, cy, fill, t):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - 90, cy - 40, cx + 90, cy + 190), 60, fill=S.SKIN, outline=S.OUTL, width=6)  # avuç
    for i, (fx, fh) in enumerate([(-70, 150), (-25, 190), (20, 180), (62, 140)]):
        d.rounded_rectangle((cx + fx - 22, cy - fh, cx + fx + 22, cy - 10), 22, fill=S.SKIN, outline=S.OUTL, width=6)
    d.rounded_rectangle((cx + 80, cy + 20, cx + 150, cy + 70), 25, fill=S.SKIN, outline=S.OUTL, width=6)  # başparmak
    # sağlık barı
    bx0, by0 = cx - 210, cy - 300
    d.rounded_rectangle((bx0, by0, bx0 + 420, by0 + 60), 30, fill=(255, 255, 255), outline=S.OUTL, width=6)
    d.rounded_rectangle((bx0 + 8, by0 + 8, bx0 + 8 + 404 * fill, by0 + 52), 24, fill=GRN)
    f = F(BEBAS, 46); d.text((bx0 + 150, by0 + 8), f"HP {int(100 * fill)}", font=f, fill=INK)
    rr = random.Random(int(t * 6))
    for i in range(5):  # yükselen artılar
        ph = (t * 1.3 + i * .21) % 1; x = cx - 160 + i * 80; y = cy - 60 - ph * 220
        a = int(255 * (1 - ph)); lay = Image.new("RGBA", (60, 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rectangle((24, 6, 36, 54), fill=GRN + (a,)); ld.rectangle((6, 24, 54, 36), fill=GRN + (a,))
        img.alpha_composite(lay, (int(x), int(y)))


def thermometer(img, cx, cy, t):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - 26, cy - 200, cx + 26, cy + 60), 26, fill=(255, 255, 255), outline=S.OUTL, width=6)
    lvl = 0.6 + 0.3 * (0.5 + 0.5 * math.sin(t * 4))
    d.rounded_rectangle((cx - 12, cy + 40 - 220 * lvl, cx + 12, cy + 50), 12, fill=RED)
    d.ellipse((cx - 50, cy + 30, cx + 50, cy + 130), fill=RED, outline=S.OUTL, width=6)


def countdown(img, lt, label):
    n = 3 - int(lt / (GAP / 3)); n = max(1, n); frac = (lt % (GAP / 3)) / (GAP / 3)
    d = ImageDraw.Draw(img); cx, cy = W / 2, 900; r = 300
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 100, 100), width=34)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * (1 - lt / GAP), fill=COR, width=34)
    s = 1.35 - 0.35 * ease(frac / 0.25)
    big_text(img, str(n), cy, (250, 244, 232), size=int(420 * s))
    title_box(img, label, 300, 1.0, 100)
    big_text(img, "3 SANİYEDE SÖYLE", 1330, (250, 244, 232), size=110)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    st, say, T, audio = build_audio(folder, c)
    # ses zarfı (ağız ve vurgu için)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    import numpy as np
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    ENV = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(ENV) or 1; ENV = [min(1, v / (m * .6)) for v in ENV] + [0] * 200
    fr = "/tmp/quiz_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(T * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    sfx = []  # (zaman, dosya, ses)
    for k_, s0 in enumerate(say):
        for q in range(3): sfx.append((s0 + q * GAP / 3, "tick_kisa", .6))
    for i_ in (0, 4): sfx.append((st[i_ + 1] - PAD_HATA + 0.1, "buzz.mp3", .4))
    for i_ in (3, 6): sfx.append((st[i_] - 0.3, "dogru.mp3", .35)); sfx.append((st[i_] - 0.25, "parilti.mp3", .25))
    for i_ in (2, 5): sfx.append((st[i_], "vuus.mp3", .35))
    for i in idxs:
        t = i / FPS
        env = ENV[min(i, len(ENV) - 1)]
        cur = max([j for j, s in enumerate(st) if s <= t] or [0])
        inc = [k for k, s0 in enumerate(say) if s0 <= t < s0 + GAP]
        lt = t - st[cur]
        BGC = (20, 70, 72) if inc else {0: (252, 226, 216), 1: (252, 226, 216), 4: (252, 226, 216), 2: TEAL, 5: TEAL, 3: (212, 238, 220), 6: (212, 238, 220)}[cur]
        img = Image.new("RGBA", (W, H), BGC + (255,))
        if inc:
            countdown(img, t - say[inc[0]], ["ELİNİZE SAĞLIK", "GEÇMİŞ OLSUN"][inc[0]])
        elif cur == 0:  # kanca: öğrenci birebir çeviri
            title_box(img, c["kanca_ekran"], 180, 1.0, 92)
            P, _ = S.person("ev", "wave", min(1, env * 1.6), look=1)
            P = P.resize((int(P.width * 2.0), int(P.height * 2.0))); img.alpha_composite(P, (W // 2 - P.width // 2 - 120, 620 + int(math.sin(t * 3) * 6)))
            bubble_big(img, "HEALTH TO YOUR HAND!", W / 2, 470, INK, 1.0)
            title_box(img, "= ELİNİZE SAĞLIK (KELİMESİ KELİMESİNE)", 610, 1.0, 50)
        elif cur == 1:  # misafir elini kontrol ediyor: sağlık barı dolar, sonda kırmızı X
            Q, _ = S.person("misafir", "shrug", 0, look=-1)
            Q = Q.resize((int(Q.width * 1.7), int(Q.height * 1.7))); img.alpha_composite(Q, (520, 760 + int(math.sin(t * 3) * 5)))
            health_hand(img, 330, 1000, min(1, lt / 2.2), t)
            for q in range(3):
                kq = ease((lt - .3 - q * .25) / .2)
                if kq > 0: big_text(img, "?", 760 - q * 20, COR, size=int(140 * kq), rot=10 - q * 10) if False else None
            fq = F(BEBAS, 150); d = ImageDraw.Draw(img)
            for q in range(3):
                kq = ease((lt - .3 - q * .25) / .2)
                if kq > 0: d.text((690 + q * 100, 600 - 40 * kq + math.sin(t * 6 + q) * 8), "?", font=fq, fill=COR)
            red_x(img, W / 2, 860, (lt - (st[2] - st[1] - .5)) / .2)
            title_box(img, "HEALTH TO YOUR HAND", 180, 1.0, 92)
        elif cur in (2, 5):  # hoca soruyu soruyor
            lab = "ELİNİZE SAĞLIK" if cur == 2 else "GEÇMİŞ OLSUN"
            k = back(lt / .3)
            title_box(img, lab, 380 + (1 - ease(lt / .3)) * 80, 1.0, 130)
            big_text(img, "İNGİLİZCESİ?", 640, (250, 244, 232), size=170, scale=0.6 + 0.4 * k)
            if cur == 2: plate(img, W / 2, 1150, 1.0)
            else: thermometer(img, W / 2, 1100, t)
            P, _ = S.person("ev", "idle", 0, look=0); P = P.resize((int(P.width * .9), int(P.height * .9)))
        elif cur in (3, 6):  # doğrusu
            txt = "THAT WAS DELICIOUS!" if cur == 3 else "GET WELL SOON!"
            k = lt / .25
            bubble_big(img, txt, W / 2, 470, GRN, k)
            if cur == 3:
                plate(img, W / 2, 1050, 0.0, ease((lt - .2) / .3))
                if lt > 1.0:
                    title_box(img, "YAPANI DEĞİL, YEMEĞİ ÖV", 1250 + (1 - ease((lt - 1.0) / .25)) * 60, 1.0, 70)
            else:
                P, _ = S.person("misafir", "thumb", 0, look=0)
                P = P.resize((int(P.width * 1.6), int(P.height * 1.6))); img.alpha_composite(P, (W // 2 - P.width // 2, 640 + int(math.sin(t * 3) * 6)))
                if lt > 1.4:
                    kk = ease((lt - 1.4) / .3)
                    title_box(img, "HER GÜN 1 KALIP · KAYDET", 1400 + (1 - kk) * 60, 1.0, 66)
            # parıltılar
            d = ImageDraw.Draw(img); rr = random.Random(cur)
            for q in range(10):
                ph = (lt * .8 + q * .1) % 1; ang = rr.uniform(0, 6.28); rad = 200 + 400 * ph
                x = W / 2 + math.cos(ang) * rad; y = 520 + math.sin(ang) * rad * .5
                if lt < 1.5: d.text((x, y), "✦" if False else "*", font=F(FIRA_B, int(60 * (1 - ph)) + 10), fill=(240, 190, 60))
        elif cur == 4:  # öğrenci: Let it pass! hasta arkadaşa
            title_box(img, "HASTA ARKADAŞINA", 180, 1.0, 92)
            Q, _ = S.person("misafir", "idle", 0, look=-1)
            Q = Q.resize((int(Q.width * 1.6), int(Q.height * 1.6))); img.alpha_composite(Q, (560, 760))
            thermometer(img, 900, 940, t)
            P, _ = S.person("ev", "wave", min(1, env * 1.6), look=1)
            P = P.resize((int(P.width * 1.6), int(P.height * 1.6))); img.alpha_composite(P, (40, 760))
            bubble_big(img, "LET IT PASS!", W / 2, 470, INK, lt / .2)
            title_box(img, "= GEÇMİŞ OLSUN (KELİMESİ KELİMESİNE)", 610, 1.0, 50)
            red_x(img, W / 2, 470, (lt - (st[5] - st[4] - .4)) / .2)
        # minik marka
        d = ImageDraw.Draw(img); fm = F(BEBAS, 40); d.text((W - 60 - d.textlength("İNGİLİZCEOFİS", font=fm), H - 360), "İNGİLİZCEOFİS", font=fm, fill=(255, 255, 255, 140))
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme"); return
    vid = "/tmp/quiz_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    # ses: konuşma (temiz zincir) + efektler + müzik (konuşurken kısılır)
    if not os.path.exists(SFX + "tick_kisa.wav"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0", "-t", "0.35", "-i", SFX + "tick.mp3", SFX + "tick_kisa.wav"], check=True)
    ins = ["-i", vid, "-i", audio]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for (tt, f, vol) in sfx:
        p = SFX + (f if "." in f else f + ".wav"); ins += ["-i", p]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]adelay={dd}|{dd},volume={vol}[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]atrim=0:{T},asetpts=N/SR/TB,volume=0.30,afade=t=out:st={T - 1.2}:d=1.2[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]"); k += 1
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{T},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, T, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
