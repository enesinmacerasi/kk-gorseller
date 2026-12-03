"""Reels prototipi: 'Shaker'ın yok mu? Kavanozla Daiquiri' (1080x1920, 30 fps, ~17 sn, müziksiz; müzik Instagram'da eklenir)."""
import sys, os, subprocess, math
from kk7 import *

import json
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_daiquiri.mp4"
# config: {"name": "DAIQUIRI", "items": ["4 KAŞIK BEYAZ ROM", ...3 satır], "liquid": [r,g,b], "glass": "coupe|rocks|highball",
#          "fruit": "lime|lemon|orange", "spirit_label": "ROM"}
CFG = dict(name="DAIQUIRI", items=["4 KAŞIK BEYAZ ROM", "1,5 KAŞIK LIME SUYU", "1 KAŞIK ŞEKER ŞURUBU"], liquid=[226, 236, 176],
           glass="coupe", fruit="lime", spirit_label="ROM")
if len(sys.argv) > 2: CFG.update(json.load(open(sys.argv[2])))
FR = "reel_frames"; os.makedirs(FR, exist_ok=True)
RW, RH, FPS = 1080, 1920, 30
P = PALETTES["komur"]
BG = P["bg"]; LIMEG = P["emph_text"]
DAQ = tuple(CFG["liquid"])
FRUITS = {"lime": (LIME_D, LIME, LIME_L), "lemon": ((214, 170, 30), (250, 214, 60), (255, 236, 150)), "orange": (OR_RIND, ORANGE, ORANGE_L)}
FR_C = FRUITS[CFG["fruit"]]


def down(L):  # S-scaled layer -> 1x
    return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


def fnt(p, s): return ImageFont.truetype(p, s)


B = lambda s: fnt(BEBAS, s)
FI = lambda s: fnt(FIRA, s)

# ---- static layers ----
base = Image.new("RGB", (RW, RH), BG)
grain_src = Image.effect_noise((RW, RH), 10).convert("L")
base = Image.composite(Image.new("RGB", (RW, RH), gr(BG, 8)), base, grain_src.point(lambda v: 60 if v > 140 else 0)).convert("RGBA")
logo = Image.new("RGBA", (W, 200 * S), (0, 0, 0, 0)); lw = wordmark(logo, 0, 0, 110 * S, *P["logo"]); logo = down(logo.crop((0, 0, lw, 110 * S)))
lime_bg = down(art_wheel(*FR_C, r=520, seg=12, seed=4))
from mj_art import art_highball
coupe = down({"coupe": lambda: art_coupe(DAQ, k=1.1, garnish="lime" if CFG["fruit"] == "lime" else None),
              "rocks": lambda: art_rocks(DAQ, k=1.0, peel=CFG["fruit"] == "orange"),
              "highball": lambda: art_highball(DAQ, k=.9)}[CFG["glass"]]())
rum = down(art_bottle((240, 240, 232), glass=(206, 226, 222), label=CFG["spirit_label"], cap=(196, 60, 50), h=560))
limew = down(art_wheel(*FR_C, r=150, seg=10, seed=2))


