"""Reels 67 (25 Aralık 18:30, e-kitaplar %20, barmen notu): 'HER KOKTEYLİ ÇALKALAMA! KURALI ÇOK BASİT.'
Kaynak: americastestkitchen.com/how-tos/10339-shaken-or-stirred-when-and-why-we-use-cocktail-shakers (sadece içki: Manhattan, Martini
karıştırılır; meyve suyu, yumurta, süt ürünü varsa çalkalanır; çalkalama havalandırır, köpürtür; karıştırma berrak, yoğun gövde),
masterclass.com/articles/when-to-shake-and-when-to-stir-a-cocktail (meyve suyu, krema, yumurta -> çalkala; tamamen içki -> karıştır;
Negroni karıştırılır; Daiquiri, Margarita çalkalanır; Manhattan çalkalanırsa bulanıklaşır). Ölçü YOK, marka YOK. Ses r67 (atempo 1.15)."""
from reel_base import *
from bold import art_bottle
from kk5 import art_shaker, art_sour, art_egg
from reel_bar import coupe
from reel_glass import glass, ice
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel67.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (34, 24, 52); DISC = (56, 40, 80); ACC = (255, 200, 90); TEAL = (110, 220, 200)
MART = (226, 236, 216); DAI = (236, 232, 180); MARG = (214, 232, 160); NEG = (200, 40, 40); MAN = (170, 60, 30)
SH = down(art_shaker(.55)); SOUR = down(art_sour(1.0)); EGG = down(art_egg()).resize((300, 260))
JB = down(art_bottle((246, 170, 40), glass=(230, 220, 200), label="MEYVE SUYU", cap=(240, 120, 30), h=360, round_=True))
CB = down(art_bottle((248, 244, 232), glass=(236, 232, 220), label="KREMA", cap=(120, 160, 210), h=340, round_=True))
GB = down(art_bottle((226, 236, 232), glass=(200, 220, 210), label="CİN", cap=(40, 110, 70), h=420))
VB = down(art_bottle((150, 40, 30), glass=(120, 60, 40), label="VERMUT", cap=(60, 20, 20), h=420))


def lime(s=70):
    L = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((4, 4, 2 * s - 4, 2 * s - 4), fill=(120, 190, 60)); d.ellipse((14, 14, 2 * s - 14, 2 * s - 14), fill=(210, 240, 150))
    for k in range(8): a = k * math.pi / 4; d.line((s, s, s + (s - 18) * math.cos(a), s + (s - 18) * math.sin(a)), fill=(120, 190, 60), width=4)
    return L


LIM = lime(); FL = floaters(67, 16, .45, .8)
SC = load_sc([(0, 2.72), (2.72, 6.51), (6.51, 9.19), (9.19, 13.95), (13.95, 28.21), (28.21, 35.39)])


