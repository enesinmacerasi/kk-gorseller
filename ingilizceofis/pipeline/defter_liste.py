"""İngilizceofis DEFTER LİSTE formatı (Enes, 17 Aralık 15:38; referans: zeyneptheteacher_ "Günlük konuşma dili" Reels'i).
BEYAZ TEMA: açık gri mermer masa, üstünde açık defter (krem-beyaz sayfa). Yeşil el yazısı başlık (çift alt çizgi),
numaralı (daire içinde) Türkçe cümleler siyah el yazısı; her birinin altına İngilizcesi mavi kalemle yazılır.
SON CÜMLE BOŞ KALIR: altında soru işaretli boş çizgi + kırmızı "CEVABI YORUMA YAZ" (izleyici yorumda çevirir).
icerik.json: baslik, cumleler=[[tr, en|null], ...], kanca_ekran, rozet, seviye; satirlar = [kanca, (tr, en)*, son tr, kapanış].
zaman.json satır başları (ses.py uret + sikistir, silencedetect ile kontrol). Ses: ses_kurgu.wav.
ANLATIMLI (Enes, 19 Aralık: "aceleci tavrı bırak, öğretmeye odaklan"): icerik.json "anlatim": true, "notlar": [her cümle için not],
"parcalar": [her ses satırının ses.mp3'teki parça sayısı]; satirlar = [kanca, (tr, en, anlatım)*, son tr, kapanış].
Önce `python3 defter_liste.py ders <klasör>`: ses hızlandırılmaz, Türkçe cümleden sonra 1,8 sn düşünme payı, anlatımdan sonra nefes.
Kullanım: python3 defter_liste.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=1,8,16 önizleme)"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import tahta as T
from tahta import KX, W, H, FPS, F, ease, HAND
from defter import pen, hand_text

PX0, PY0, PX1, PY1 = 40, 380, 1040, 1900   # sayfa
TX = 120
INK = (28, 28, 30); GREEN = (30, 110, 60); BLUE = (30, 90, 200); RED = (200, 40, 50)


def marble():
    rs = np.random.RandomState(3)
    y = np.arange(H)[:, None].astype(np.float32); x = np.arange(W)[None, :].astype(np.float32)
    v = np.sin(x / 140.0 + y / 260.0 + 2.5 * np.sin(y / 330.0 + x / 520.0)) + 0.5 * np.sin(x / 47.0 - y / 90.0 + np.sin(x / 210.0) * 3)
    veins = np.exp(-np.abs(v) * 14) * 30
    base = 238 - veins + rs.randn(H, W) * 2.5
    img = Image.fromarray(np.clip(np.stack([base, base, base + 2], -1), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)).convert("RGBA")
    # defter: gölge, sol sayfa kenarı, sağ sayfa kalınlığı
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((PX0 + 10, PY0 + 14, PX1 + 18, H), fill=(0, 0, 0, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(img)
    d.rectangle((PX1 - 4, PY0 + 6, PX1 + 14, H), fill=(214, 206, 192))
    for k in range(5): d.line((PX1 + 2 + k * 3, PY0 + 10, PX1 + 2 + k * 3, H), fill=(200, 192, 178), width=1)
    d.rectangle((PX0, PY0, PX1, H), fill=(246, 242, 234))
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)   # cilt gölgesi (sol)
    for k in range(40): gd.line((PX0 + k, PY0, PX0 + k, H), fill=(120, 100, 80, int(60 * (1 - k / 40))))
    img.alpha_composite(g)
    return img


def ders(folder):
    """sesi hızlandırmadan, öğrenme paylarıyla yeniden dizer -> ses_kurgu.wav + zaman.json"""
    import kelime as K
    c = json.load(open(os.path.join(folder, "icerik.json"))); src = os.path.join(folder, "ses.mp3")
    ch = K.chunks_of(src); P = c["parcalar"]; L = len(P); assert sum(P) == len(ch), (sum(P), len(ch))
    flt, lab, Z, t, q = [], "", [], 0.0, 0
    for i, m in enumerate(P):
        Z.append(round(t, 2))
        son = i >= L - 2
        rol = "kanca" if i == 0 else "kapanis" if i == L - 1 else ["tr", "en", "not"][(i - 1) % 3]
        pay = {"kanca": .7, "tr": 1.0 if son else 1.8, "en": .8, "not": 1.1, "kapanis": 0}[rol]
        for j in range(m):
            a, b = ch[q]; a = max(0, a - .04); b += .06; gap = pay if j == m - 1 else .35
            flt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,afade=t=in:d=0.02,afade=t=out:st={b - a - .04:.3f}:d=0.04,apad=pad_dur={gap}[c{q}]")
            lab += f"[c{q}]"; t += b - a + gap; q += 1
    Z.append(round(t + 1.6, 2)); out = os.path.join(folder, "ses_kurgu.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", ";".join(flt) + f";{lab}concat=n={q}:v=0:a=1[a]",
                    "-map", "[a]", "-ar", "44100", out], check=True)
    json.dump(Z, open(os.path.join(folder, "zaman.json"), "w")); print(Z)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json"))); Z = json.load(open(os.path.join(folder, "zaman.json")))
    sk = os.path.join(folder, "ses_kurgu.wav"); audio_p = sk if os.path.exists(sk) else os.path.join(folder, "ses.mp3")
    TT = Z[-1]; BG = marble(); S = c["cumleler"]; n = len(S)
    fT = F(HAND, 84); fTR = F(HAND, 78); fEN = F(HAND, 72); fN = F(HAND, 50)
    AN = bool(c.get("anlatim")); NT = c.get("notlar", []); G = 3 if AN else 2
    ROW0, STEP = (590, 235) if AN else (600, 200); fNT = F(HAND, 46)
    # satır zamanları: 1+2k = tr, 2+2k = en; son cümle (en yok) = 1+2(n-1)
    fr = "/tmp/defter_liste_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(v) for v in os.environ.get("ONLY", "").split(",") if v]
    idxs = [int(v * FPS) for v in only] if only else range(N)
    for i in idxs:
        t = i / FPS; img = BG.copy(); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); tip = None
        # başlık (hep var, ilk saniyede yazılır)
        bt = c["baslik"]; rv = 1.0; bw = fT.getlength(bt); bx = (PX0 + PX1) / 2 - bw / 2
        xe = hand_text(lay, (bx, 430), bt, fT, GREEN, rv)
        if rv < 1: tip = (xe, 510)
        else:
            u = 1.0
            ld.line((bx - 10, 538, bx - 10 + (bw + 20) * u, 538), fill=GREEN, width=5)
            ld.line((bx + 20, 552, bx + 20 + (bw - 20) * u, 552), fill=GREEN, width=4)
        for k, (tr, en) in enumerate(S):
            a = Z[1 + G * k]; y = ROW0 + k * STEP
            # Enes 17 Ara: Türkçe cümleler baştan sayfada hazır; okunan cümle sarı fosforlu kalemle vurgulanır
            nxt = Z[1 + G * (k + 1)] if k + 1 < n else TT
            if a <= t < nxt:
                hw = fTR.getlength(tr); u = min(1, (t - a) / 0.35)
                ld.rounded_rectangle((TX - 8, y + 18, TX - 8 + (hw + 16) * u, y + 88), 14, fill=(255, 226, 80, 150))
            rv = 1.0
            # numara dairesi
            ld.ellipse((TX - 78, y + 12, TX - 12, y + 78), outline=INK, width=5)
            ld.text((TX - 45, y + 47), str(k + 1), font=fN, fill=INK, anchor="mm")
            xe = hand_text(lay, (TX, y), tr, fTR, INK, rv)
            if rv < 1: tip = (xe, y + 80)
            if en:
                b = Z[2 + G * k]
                if t >= b:
                    rv2 = min(1, (t - b) / 0.8); xe = hand_text(lay, (TX + 10, y + 100), en, fEN, BLUE, rv2)
                    if rv2 < 1: tip = (xe, y + 170)
                if AN and t >= Z[3 + G * k]:   # anlatım notu
                    r3 = min(1, (t - Z[3 + G * k]) / 1.2); xe = hand_text(lay, (TX + 10, y + 178), NT[k], fNT, GREEN, r3)
                    if r3 < 1: tip = (xe, y + 222)
            else:   # son cümle: boş bırakılır
                b = Z[2 + G * k]
                if t >= b:
                    u = min(1, (t - b) / 0.5); yl = y + 175
                    for xx in range(int(TX + 10), int(TX + 10 + 640 * u), 34): ld.line((xx, yl, xx + 18, yl), fill=RED, width=5)
                    if AN: hand_text(lay, (TX + 10, y + 186), NT[k], fNT, GREEN, min(1, (t - b) / 1.2))
                    if u >= 1: ld.text((TX + 670, y + 100), "?", font=fEN, fill=RED)
        img.alpha_composite(lay)
        # son: yorum çağrısı
        lk = Z[2 + G * (n - 1)]
        if t >= lk + 0.4:
            KX.hook_box(img, ROW0 + n * STEP + (15 if AN else -10), "CEVABI YORUMA YAZ", t - lk + 0.5, size=92, shake=(0.9, 1.2))
        if tip is None: tip = (900 + 20 * math.sin(t * 0.8), 1700 + 15 * math.cos(t * 0.6))
        pen(img, tip[0], tip[1], t)
        # kanca (ilk 3,2 sn) / seviye
        if t < Z[1] + 0.3:
            KX.hook_box(img, 90, c["kanca_ekran"], t, size=100, shake=(0.5, 0.8))
            if c.get("rozet"): KX.rozet(img, 250, c["rozet"], t)
        elif c.get("seviye"):
            KX.seviye(img, f"SEVİYE {c['seviye']}", y=270)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", Z); return
    vid = "/tmp/defter_liste_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    ins = ["-i", vid, "-i", audio_p]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for tt in [Z[2 + G * j] for j in range(n)]:
        ins += ["-i", T.SFX + "marker.mp3"]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]atrim=0:0.9,adelay={dd}|{dd},volume=0.3[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]aloop=loop=-1:size=2e9,atrim=0:{TT},asetpts=N/SR/TB,volume=0.26,afade=t=out:st={TT - 1.0}:d=1.0[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{TT},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    if sys.argv[1] == "ders": ders(sys.argv[2]); sys.exit()
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
