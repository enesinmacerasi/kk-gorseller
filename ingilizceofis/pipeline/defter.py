"""İngilizceofis DEFTER / ÇEVİRİ MANTIĞI formatı (Enes, 14 Aralık; referans: furkanla_ingilizce "İngilizce Cümle Çeviri Mantığı"):
masada spiralli defter (yukarıdan), mavi kalem. Türkçe cümle mor el yazısıyla yazılır; hoca SONDAN başlayarak eki/parçayı söyler,
o parçanın altı kendi rengiyle çizilir ve İngilizce karşılığı alt satıra aynı renkte yazılır (Türkçenin sonu = İngilizcenin başı).
Sonra kısaltma (will not → won't, V işaretiyle) ve son cümle yeşil kutuda. Çizim tamamen vektör (AI görseli yok).
icerik.json: tr, parcalar=[[türkçe_parça, ingilizce], ...] (satır 2'den itibaren sırayla), en_sira (İngilizce kelime sırası),
kisa=[uzun, kısa], son; satirlar 10 satır (kanca, Türkçe cümle, 5 parça, tam cümle, kısaltma, kapanış). Ses: ses.py uret + sikistir.
Kullanım: python3 defter.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=2,8 önizleme)"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import tahta as T
from tahta import KX, W, H, FPS, F, ease, HAND

PX0, PY0, PX1, PY1 = 70, 360, 1060, 1640          # defter sayfası
TX = 150                                          # yazı sol kenarı
PURPLE = (62, 40, 140); INKB = (30, 30, 34)
COLS = [(220, 60, 60), (230, 140, 20), (40, 150, 70), (30, 110, 210), (160, 60, 180)]
GREENBOX = (34, 160, 80)


def desk():
    rs = np.random.RandomState(7)
    y = np.arange(H)[:, None]; x = np.arange(W)[None, :]
    grain = (np.sin(y / 5.0 + np.sin(x / 260.0) * 1.5) * 4 + np.sin(y / 31.0 + x / 900.0) * 7 + rs.randn(H, W) * 5)
    base = np.stack([150 + grain, 105 + grain * 0.8, 70 + grain * 0.6], -1)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # gölge + sayfa
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((PX0 + 14, PY0 + 18, PX1 + 14, PY1 + 22), fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(img)
    d.rectangle((PX0, PY0, PX1, PY1), fill=(244, 240, 228))
    pg = np.asarray(img).copy(); n = rs.randint(-4, 5, (PY1 - PY0, PX1 - PX0))
    pg[PY0:PY1, PX0:PX1, :3] = np.clip(pg[PY0:PY1, PX0:PX1, :3].astype(int) + n[..., None], 0, 255)
    img = Image.fromarray(pg.astype(np.uint8)); d = ImageDraw.Draw(img)
    for yy in range(PY0 + 40, PY1 - 20, 46):  # spiral
        d.ellipse((PX0 + 18, yy, PX0 + 40, yy + 16), fill=(120, 110, 100))
        d.arc((PX0 - 40, yy - 12, PX0 + 34, yy + 24), 150, 360, fill=(25, 25, 25), width=7)
    return img


def pen(img, x, y, t):
    """mavi kalem + el (ucu x,y)"""
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    ang = math.radians(62 + 3 * math.sin(t * 7)); ln = 620
    ex, ey = x + ln * math.cos(ang), y + ln * math.sin(ang)
    d.ellipse((x + 70, y + 110, x + 260, y + 300), fill=(225, 175, 145))          # el
    d.rounded_rectangle((x + 18, y + 30, x + 150, y + 90), 30, fill=(232, 185, 155))     # işaret parmağı
    d.rounded_rectangle((x + 40, y + 70, x + 170, y + 130), 30, fill=(228, 180, 150))    # başparmak
    d.line((x, y, ex, ey), fill=(40, 120, 220), width=34)
    d.line((x, y, x + 40 * math.cos(ang), y + 40 * math.sin(ang)), fill=(30, 30, 30), width=20)
    d.line((x + 70 * math.cos(ang) - 8, y + 70 * math.sin(ang), ex - 8, ey), fill=(110, 170, 240), width=6)
    img.alpha_composite(L)


def hand_text(lay, xy, txt, font, col, reveal=1.0):
    d = ImageDraw.Draw(lay); x, y = xy
    if reveal >= 1: d.text((x, y), txt, font=font, fill=col); return x + font.getlength(txt)
    tw = font.getlength(txt); L = Image.new("RGBA", (int(tw + 20), int(font.size * 1.6)), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((0, 0), txt, font=font, fill=col)
    m = Image.new("L", L.size, 0); ImageDraw.Draw(m).rectangle((0, 0, int(tw * reveal), L.height), fill=255)
    a = Image.fromarray((np.asarray(L.getchannel("A")).astype(np.float32) * np.asarray(m) / 255).astype(np.uint8)); L.putalpha(a)
    lay.alpha_composite(L, (int(x), int(y))); return x + tw * reveal


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    Z = json.load(open(os.path.join(folder, "zaman.json")))
    sk = os.path.join(folder, "ses_kurgu.wav"); audio_p = sk if os.path.exists(sk) else os.path.join(folder, "ses.mp3")
    TT = Z[-1]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    BG = desk()
    tr = c["tr"]; TL = c.get("tr_satirlar", [tr]); fTR = F(HAND, 104)
    while max(fTR.getlength(l) for l in TL) > 820: fTR = F(HAND, fTR.size - 2)
    LH = int(fTR.size * 1.45); YTR = 560; YEN = YTR + len(TL) * LH + 70; YK = YEN + 110; YS = YK + 150
    # parçaların Türkçe cümledeki konumları (satır, x0, x1, renk)
    PP = []
    def seg(p):
        for li in reversed(range(len(TL))):   # parçalar sondan gelir: en sağdaki eşleşme (17 Ara: "n" Neden'deki n'yi seçmesin)
            l = TL[li]; i0 = l.rfind(p)
            if i0 >= 0: return [(li, TX + fTR.getlength(l[:i0]), TX + fTR.getlength(l[:i0 + len(p)]))]
        return sum((seg(w_) for w_ in p.split()), []) if " " in p else []
    for k, (p, e) in enumerate(c["parcalar"]):
        sg = seg(p); assert sg, p
        PP.append((sg, COLS[k % len(COLS)]))
    # İngilizce kelimelerin yerleri
    fEN = F(HAND, 96); words = c["en_sira"]; sp = fEN.getlength(" ")
    while sum(fEN.getlength(w_) for w_ in words) + sp * (len(words) - 1) > 820: fEN = F(HAND, fEN.size - 2); sp = fEN.getlength(" ")
    EX, x = [], TX
    for w_ in words: EX.append(x); x += fEN.getlength(w_) + sp
    eng_of = {e: i for i, e in enumerate(words)}
    nP = len(c["parcalar"]); R = lambda r: (Z[r], Z[r + 1])
    fr = "/tmp/defter_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(v) for v in os.environ.get("ONLY", "").split(",") if v]
    idxs = [int(v * FPS) for v in only] if only else range(N)
    sfx = []
    for i in idxs:
        t = i / FPS; img = BG.copy(); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        tip = None
        # 1) Türkçe cümle (satır 1)
        a, b = R(1); rv = 0 if t < a else min(1, (t - a) / max(0.4, (b - a) * 0.85))
        tot = sum(len(l) for l in TL); done = 0
        for li, l in enumerate(TL):
            part = max(0.0, min(1.0, (rv * tot - done) / len(l))); done += len(l)
            if part <= 0: break
            xe = hand_text(lay, (TX, YTR + li * LH), l, fTR, PURPLE, part)
            if part < 1: tip = (xe, YTR + li * LH + 80)
        # 2) parçalar (satır 2..)
        for k, (p, e) in enumerate(c["parcalar"]):
            a, b = R(2 + k); sg, col = PP[k]
            if t >= a:
                u = min(1, (t - a) / 0.35)
                for (li, x0, x1) in sg:
                    yu = YTR + li * LH + int(fTR.size * 1.3)
                    ld.line((x0, yu, x0 + (x1 - x0) * u, yu), fill=col, width=10)
                    if u < 1: tip = (x0 + (x1 - x0) * u, yu)
            li, x0, x1 = sg[-1]; yu = YTR + li * LH + int(fTR.size * 1.3)
            w0 = a + (b - a) * 0.5
            if t >= w0:
                j = eng_of[e]; rv = min(1, (t - w0) / max(0.3, (b - w0) * 0.8))
                xe = hand_text(lay, (EX[j], YEN), e, fEN, col, rv)
                if rv < 1: tip = (xe, YEN + 60)
                # bağlantı oku (kısa süre)
                if t < b + 0.3:
                    ka = 1 - max(0, (t - b) / 0.3); cx0 = (x0 + x1) / 2; cx1 = EX[j] + fEN.getlength(e) / 2
                    ld.line((cx0, yu + 10, cx1, YEN + 8), fill=col + (int(200 * ka),), width=5)
        # 3) tam cümle (satır 2+nP): altını yeşil çiz
        a, b = R(2 + nP)
        if t >= a:
            u = min(1, (t - a) / max(0.5, (b - a) * 0.8)); xl = EX[-1] + fEN.getlength(words[-1])
            ld.line((TX, YEN + int(fEN.size * 1.35), TX + (xl - TX) * u, YEN + int(fEN.size * 1.35)), fill=GREENBOX, width=8)
            if u < 1: tip = (TX + (xl - TX) * u, YEN + int(fEN.size * 1.35))
        # 4) kısaltma + son cümle (satır 3+nP)
        a, b = R(3 + nP)
        if t >= a:
            lw, sw = c["kisa"]
            if lw in words: i1 = i2 = words.index(lw)          # "do not" tek parça (16 Ara)
            else: i1 = words.index(lw.split()[0]); i2 = words.index(lw.split()[-1])
            xa, xb = EX[i1], EX[i2] + fEN.getlength(words[i2]); mx = (xa + xb) / 2
            u = min(1, (t - a) / 0.4)
            yv = YEN + int(fEN.size * 1.45); ld.line((xa + 10, yv, mx, yv + 70 * u), fill=INKB, width=6)
            if u >= 1: ld.line((mx, yv + 70, xb - 10, yv), fill=INKB, width=6)
            if t >= a + 0.4:
                rv = min(1, (t - a - 0.4) / 0.5); fk = F(HAND, 84)
                xe = hand_text(lay, (mx - fk.getlength(sw) / 2, yv + 70), sw, fk, (200, 40, 60), rv)
                if rv < 1: tip = (xe, yv + 150)
            s0 = a + (b - a) * 0.45
            if t >= s0:
                ka = ease((t - s0) / 0.35); fs = F(HAND, 92); son = c["son"]
                while fs.getlength(son) > 800: fs = F(HAND, fs.size - 2)
                bx0, by0 = TX - 30, YS + 90; bx1 = TX + fs.getlength(son) + 30
                ld.rounded_rectangle((bx0, by0, bx1, by0 + int(fs.size * 1.6)), 24, fill=GREENBOX + (int(255 * ka),))
                ld.text((TX, by0 + 18), son, font=fs, fill=(255, 255, 255, int(255 * ka)))
        img.alpha_composite(lay)
        # kalem
        if tip is None: tip = (880 + 25 * math.sin(t * 0.8), 1560 + 15 * math.cos(t * 0.6))
        pen(img, tip[0], tip[1], t)
        # başlık + kanca
        if t < 3.2:
            KX.slide(img, 50, c["seri"], KX.B(112), KX.CREAM, t, 0, 1, box=(30, 22, 18, 200))
            KX.hook_box(img, 200, c["kanca_ekran"], t, size=100, shake=(0.5, 0.8))
            if c.get("rozet"): KX.rozet(img, 350, c["rozet"], t)     # KANCA TESTİ (14 Ara): SAYI · SÜRE rozeti
        else:
            KX.slide(img, 80, c["seri"], KX.B(104), KX.CREAM, t - 3.2, 0, -1, box=(30, 22, 18, 200))
            if c.get("seviye"): KX.seviye(img, f"SEVİYE {c['seviye']}", y=215)
        if t >= Z[-2]:
            KX.hook_box(img, 1500, "SIRADAKİNİ SEN ÇEVİR", t - Z[-2] + 1.0, size=96, shake=(1.1, 1.4))
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", Z); return
    vid = "/tmp/defter_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    ev = [Z[2 + k] + (Z[3 + k] - Z[2 + k]) * 0.5 for k in range(nP)]
    ins = ["-i", vid, "-i", audio_p]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for tt in ev:
        ins += ["-i", T.SFX + "marker.mp3"]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]atrim=0:0.9,adelay={dd}|{dd},volume=0.3[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]atrim=0:{TT},asetpts=N/SR/TB,volume=0.26,afade=t=out:st={TT - 1.0}:d=1.0[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{TT},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