def mixglass(t, stir=True, scale=1.3, col=MART, cloudy=0.0):
    """karıştırma bardağı: buz, içki, dönen bar kaşığı"""
    G = glass(.75, col, 0, t, None, 1.0, tall=True); d = ImageDraw.Draw(G); rr = random.Random(4)
    for i in range(6): ice(d, 150 + (i % 3) * 80 + 14 * math.sin(t * 6 + i), 330 + (i // 3) * 110, 42, rr.uniform(0, 3) + (t * 3 if stir else 0), 220)
    if cloudy > 0:
        w = Image.new("RGBA", G.size, (0, 0, 0, 0)); ImageDraw.Draw(w).rectangle((100, 260, 360, 660), fill=(250, 250, 250, int(150 * cloudy))); G.alpha_composite(w)
    if stir:
        x = 230 + 60 * math.sin(t * 9); d = ImageDraw.Draw(G); d.line((x, 0, 230 + 30 * math.sin(t * 9), 600), fill=(214, 218, 226), width=12); d.ellipse((x - 20, -10, x + 20, 30), fill=(214, 218, 226))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def shake(img, x, y, t, on=True, s=1.0):
    a = 22 * math.sin(t * 24) if on else 0; S_ = SH if s == 1.0 else SH.resize((int(SH.width * s), int(SH.height * s)))
    paste_c(img, rot(S_, a), x + (30 * math.sin(t * 24) if on else 0), y + (40 * math.cos(t * 24) if on else 0))


def mart(t, scale=1.0, cloudy=0.0):
    G = coupe(.8, MART, t, scale)
    if cloudy > 0:
        w = Image.new("RGBA", G.size, (0, 0, 0, 0)); ImageDraw.Draw(w).ellipse((G.width * .15, G.height * .1, G.width * .85, G.height * .5), fill=(250, 250, 250, int(170 * cloudy)))
        G.alpha_composite(w)
    return G


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [LIM]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        shake(img, PX - 250, 1180, t); paste_c(img, mixglass(t, True, 1.05), PX + 250, 1200 - bob)
        label(img, PX - 250, 1560, "ÇALKALA", 66); label(img, PX + 250, 1560, "KARIŞTIR", 66)
        title(img, "HER KOKTEYLİ", size=170); hook_box(img, 340, "ÇALKALAMA!", t, size=200)
        if t > 1.5: pop(img, 1790, "KURALI ÇOK BASİT", B(110), INK, t, 1.5, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. MEYVE SUYU, KREMA", "YA DA YUMURTA VARSA", ACC, -1, 120)
        if lt < 2.2:
            for i, (A, x) in enumerate(((JB, PX - 330), (CB, PX), (EGG, PX + 330))):
                k = ease((lt - .15 - i * .3) / .5); paste_c(img, rot(A, 6 * math.sin(t * 3 + i)), x, 1700 - 600 * k + 10 * math.sin(t * 4 + i))
            paste_c(img, SH, PX, 1700) if lt > 1.9 else None
        else:
            shake(img, PX, 1180, t, s=1.5); pop(img, 1700, "SHAKER'DA BUZLA ÇALKALA", B(90), INK, lt, 2.2, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. SADECE İÇKİ VARSA", "BARDAKTA KARIŞTIR.", ACC, 1, 160)
        if lt < .9:
            paste_c(img, rot(GB, 8), PX - 300, 1150 - bob); paste_c(img, rot(VB, -8), PX + 300, 1150 + bob)
        paste_c(img, mixglass(t, lt > .6, 1.45), PX, 1300)
        if lt > 1.2: pop(img, 1820, "BUZLA, KAŞIKLA", B(100), INK, lt, 1.2, box=CREAM)
    elif sc == 3:
        slide(img, 170, "ÇALKALANIR:", B(120), TEAL, lt, 0, -1); slide(img, 300, "MARGARITA, DAIQUIRI", B(110), CREAM, lt, .1, 1)
        paste_c(img, coupe(.8, MARG, t, 1.0, lime=True), PX - 230, 760 + bob); paste_c(img, coupe(.8, DAI, t, 1.0, lime=True), PX + 230, 760 - bob)
        if lt > 2.1:
            d = ImageDraw.Draw(img); f = B(110); tx = "KARIŞTIRILIR:"; d.text((PX - d.textlength(tx, font=f) / 2, 1100), tx, font=f, fill=ACC)
            pop(img, 1290, "MARTİNİ, MANHATTAN, NEGRONI", B(84), CREAM, lt, 2.1)
            for i, c in enumerate((MART, MAN, NEG)):
                k = ease((lt - 2.3 - i * .25) / .4); paste_c(img, coupe(.8, c, t, .85), PX - 320 + i * 320, 1600 + 300 * (1 - k) + 6 * math.sin(t * 4 + i))
    elif sc == 4:
        if lt < 3.17:
            slide(img, 170, "MEYVE SUYU, KREMA, YUMURTA", B(104), CREAM, lt, 0, -1); pop(img, 425, "İÇKİYLE ZOR KARIŞIR", B(140), ACC, lt, .3, rot=-2, pulse=.02)
            G = glass(.75, (236, 200, 120), 0, t, None, 1.4, tall=True); d2 = ImageDraw.Draw(G)
            for k in range(5): d2.ellipse((150 + k * 40, 300 + 30 * math.sin(t * 2 + k), 190 + k * 40, 340 + 30 * math.sin(t * 2 + k)), fill=(250, 246, 230))
            paste_c(img, G, PX, 1200 + bob)
            return punch(img, lt)
        if lt < 7.79:
            slide(img, 170, "ÇALKALAMAK BİRLEŞTİRİR", B(120), CREAM, lt, 3.17, -1); pop(img, 425, "HAVA KATAR, KÖPÜRTÜR", B(130), ACC, lt, 3.5, rot=-2, pulse=.02)
            if lt < 5.4: shake(img, PX, 1180, t, s=1.4)
            else:
                paste_c(img, rot(SOUR, 3 * math.sin(t * 2)), PX, 1180 + bob)
                if lt > 5.8: pop(img, 1720, "KOKTEYL HAFİFLER", B(100), INK, lt, 5.8, box=CREAM)
            return punch(img, lt)
        if lt < 12.34:
            slide(img, 170, "SADECE İÇKİYİ ÇALKALARSAN", B(110), CREAM, lt, 7.79, -1); pop(img, 425, "BULANIKLAŞIR", B(160), (255, 120, 100), lt, 8.1, rot=-2, pulse=.02)
            if lt < 9.6: shake(img, PX, 1180, t, s=1.3)
            else:
                paste_c(img, mart(t, 1.6, ease((lt - 9.6) / .8)), PX, 1220 + bob); d = ImageDraw.Draw(img); xmark(d, PX + 300, 950, 60)
                if lt > 10.4: pop(img, 1720, "DOKUSU BOZULUR", B(100), INK, lt, 10.4, box=CREAM)
            return punch(img, lt)
        slide(img, 170, "KARIŞTIRINCA", B(170), CREAM, lt, 12.34, -1); pop(img, 425, "BERRAK VE YOĞUN KALIR", B(120), TEAL, lt, 12.6, rot=-2, pulse=.02)
        paste_c(img, mixglass(t, True, 1.0), PX - 250, 1220 - bob); paste_c(img, mart(t, 1.15), PX + 230, 1250 + bob)
        d = ImageDraw.Draw(img); check(d, PX + 230, 1560, 60)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, coupe(.8, DAI, t, .5, lime=True))
    return punch(img, lt)


go(frame, SC, "reel67_frames", OUT, ONLY, [("calkalama", 0, .1, 1.6, .45), ("pop", 0, 1.5, .3, .5), ("buz", 1, .3, .25, .4), ("buz", 1, .6, .25, .4),
   ("calkalama", 1, 2.2, 1.5, .6), ("buz", 2, .7, .25, .35), ("buz", 2, 1.1, .25, .35), ("kadeh", 3, .2, .3, .4), ("kadeh", 3, 2.3, .3, .4),
   ("calkalama", 4, 3.2, 2.0, .5), ("calkalama", 4, 7.8, 1.7, .5), ("kadeh", 4, 12.5, .3, .4)], "muzik_kis")
