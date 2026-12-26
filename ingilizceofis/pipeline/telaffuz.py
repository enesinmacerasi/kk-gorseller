"""İngilizceofis TELAFFUZ TESTİ formatı (Enes, 26 Aralık; referans hikayeli ENGLISH "Telaffuz testi" Reels'i, 20 kelime · 3 sn).
AYDINLIK ve SADE zemin (açık mavi-beyaz, ince nokta deseni). Giriş: "TELAFFUZ TESTİ" kartı + "Bu kelimeleri doğru okuyabiliyor musun?
Her biri 3 saniye! Sonra doğrusunu dinle!". Her kelime: "SORU n / N" hapı, beyaz kartta mavi kelime, 3-2-1 geri sayım halkası (tik),
sonra hoca kelimeyi söyler: yeşil "DOĞRUSU" hapı (hoparlör çizimi), okunmayan harfler kartta silikleşir + kırmızı çizgi,
altında "“k” okunmaz" ve Türkçe anlam. OKUNUŞ (Türkçe harflerle telaffuz) YAZILMAZ (TALIMAT, Enes 11 Ara) – icerik.json "okunus"
alanı verilirse referanstaki gibi yeşil hapta gösterilir (sadece Enes onaylarsa).
icerik.json: kelimeler=[{en, tr, sessiz:[harf indeksleri], not}], satirlar = [giriş, N kelime ("Knife."), kapanış]; ses.py uret (tek istek).
Kullanım: python3 telaffuz.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=1,9,12 önizleme)"""
import json, math, os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import tahta as T
from tahta import KX, W, H, FPS, F, ease
import pasaparola as P

THINK = 3.0
HOLD = 1.15          # kelime söylendikten sonra cevap ekranda kalır
CX = 540
BLUE = (37, 99, 235); NAVY = (20, 30, 60); RED = (214, 40, 50); GREEN = (22, 128, 72); TEAL = (18, 120, 120)
GREY = (190, 198, 210); WHITE = (255, 255, 255)
FW = T.FIRA_B; FS = T.FIRA


def timeline(folder, n):
    ch = P.chunks(os.path.join(folder, "ses.mp3"))
    n_intro = len(ch) - n - 2
    assert n_intro >= 1, (len(ch), n)
    place, t, prev_b = [], 0.0, None
    gp = os.path.join(folder, "ses_giris.mp3")
    if os.path.exists(gp):   # Enes 26 Ara: kanca referansın birebir aynısı, ayrı kayıt (ses_giris.mp3)
        gch = P.chunks(gp); a, b = gch[0][0], gch[-1][1]
        place.append((1, a, b, 0.0)); t = b - a
        intro_end = [round(x - a, 2) for x, _ in gch]
    else:
        for a, b in ch[:n_intro]:
            if prev_b is not None: t += min(0.25, a - prev_b)
            place.append((0, a, b, t)); t += b - a; prev_b = b
        intro_end = [0.0, 0.0, 0.8, 1.8]
    t = max(t + 0.5, 6.0)               # giriş yazıları okunsun
    words = []
    for i in range(n):
        a, b = ch[n_intro + i]; T0 = t; TA = T0 + THINK
        place.append((0, a, b, TA)); words.append((T0, TA, TA + (b - a)))
        t = TA + (b - a) + HOLD
    outro_t = t
    for a, b in ch[n_intro + n:]:
        place.append((0, a, b, t)); t += (b - a) + 0.15
    return place, words, intro_end, outro_t, t + 1.0


