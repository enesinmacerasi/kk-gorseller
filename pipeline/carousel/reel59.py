"""Reels 59 (22 Aralık 21:00, Kalabalığa Kokteyl): 'İTALYANLAR KÖPÜKLÜ ŞARABA ÇİLEK KATAR!' (ülke + şarap kalıbı; Rossini)
Kaynak: en.wikipedia.org/wiki/Rossini_(cocktail) (köpüklü şarap + çilek püresi; besteci Gioachino Rossini'nin adı; Bellini'nin en
popüler alternatifi, aynı hazırlık: püre kadehe, üstüne köpüklü), saveur.com/article/recipes/classic-rossini (çileğin sapını al, blenderda
püre; püre önce kadehe, üstüne soğuk köpüklü), diffordsguide.com/cocktails/recipe/1697/rossini ('Venedik'te en popüler Bellini
varyasyonlarından'). Kalabalık püfü: püre önceden hazırlanır. Ölçü YOK, marka YOK. Ses r59."""
from reel_base import *
from reel_bar import flute, bubbly
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel59.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (40, 70, 50); DISC = (60, 100, 70); ACC = (255, 200, 210); RED = (204, 30, 60); PINK = (244, 150, 160); FIZZ = (250, 236, 180)
SEKT = bubbly(cork=0, cage=0, foil=0, scale=.62, label="KÖPÜKLÜ"); SEKT = SEKT.crop(SEKT.getbbox())


