"""Reels 7 (TARİF): White Russian – 'WHITE RUSSIAN RUS DEĞİL!' 1080x1920, 30 fps.
Kanca 0. saniyede, ilk karede dolu bardak; adımlar (votka, kahve likörü, krema, karıştır); bilgi (1949 Brüksel, Gustave Tops); kapanış cta_tarif."""
import sys, os, subprocess, math, glob
import numpy as np
from kk8 import *
import sfx
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_wr.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel7_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (40, 26, 20); ACC = (246, 196, 84); RED = (214, 34, 44)
KAH = (66, 36, 20); KAH_L = (110, 64, 36); VOD = (226, 236, 238); CRM = (250, 242, 222)
B = lambda s: ImageFont.truetype(BEBAS, s)
FI = lambda s: ImageFont.truetype(FIRA, s)


def ctext(d, y, t, f, col, maxw=1000):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def pill(d, y, t, f, fill, col, maxw=940):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 2)
    w = d.textlength(t, font=f)
    d.rounded_rectangle((RW / 2 - w / 2 - 34, y - 14, RW / 2 + w / 2 + 34, y + f.size + 18), 40, fill=fill)
    d.text((RW / 2 - w / 2, y), t, font=f, fill=col)


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def down(L): return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


VODKA = down(art_bottle(VOD, glass=(200, 222, 228), label="VOTKA", cap=(170, 40, 40), h=560))
LIQ = down(art_bottle(KAH, glass=(70, 44, 30), label="KAHVE LİKÖRÜ", cap=(230, 190, 90), h=520, round_=True))
JUG = down(art_jug(1.15))
SPOON = down(art_spoon(.9))
ICE = [(110, 210, .2), (200, 180, .9), (150, 300, 1.4), (220, 320, .5)]


def rocks(v=0.0, c=0.0, cr=0.0, swirl=0.0, t=0.0, scale=2.0):
    """old fashioned glass with ice; layers: vodka v, coffee liqueur c (mixes into a dark body), cream float cr; swirl 0..1 marbles cream into it"""
    L = Image.new("RGBA", (320, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 30, 290, 60, 400
    H_ = bot - 12 - (top + 30)
    for (cx, cy, a) in ICE:
        r = 50; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(220, 236, 244, 170))
    body = v + c
    if body > .01:
        lt = bot - 12 - H_ * body
        if c > .01:
            mix = min(1, c / .12)
            col = tuple(int(VOD[i] * (1 - mix) + KAH[i] * mix) for i in range(3))
        else:
            col = (214, 226, 230)
        if swirl > 0:
            col = tuple(int(col[i] * (1 - .55 * swirl) + (196, 150, 104)[i] * .55 * swirl) for i in range(3))
        d.rectangle((x0 + 10, lt, x1 - 10, bot - 12), fill=col)
        for (cx, cy, a) in ICE:
            if cy > lt + 20:
                r = 50; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=tuple(min(255, k + 40) for k in col)); d.line(pts + [pts[0]], fill=(240, 236, 230), width=4)
    if cr > .01:
        ct = bot - 12 - H_ * (body + cr)
        cb = bot - 12 - H_ * body
        if swirl < 1:
            d.rectangle((x0 + 10, ct, x1 - 10, cb), fill=CRM)
            # cream tendrils sinking into the dark body
            rr = random.Random(3)
            for j in range(6):
                sx = rr.uniform(x0 + 40, x1 - 40); ln = rr.uniform(40, 120) * (.4 + .6 * min(1, cr / .2)) * (1 - swirl * .5)
                pts = [(sx + 14 * math.sin(k / 2 + j + t * 2), cb + ln * k / 8) for k in range(9)]
                d.line(pts, fill=CRM, width=int(12 - j % 3 * 3), joint="curve")
        if swirl > 0:
            rr = random.Random(7)
            for j in range(10):
                cy = rr.uniform(ct + 10, bot - 40); amp = rr.uniform(20, 60)
                pts = [(x0 + 20 + (x1 - x0 - 40) * k / 14, cy + amp * .3 * math.sin(k / 2 + j + t * 6)) for k in range(15)]
                d.line(pts, fill=(238, 214, 182, int(200 * swirl)), width=8, joint="curve")
        d.ellipse((x0 + 10, ct - 10, x1 - 10, ct + 10), fill=(255, 250, 238) if swirl < .5 else (226, 196, 160))
    d.line([(x0, top), (x0 + 10, bot), (x1 - 10, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 10, bot - 16, x1 - 10, bot), fill=CREAM)
    d.ellipse((x0, top - 12, x1, top + 12), outline=CREAM, width=6)
    d.line((x0 + 32, top + 50, x0 + 42, bot - 60), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


base = Image.new("RGBA", (RW, RH), BG + (255,)); bd = ImageDraw.Draw(base)
rs = random.Random(21)
for _ in range(90):
    x, y, r = rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6)
    bd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 220, rs.randint(30, 100)))