def backdrop():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    top = np.array((226, 242, 255), np.float32); bot = np.array((250, 253, 255), np.float32)
    k = (y / H)[..., None]
    A = top * (1 - k) + bot * k
    img = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(img)
    for yy in range(40, H, 56):
        for xx in range(28 + (yy // 56 % 2) * 28, W, 56):
            d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(205, 222, 240))
    return img


def shadow_card(img, box, r=34, fill=WHITE, outline=None, ow=6, sh=18):
    x0, y0, x1, y1 = box
    s = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle((x0 + 4, y0 + 12, x1 + 4, y1 + 12), r, fill=(30, 60, 110, 60))
    img.alpha_composite(s.filter(ImageFilter.GaussianBlur(sh)))
    ImageDraw.Draw(img).rounded_rectangle(box, r, fill=fill, outline=outline, width=ow if outline else 0)


def pill(img, cy, text, f, fill, col, padx=34, h=None):
    d = ImageDraw.Draw(img); w = d.textlength(text, font=f); h = h or int(f.size * 1.5)
    d.rounded_rectangle((CX - w / 2 - padx, cy - h / 2, CX + w / 2 + padx, cy + h / 2), h // 2, fill=fill)
    d.text((CX - w / 2, cy - f.size * 0.62), text, font=f, fill=col)


def speaker(d, x, y, s, col):
    d.rectangle((x, y - s * .22, x + s * .28, y + s * .22), fill=col)
    d.polygon([(x + s * .28, y - s * .22), (x + s * .62, y - s * .5), (x + s * .62, y + s * .5), (x + s * .28, y + s * .22)], fill=col)
    for k, rr in enumerate((s * .42, s * .7)):
        d.arc((x + s * .5 - rr, y - rr, x + s * .5 + rr, y + rr), -45, 45, fill=col, width=max(3, int(s * .09)))


def fade_text(img, xy, text, f, col, a):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, text, font=f, fill=col + (int(255 * a),)); img.alpha_composite(lay)


def word_card(img, w, t, T0, TA, TB, cy=780):
    """kart + kelime; TA'dan sonra okunmayan harfler silikleşir ve kırmızı çizgiyle işaretlenir"""
    k = ease((t - T0) / 0.3); bw, bh = 820, 230
    yy = cy + (1 - k) * 40
    shadow_card(img, (CX - bw / 2, yy - bh / 2, CX + bw / 2, yy + bh / 2), 40, outline=NAVY, ow=7)
    d = ImageDraw.Draw(img); word = w["en"]; fs = 150
    while F(FW, fs).getlength(word) > bw - 90: fs -= 4
    f = F(FW, fs); x = CX - d.textlength(word, font=f) / 2; ty = yy - fs * 0.62
    rv = ease((t - TA) / 0.35) if t >= TA else 0
    sil = set(w.get("sessiz", []))
    for i, chh in enumerate(word):
        cw = d.textlength(chh, font=f)
        if i in sil and rv > 0:
            col = tuple(int(BLUE[j] * (1 - rv) + GREY[j] * rv) for j in range(3))
            d.text((x, ty), chh, font=f, fill=col)
            L = (cw + 10) * rv
            d.line((x - 5, ty + fs * 0.95, x - 5 + L, ty + fs * 0.25), fill=RED, width=9)
        else:
            d.text((x, ty), chh, font=f, fill=BLUE)
        x += cw
    return yy + bh / 2


def ring(img, cy, t, T0, TA):
    d = ImageDraw.Draw(img); R = 95
    left = max(0.0, TA - t); num = max(1, math.ceil(left))
    frac = left - math.floor(left) if left % 1 else 1.0
    col = [(214, 40, 50), (240, 140, 30), (22, 150, 80)][min(2, num - 1)]
    shadow_card(img, (CX - R, cy - R, CX + R, cy + R), R, sh=10)
    d.arc((CX - R + 8, cy - R + 8, CX + R - 8, cy + R - 8), -90, -90 + 360 * frac, fill=col, width=14)
    pop = 1 + 0.18 * max(0, 1 - (1 - frac) * 6)
    f = F(FW, int(104 * pop)); s = str(num); d.text((CX - d.textlength(s, font=f) / 2, cy - f.size * 0.62), s, font=f, fill=NAVY)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    KW = c["kelimeler"]; n = len(KW)
    place, WT, INTRO_END, OUT_T, TT = timeline(folder, n)
    audio_p = P.build_audio(folder, place, TT)
    os.replace(audio_p, os.path.join(folder, "ses_telaffuz.wav")); audio_p = os.path.join(folder, "ses_telaffuz.wav")
    BG = backdrop()
    fr = "/tmp/telaffuz_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(N)
    for i in idxs:
        t = i / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
        cur = max([j for j, (t0, ta, tb) in enumerate(WT) if t >= t0] or [-1])
        # üst: marka hapı
        pill(img, 170, "İNGİLİZCEOFİS", KX.B(56), TEAL, WHITE, padx=34)
        if cur < 0:
            # GİRİŞ
            k = 1.0
            bw, bh = 880, 190; yy = 420 - (1 - k) * 30
            shadow_card(img, (CX - bw / 2, yy - bh / 2, CX + bw / 2, yy + bh / 2), 30, outline=RED, ow=8)
            f = KX.B(150); s = "TELAFFUZ TESTİ"; d = ImageDraw.Draw(img); d.text((CX - d.textlength(s, font=f) / 2, yy - 84), s, font=f, fill=RED)
            G = INTRO_END + [0.0] * 4
            lines = [(G[1] - .1, [("Bu kelimeleri ", NAVY), ("doğru", BLUE)]), (G[1] + .5, [("okuyabiliyor musun?", NAVY)]),
                     (G[2] - .1, [("Her biri ", NAVY), ("3 saniye!", RED)]), (G[3] - .1, [("Sonra doğrusunu ", NAVY), ("dinle!", GREEN)])]
            fl = F(FW, 64)
            for q, (t0, parts) in enumerate(lines):
                a = ease((t - t0) / 0.3)
                if a <= 0: continue
                tw = sum(d.textlength(p, font=fl) for p, _ in parts); x = CX - tw / 2; y = 640 + q * 100 + (q >= 2) * 40 + (1 - a) * 18
                for p, col in parts:
                    fade_text(img, (x, y), p, fl, col, a); x += d.textlength(p, font=fl)
            if c.get("rozet") and not os.path.exists(os.path.join(folder, "ses_giris.mp3")):
                a = ease((t + 1.0) / 0.3); lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                pill(lay, 1170 + (1 - a) * 20, c["rozet"], KX.B(64), (255, 196, 90, int(255 * a)), (25, 25, 25, int(255 * a)))
                img.alpha_composite(lay)
        elif t < OUT_T:
            w = KW[cur]; T0, TA, TB = WT[cur]
            pill(img, 380, f"SORU {cur + 1} / {n}", KX.B(64), NAVY, WHITE)
            lb = f"SEVİYE {c['seviye']}"; pill(img, 485, lb, KX.B(48), (255, 196, 90), (25, 25, 25), padx=24)
            yb = word_card(img, w, t, T0, TA, TB)
            if t < TA: ring(img, yb + 170, t, T0, TA)
            else:
                a = ease((t - TA) / 0.3); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                txt = c.get("okunus_goster") and w.get("okunus") and f"“{w['okunus']}”" or "DOĞRUSU"
                f = F(FW, 62); tw = ld.textlength(txt, font=f); bw2 = tw + 170; cy = yb + 120 + (1 - a) * 20
                ld.rounded_rectangle((CX - bw2 / 2, cy - 55, CX + bw2 / 2, cy + 55), 28, fill=GREEN + (int(255 * a),))
                speaker(ld, CX - bw2 / 2 + 36, cy, 60, WHITE + (int(255 * a),))
                ld.text((CX - bw2 / 2 + 132, cy - 40), txt, font=f, fill=WHITE + (int(255 * a),))
                img.alpha_composite(lay)
                a2 = ease((t - TA - 0.25) / 0.3)
                if a2 > 0 and w.get("not"):
                    f2 = F(FW, 58); s = w["not"]; dd = ImageDraw.Draw(img)
                    fade_text(img, (CX - dd.textlength(s, font=f2) / 2, yb + 210), s, f2, RED, a2)
                if a2 > 0:
                    f3 = F(FS, 54); s = "= " + w["tr"]; dd = ImageDraw.Draw(img)
                    fade_text(img, (CX - dd.textlength(s, font=f3) / 2, yb + 295), s, f3, NAVY, a2)
            # ilerleme noktaları
            d = ImageDraw.Draw(img); gap = 46; x0 = CX - (n - 1) * gap / 2
            for j in range(n):
                done = j < cur or (j == cur and t >= TA)
                r = 12 if j != cur else 16
                d.ellipse((x0 + j * gap - r, 1420 - r, x0 + j * gap + r, 1420 + r), fill=GREEN if done else (j == cur and BLUE or GREY))
        else:
            lo = t - OUT_T
            KX.hook_box(img, 700, "KAÇINI DOĞRU OKUDUN?", lo + 1.0, size=118, shake=(1.1, 1.4))
            a = ease(lo / 0.3); f = KX.B(76); s = "KAYDET, SONRA TEKRAR DİNLE"
            fade_text(img, (CX - d.textlength(s, font=f) / 2, 920), s, f, NAVY, a)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", [round(x, 2) for x in (WT[0][0], OUT_T, TT)]); return
    vid = "/tmp/telaffuz_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    sfx = []
    for (t0, ta, tb) in WT:
        sfx += [(t0 + s_, "tick.mp3", .26) for s_ in range(int(THINK))] + [(ta - 0.05, "marker.mp3", .30)]
    import karistir; karistir.mix(vid, audio_p, sfx, T.SFX, muzik, TT, out)
    print("ok", out, round(TT, 2), "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