def jar(level, liquid=DAQ, ice=True, lid=True, ang=0.0):
    """mason jar 420x620; level 0..1"""
    L = Image.new("RGBA", (520, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 60, 460, 150, 720
    d.rounded_rectangle((x0, top, x1, bot), 60, fill=(206, 228, 232, 120), outline=CREAM, width=10)
    if level > 0.02:
        ly = bot - 14 - (bot - top - 40) * level
        d.rounded_rectangle((x0 + 14, ly, x1 - 14, bot - 14), 46, fill=liquid)
        if ly + 40 < bot - 60: d.rectangle((x0 + 14, ly, x1 - 14, ly + 40), fill=liquid)
        d.ellipse((x0 + 14, ly - 14, x1 - 14, ly + 14), fill=gr(liquid, 20))
    if ice:
        rr = random.Random(3)
        for (cx, cy) in [(170, 600), (320, 610), (240, 480), (360, 470), (150, 380)]:
            a = rr.uniform(-.5, .5); r = 62
            pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
            d.polygon(pts, fill=(226, 240, 244, 210)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    d.line((x0 + 40, top + 60, x0 + 50, bot - 80), fill=(255, 255, 255, 180), width=14)
    d.rectangle((x0 + 20, top - 30, x1 - 20, top + 10), fill=(206, 228, 232, 160), outline=CREAM, width=8)
    if lid:
        d.rounded_rectangle((x0 + 4, top - 110, x1 - 4, top - 24), 18, fill=(196, 160, 80))
        for i in range(5):
            d.line((x0 + 30, top - 96 + i * 16, x1 - 30, top - 96 + i * 16), fill=(170, 132, 60), width=4)
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    return L


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def ctext(d, y, t, f, col):
    d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def pill(d, y, t, f, fill, col):
    w = d.textlength(t, font=f)
    d.rounded_rectangle((RW / 2 - w / 2 - 34, y - 14, RW / 2 + w / 2 + 34, y + f.size + 18), 40, fill=fill)
    ctext(d, y, t, f, col)


SCENES = [(0, 2.6), (2.6, 5.0), (5.0, 9.0), (9.0, 12.0), (12.0, 14.6), (14.6, 18.0)]
TOTAL = SCENES[-1][1]
N = int(TOTAL * FPS)
for fi in range(N):
    t = fi / FPS
    img = base.copy(); d = ImageDraw.Draw(img)
    img.alpha_composite(logo, (60, 70))
    # big lime backdrop, slowly rotating
    lb = lime_bg.rotate(-t * 6, resample=Image.BICUBIC)
    img.alpha_composite(lb, (int(RW - lb.width * .42), int(1560 - lb.height / 2)))
    d = ImageDraw.Draw(img)
    if t < SCENES[0][1]:
        k = ease(t / .5)
        ctext(d, 300 - 80 * (1 - k), "SHAKER'IN", B(210), CREAM)
        ctext(d, 510 - 80 * (1 - k), "YOK MU?", B(210), LIMEG)
        if t > 1.2:
            pill(d, 790, "SORUN DEĞİL.", B(110), CREAM, INK)
        paste_c(img, jar(0, ice=False, ang=6 * math.sin(t * 5)), RW / 2, 1380)
    elif t < SCENES[1][1]:
        lt = t - SCENES[1][0]
        ctext(d, 330, "1. KAVANOZA", B(150), CREAM); ctext(d, 480, "BUZ DOLDUR.", B(150), LIMEG)
        J = jar(0, ice=lt > .9, lid=False)
        paste_c(img, J, RW / 2, 1230)
        d = ImageDraw.Draw(img)
        if lt < .9:  # falling cubes
            for j, (cx, sp) in enumerate([(470, 1.0), (600, 1.2), (540, .9)]):
                yy = 700 + (lt * sp) * 700
                r = 50; a = lt * 3 + j
                pts = [(cx + r * math.cos(a + i * math.pi / 2), yy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=(226, 240, 244)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    elif t < SCENES[2][1]:
        lt = t - SCENES[2][0]
        ctext(d, 260, "2. MALZEMELERİ", B(140), CREAM); ctext(d, 400, "KAŞIKLA EKLE.", B(140), LIMEG)
        lvl = min(.62, lt / 3.6 * .62)
        paste_c(img, jar(lvl, lid=False), RW / 2, 1300)
        d = ImageDraw.Draw(img)
        items = CFG["items"]
        for j, it in enumerate(items):
            if lt > j * 1.2:
                pill(d, 590 + j * 120, it, B(80), CREAM if j != 1 else LIMEG, INK)
        if lt < 1.3: paste_c(img, rum.rotate(130, expand=True, resample=Image.BICUBIC), RW / 2 + 260, 880)
        elif lt < 2.5: paste_c(img, limew, RW / 2 + 230, 900)
    elif t < SCENES[3][1]:
        lt = t - SCENES[3][0]
        ctext(d, 300, "3. KAPAĞI KAPAT,", B(130), CREAM); ctext(d, 430, "15 SANİYE SALLA.", B(130), LIMEG)
        a = 22 * math.sin(lt * 14); dx = 40 * math.sin(lt * 14 + .6)
        paste_c(img, jar(.62, ang=a), RW / 2 + dx, 1180)
        d = ImageDraw.Draw(img)
        for side in (-1, 1):
            for j in range(3):
                x = RW / 2 + side * (330 + j * 10); y = 1000 + j * 90
                d.line((x, y, x + side * 90, y - 30), fill=CREAM, width=10)
        sec = min(15, int(lt / 3 * 15) + 1)
        pill(d, 1620, f"{sec} SN", B(90), CREAM, INK)
    elif t < SCENES[4][1]:
        lt = t - SCENES[4][0]
        ctext(d, 300, "4. SÜZ.", B(160), CREAM); ctext(d, 460, "BİTTİ.", B(160), LIMEG)
        k = ease(lt / .6)
        paste_c(img, coupe, RW / 2, 1150 + 300 * (1 - k))
        d = ImageDraw.Draw(img)
        if lt > .7: pill(d, 1600, CFG["name"], B(110), LIMEG, INK)
    else:
        lt = t - SCENES[5][0]
        ctext(d, 300, "SHAKER YOK,", B(150), CREAM); ctext(d, 450, "JIGGER YOK.", B(150), CREAM)
        ctext(d, 600, "KAVANOZ VE KAŞIK YETER.", B(110), LIMEG)
        paste_c(img, coupe, RW / 2 - 250, 1130)
        c = Image.open("/home/claude/book/assets/cover_evde.png").convert("RGBA")
        c = c.resize((360, int(360 * c.height / c.width)), Image.LANCZOS).rotate(-5, expand=True, resample=Image.BICUBIC)
        paste_c(img, c, RW / 2 + 260, 1110)
        d = ImageDraw.Draw(img)
        if lt > .4:
            pill(d, 1450, "ÜCRETSİZ 5 TARİF İÇİN", B(84), CREAM, INK)
            pill(d, 1580, "YORUMLARA \"TARİF\" YAZ", B(84), LIMEG, INK)
    img.convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg",
                "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames")