# dev kahve çekirdekleri (arka plan dokusu)
for (cx, cy, l, ang) in [(930, 1700, 260, .5), (120, 1620, 200, -.6), (980, 760, 150, 1.1)]:
    coffee_bean(bd, cx, cy, l, l * .66, ang, col=(70, 44, 30), crease=(46, 28, 18), hi=(86, 56, 38))

SC = [(0, 2.4), (2.4, 4.6), (4.6, 6.8), (6.8, 9.2), (9.2, 10.6), (10.6, 14.2), (14.2, 17.8)]
CT = 6
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2
GY = 1200


def hook(img, d, t):
    ctext(d, 170, "WHITE RUSSIAN", B(190), CREAM)
    f3 = B(int(230 * (1 + .05 * math.sin(t * 9)))); t3 = "RUS DEĞİL!"
    w3 = d.textlength(t3, font=f3)
    box = Image.new("RGBA", (int(w3 + 90), f3.size + 50), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(box)
    bd_.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=RED)
    bd_.text((45, 8), t3, font=f3, fill=CREAM)
    box = box.rotate(-3, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(box, (int(RW / 2 - box.width / 2), 390))


def frame(fi):
    t = fi / FPS
    img = base.copy(); d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        paste_c(img, rocks(.42, .18, .22, 0, t, scale=2.2), PX, GY + 80)
        d = ImageDraw.Draw(img); hook(img, d, t)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 190, "1. BARDAĞI BUZLA DOLDUR,", B(104), CREAM); ctext(d, 320, "2 SHOT VOTKA.", B(160), ACC)
        paste_c(img, rocks(.42 * ease(lt / 1.6), 0, 0, 0, t), PX - 90, GY + 60)
        bt = VODKA.rotate(125, expand=True, resample=Image.BICUBIC); paste_c(img, bt, PX + 250, 800)
        d = ImageDraw.Draw(img)
        if lt < 1.6: d.line([(PX + 110, 880), (PX + 40, 910), (PX - 80, 1000)], fill=(236, 244, 246), width=16, joint="curve")
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 190, "2. ÜSTÜNE", B(120), CREAM); ctext(d, 320, "1 SHOT KAHVE LİKÖRÜ.", B(140), ACC)
        paste_c(img, rocks(.42, .18 * ease(lt / 1.5), 0, 0, t), PX - 90, GY + 60)
        bt = LIQ.rotate(125, expand=True, resample=Image.BICUBIC); paste_c(img, bt, PX + 250, 800)
        d = ImageDraw.Draw(img)
        if lt < 1.5: d.line([(PX + 100, 890), (PX + 30, 920), (PX - 80, 1000)], fill=KAH_L, width=16, joint="curve")
        if lt > .5: pill(d, 1610, "YOKSA: SOĞUK ESPRESSO + BİRAZ ŞEKER", B(64), CREAM, INK)
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 190, "3. EN ÜSTE", B(120), CREAM); ctext(d, 320, "1 SHOT KREMA.", B(160), ACC)
        paste_c(img, rocks(.42, .18, .22 * ease(lt / 1.8), 0, t), PX - 90, GY + 60)
        jg = JUG.rotate(-95, expand=True, resample=Image.BICUBIC); paste_c(img, jg, PX + 230, 760)
        sp = SPOON.rotate(30, expand=True, resample=Image.BICUBIC); paste_c(img, sp, PX + 20, 880)
        d = ImageDraw.Draw(img)
        if lt < 1.8: d.line([(PX + 120, 790), (PX + 90, 830), (PX + 70, 860)], fill=CRM, width=14, joint="curve")
        pill(d, 1610, "KAŞIĞIN SIRTINDAN YAVAŞÇA DÖK", B(72), CREAM, INK)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 190, "4. İSTERSEN KARIŞTIR,", B(120), CREAM); ctext(d, 320, "İSTERSEN BÖYLE İÇ.", B(140), ACC)
        sw = ease(lt / 1.2)
        paste_c(img, rocks(.42, .18, .22, sw, t), PX, GY + 60)
        d = ImageDraw.Draw(img)
        a = t * 8
        d.line((PX + 60 * math.cos(a), 900, PX + 60 * math.cos(a) + 30, 640), fill=(190, 196, 202), width=14)
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 180, "PEKİ NEDEN “RUS”?", B(130), CREAM)
        if lt > .4: ctext(d, 320, "1949, BRÜKSEL.", B(170), ACC)
        paste_c(img, rocks(.42, .18, .22, 1, t, scale=1.3), PX, 900)
        d = ImageDraw.Draw(img)
        if lt > .9: pill(d, 1280, "BELÇİKALI BARMEN GUSTAVE TOPS", B(70), ACC, INK)
        if lt > 1.5:
            for i, ln in enumerate(["Önce kremasız halimi yaptı: Black Russian.", "Adımdaki “Rus” sadece votkadan geliyor.", "Kremalı halim 1960'larda çıktı."]):
                f = FI(44)
                while d.textlength(ln, font=f) > 980: f = FI(f.size - 2)
                d.text((RW / 2 - d.textlength(ln, font=f) / 2, 1390 + i * 62), ln, font=f, fill=CREAM)
    else:
        cta_tarif(img, t - SC[CT][0])
    return img