def berry(s=1.0, ang=0.0):
    L = Image.new("RGBA", (160, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(80, 186), (14, 70), (26, 44), (80, 36), (134, 44), (146, 70)], fill=RED); d.ellipse((12, 34, 148, 120), fill=RED)
    for k in range(14): x = 34 + (k * 37) % 96; y = 60 + (k * 23) % 100; d.ellipse((x - 4, y - 6, x + 4, y + 6), fill=(255, 220, 120))
    d.polygon([(80, 44), (30, 20), (60, 34), (50, 0), (80, 28), (110, 0), (100, 34), (130, 20)], fill=(70, 150, 60))
    return L.resize((int(160 * s), int(190 * s)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)


BER = berry(.8); FL = floaters(59, 14, .4, .7)


def blender(level=0.0, col=RED, t=0.0, spin=0.0, s=1.0):
    L = Image.new("RGBA", (420, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(70, 80), (350, 80), (310, 520), (110, 520)], fill=(236, 244, 246, 70))
    if level > .01:
        y = 510 - 420 * level; w = 10 * math.sin(t * 20) * spin
        d.polygon([(70 + (y - 80) * 40 / 440, y + w), (350 - (y - 80) * 40 / 440, y - w), (310, 515), (110, 515)], fill=col)
    d.line([(70, 80), (110, 520), (310, 520), (350, 80)], fill=CREAM, width=9); d.rounded_rectangle((60, 50, 360, 90), 14, fill=(60, 60, 70))
    d.rounded_rectangle((80, 520, 340, 740), 30, fill=(214, 34, 44)); d.ellipse((180, 600, 240, 660), fill=CREAM)
    if spin > .1:
        for k in range(3): an = t * 30 + k * 2.1; d.line((210, 470, 210 + 70 * math.cos(an), 470 + 20 * math.sin(an)), fill=(220, 220, 230), width=10)
    return L.resize((int(420 * s), int(760 * s)), Image.LANCZOS)


def mix(a, b, u): return tuple(int(x + (y - x) * max(0, min(1, u))) for x, y in zip(a, b))


SC = load_sc([(0, 4.25), (4.25, 6.93), (6.93, 9.63), (9.63, 12.56), (12.56, 25.36), (25.36, 34.63)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [BER]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(flute(.8, t, 1.7, PINK), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(SEKT, 14 + 6 * math.sin(t * 3)), PX - 360, 1150 - bob)
        for k in range(3): paste_c(img, berry(.9, 20 * math.sin(t * 3 + k)), PX + 330, 1000 + k * 190 + 10 * math.sin(t * 4 + k))
        title(img, "İTALYANLAR KÖPÜKLÜ", size=150); hook_box(img, 340, "ŞARABA ÇİLEK KATAR!", t, size=130)
        if t > 2.0: pop(img, 1760, "ADI: ROSSINI", B(130), INK, t, 2.0, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ÇİLEKLERİ", "PÜRE YAP.", ACC, -1, 230); n = min(5, int(lt / .22)); spin = 1.0 if lt > 1.2 else 0
        paste_c(img, rot(blender(.35 * ease((lt - 1.2) / .8) + .05 * n, RED if lt > 1.4 else (230, 90, 100), t, spin, 1.3), 3 * math.sin(t * 40) * spin), PX, 1240)
        if n < 5: u = (lt % .22) / .22; paste_c(img, berry(.8, lt * 300), PX + 30 * math.sin(n * 2), 640 + 380 * u * u)
        if lt > 1.3: pop(img, 1800, "SAPINI AL, BLENDERDA PÜRE YAP", B(84), INK, lt, 1.3, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. KADEHLERE ÖNCE", "ÇİLEK PÜRESİ.", ACC, 1, 220)
        for k in range(3):
            u = ease((lt - .3 - k * .6) / .5); x = PX + (k - 1) * 300
            paste_c(img, flute(.2 * u, t, 1.25, RED), x, 1300 + 6 * math.sin(t * 3 + k))
            if 0 < lt - .3 - k * .6 < .6: d = ImageDraw.Draw(img); d.ellipse((x - 50, 820, x + 30, 880), fill=(200, 200, 210)); d.line((x + 20, 850, x + 160, 760), fill=(200, 200, 210), width=14); d.line((x - 10, 880, x - 10, 960), fill=RED, width=12)
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE SOĞUK", "KÖPÜKLÜ ŞARAP.", ACC, -1, 210); u = ease((lt - .3) / 2.0)
        paste_c(img, flute(.2 + .65 * u, t, 1.7, mix(RED, PINK, u * 1.3), foam=.5 * u * (1 - ease((lt - 2.4) / .5))), PX, 1300 + bob * .3)
        bottle_pour(img, SEKT, (PX + 60, 780), lt, t_in=0, t_tilt=.2, t_back=2.2, t_out=2.6, stream=((PX - 10, 1000), FIZZ))
        if lt > 1.0: pop(img, 1800, "YAVAŞÇA DOLDUR", B(96), INK, lt, 1.0, box=CREAM)
    elif sc == 4:
        if lt < 6.2:
            slide(img, 170, "ADINI BESTECİDEN ALIR", B(130), CREAM, lt, 0, -1); pop(img, 425, "ROSSINI", B(190), ACC, lt, .5, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img)
            for k in range(6):  # süzülen notalar
                x = 140 + k * 160 + 30 * math.sin(t * 2 + k); y = 800 + 60 * math.sin(t * 3 + k * 1.3)
                d.ellipse((x - 34, y + 60, x + 22, y + 100), fill=CREAM); d.line((x + 18, y + 80, x + 18, y - 40), fill=CREAM, width=10); d.line((x + 18, y - 40, x + 60, y - 10), fill=CREAM, width=10)
            paste_c(img, flute(.8, t, 1.0, PINK), PX - 200, 1180 + bob); paste_c(img, flute(.8, t, 1.0, (252, 196, 130)), PX + 200, 1180 - bob)
            label(img, PX - 200, 1420, "ROSSINI: ÇİLEK", 58); label(img, PX + 200, 1420, "BELLINI: ŞEFTALİ", 58)
            panel(img, lt, 1540, 1820, BG, 2.0)
            fade_lines(img, 1580, ["Venedik'te Bellini'nin", "en sevilen kardeşi."], lt, 2.2, step=1.4, size=64, gap=96)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA:", B(160), CREAM, lt, 6.2, -1); pop(img, 425, "PÜREYİ ÖNCEDEN HAZIRLA", B(120), ACC, lt, 6.6, rot=-2, pulse=.02)
        paste_c(img, blender(.6, RED, t, 0, .62), PX + 340, 930 + bob)
        for k in range(5):
            x = 180 + k * 180; u = ease((lt - 8.6 - k * .5) / .5); paste_c(img, flute(.2 + .6 * u, t, .75, mix(RED, PINK, u)), x, 1420 + 5 * math.sin(t * 3 + k))
        if lt > 8.4: pop(img, 1800, "MİSAFİR GELİNCE KÖPÜKLÜYÜ DOLDUR", B(76), INK, lt, 8.4, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, flute(.8, t, .5, PINK))
    return punch(img, lt)


go(frame, SC, "reel59_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 2.0, .3, .5)] + [("plop", 1, .1 + k * .22, .2, .4) for k in range(5)] + [("_calkalama_kaynak", 1, 1.2, 1.4, .4),
   ("dokme", 2, .3, .5, .4), ("dokme", 2, .9, .5, .4), ("dokme", 2, 1.5, .5, .4), ("kopuk_dokme", 3, .3, 2.0, .6), ("kadeh", 4, .5, .3, .4), ("kadeh", 4, 6.6, .3, .4), ("serefe", 4, 9.5, .8, .5)], "muzik_yilbasi")