if ONLY:
    for s_ in ONLY:
        frame(int(s_ * FPS)).convert("RGB").resize((540, 960)).save(f"{FR}/prev_{s_:05.2f}.png")
    sys.exit()

for fi in range(N):
    frame(fi).convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)


def real(name, maxdur=None, fade=.08, trim=True):
    fs = sorted(glob.glob(f"{SND}/{name}.*"))
    if not fs: return None
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", fs[0], "-ac", "1", "-ar", str(sfx.SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(float) / 32768
    if trim:
        nz = np.where(np.abs(x) > .02)[0]
        if len(nz): x = x[max(0, nz[0] - int(.01 * sfx.SR)):]
    if maxdur: x = x[:int(maxdur * sfx.SR)]
    k = min(len(x) // 2, int(fade * sfx.SR)); x[-k:] *= np.linspace(1, 0, k)
    return x / (np.max(np.abs(x)) + 1e-9) * .8


m = sfx.Mix(TOTAL)
def put(name, t, maxdur=None, gain=1.0):
    x = real(name, maxdur)
    if x is not None: m.add(x, t, gain=gain)


put("buz", 0.05, .9, .6)
put("vuus", SC[1][0], .4, .4); put("buz", SC[1][0] + .05, .9, .7); put("dokme", SC[1][0] + .3, 1.5, .9)
put("vuus", SC[2][0], .4, .4); put("dokme", SC[2][0] + .2, 1.4, .85)
put("vuus", SC[3][0], .4, .4); put("dokme", SC[3][0] + .2, 1.6, .6)
put("buz", SC[4][0] + .1, 1.0, .7)
put("vuus", SC[5][0], .4, .45); put("pop", SC[5][0] + .9, .3, .5)
put("vuus", SC[CT][0], .5, .45); put("pop", SC[CT][0] + 1.6, .3, .55)
mus = real("muzik_kis", TOTAL + .5, fade=1.2, trim=False)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.3 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .34
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames", round(TOTAL, 1), "s")
