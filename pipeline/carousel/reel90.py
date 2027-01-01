"""Reels 90 (1 Ocak 2027 18:30, e-kitaplar, barmen notu, kapanış %5 indirim (Enes, 1 Ocak 2027)): 'VİSKİDEN SONRA TURŞU SUYU İÇ!' (pickleback)
Kaynak: punchdrink.com/articles/who-invented-the-pickleback-jameson-whiskey-shot (Bushwick Country Club, Brooklyn, barmen Reggie Cunningham,
2006; 'a dram of whiskey was chased by a shot of straight pickle brine'), mentalfloss.com/food/alcohol/brief-history-pickleback-shot (Mart 2006,
Brooklyn; 'they completely cut the taste'), diffordsguide.com/cocktails/recipe/2894/pickleback (viski ve soğuk salatalık turşusu suyu iki ayrı
küçük bardakta; ilk hâli burbon, bugün İrlanda viskisi). Ölçü YOK (shot kelimesi yok), marka YOK. Ses r90."""
from reel_base import *
from reel_cta import cta_kitaplar_sade
from bold import art_bottle
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel90.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (26, 50, 30); DISC = (40, 74, 42); ACC = (214, 236, 100)
WHI = (206, 128, 44); BRINE = (214, 218, 140)
WB = down(art_bottle(WHI, glass=(190, 120, 50), label="VİSKİ", cap=(30, 30, 30), h=450))
FL = floaters(90, 16, .45, .8)
SC = load_sc([(0, 2.42), (2.42, 4.38), (4.38, 6.35), (6.35, 9.65), (9.65, 17.62), (17.62, 26.06)])


def cuke(s=1.0, a=0):
    L = Image.new("RGBA", (300, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((8, 8, 292, 82), 37, fill=(70, 120, 50))
    for k in range(7): d.ellipse((30 + k * 38, 26 + 24 * (k % 2), 38 + k * 38, 34 + 24 * (k % 2)), fill=(130, 170, 80))
    return L.resize((int(300 * s), int(90 * s)), Image.LANCZOS).rotate(a, expand=True, resample=Image.BICUBIC)


def pjar(level=.8, t=0.0, scale=1.0):
    """salatalık turşusu kavanozu: turşu suyu + dik salatalıklar, kapaklı"""
    L = Image.new("RGBA", (320, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 40, 280, 90, 440
    d.rounded_rectangle((x0, top, x1, bot), 40, fill=(236, 244, 246, 60))
    y = bot - 12 - (bot - top - 40) * level
    d.rounded_rectangle((x0 + 10, y + 3 * math.sin(t * 6), x1 - 10, bot - 10), 30, fill=BRINE + (230,))
    for k, (cx, a) in enumerate(((100, 84), (160, 92), (220, 86))):
        c = cuke(1.0, a); L.alpha_composite(c, (int(cx - c.width / 2), int(bot - 20 - c.height)))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.rounded_rectangle((x0 + 10, top - 50, x1 - 10, top - 4), 12, fill=(200, 60, 70))
    d.line((x0 + 26, top + 40, x0 + 30, bot - 60), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(320 * scale), int(460 * scale)), Image.LANCZOS)


def small(level=0.0, col=WHI, t=0.0, scale=1.0):
    """küçük, kalın dipli bardak"""
    L = Image.new("RGBA", (260, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    a0, a1, t0, b0 = 30, 230, 30, 300
    d.polygon([(a0, t0), (a1, t0), (a1 - 24, b0), (a0 + 24, b0)], fill=(236, 244, 246, 50))
    if level > .01:
        y = b0 - 50 - (b0 - 50 - t0 - 20) * level
        k = (y - t0) / (b0 - t0)
        d.polygon([(a0 + 24 * k + 8, y + 2 * math.sin(t * 7)), (a1 - 24 * k - 8, y - 2 * math.sin(t * 7)), (a1 - 28, b0 - 46), (a0 + 28, b0 - 46)], fill=col)
    d.rectangle((a0 + 24, b0 - 48, a1 - 24, b0), fill=(240, 228, 210))
    d.line([(a0, t0), (a0 + 24, b0), (a1 - 24, b0), (a1, t0), (a0, t0)], fill=CREAM, width=9)
    d.line((a0 + 30, t0 + 30, a0 + 40, b0 - 80), fill=(255, 255, 255, 160), width=9)
    return L.resize((int(260 * scale), int(320 * scale)), Image.LANCZOS)


PJ = pjar(.8, 0, 1.0); PJs = PJ.resize((110, 158)); Ws = small(.7, WHI, 0, .4)


def skyline(img, lt, y=1560):
    d = ImageDraw.Draw(img); rs = random.Random(6); x = 60
    while x < 1020:
        w = rs.randint(70, 130); h = rs.randint(180, 520) * min(1, ease(lt / .6 + rs.random() * .2))
        d.rectangle((x, y - h, x + w - 10, y), fill=(18, 30, 20))
        for r in range(int(h // 50)):
            for c in range(int((w - 30) // 26)):
                if rs.random() > .45: d.rectangle((x + 10 + c * 26, y - h + 16 + r * 50, x + 22 + c * 26, y - h + 34 + r * 50), fill=(250, 220, 120))
        x += w


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [PJs, Ws]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(small(.7, WHI, t, 1.3), 4 * math.sin(t * 2.5)), PX - 220, 1280 + bob)
        paste_c(img, rot(small(.7, BRINE, t, 1.3), -4 * math.sin(t * 2.5)), PX + 100, 1280 - bob)
        paste_c(img, rot(PJ, -8 - 5 * math.sin(t * 3)), PX + 380, 1150 + bob)
        title(img, "VİSKİDEN SONRA", size=190); hook_box(img, 340, "TURŞU SUYU İÇ!", t, size=190)
        if t > 1.0: pop(img, 1790, "BARMENLERİN SIRRI", B(110), INK, t, 1.0, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KÜÇÜK BİR BARDAĞA", "VİSKİ KOY.", ACC, -1, 240)
        u = ease((lt - .3) / 1.2); paste_c(img, small(.7 * u, WHI, t, 1.6), PX, 1350 + bob * .3)
        bottle_pour(img, WB, (PX + 10, 860), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.75, stream=((PX - 10, 1200), WHI))
    elif sc == 2:
        steps(img, lt, "2. YANINA SOĞUK", "TURŞU SUYU KOY.", ACC, 1, 200)
        paste_c(img, small(.7, WHI, t, 1.2), PX - 260, 1400 + bob * .3)
        u = ease((lt - .3) / 1.2); paste_c(img, small(.7 * u, BRINE, t, 1.6), PX + 120, 1350 + bob * .3)
        bottle_pour(img, pjar(.8 - .3 * u, t, .9), (PX + 130, 880), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.75, ang_max=105, stream=((PX + 110, 1200), BRINE), width=30)
    elif sc == 3:
        steps(img, lt, "3. ÖNCE VİSKİ,", "HEMEN ARDINDAN TURŞU SUYU", ACC, -1, 130)
        # viski kalkar, boşalır; sonra turşu suyu
        uw = ease((lt - .2) / .9); ub = ease((lt - 1.6) / .9)
        lw = .7 * (1 - ease((lt - .6) / .6)); lb = .7 * (1 - ease((lt - 2.0) / .6))
        paste_c(img, rot(small(lw, WHI, t, 1.4), -40 * (uw - ease((lt - 1.2) / .3))), PX - 230, 1350 - 260 * (uw - ease((lt - 1.2) / .3)))
        paste_c(img, rot(small(lb, BRINE, t, 1.4), 40 * (ub - ease((lt - 2.6) / .3))), PX + 230, 1350 - 260 * (ub - ease((lt - 2.6) / .3)))
        if lt > .4: label(img, PX - 230, 1650, "ÖNCE", 70)
        if lt > 1.6: label(img, PX + 230, 1650, "SONRA", 70)
    elif sc == 4:
        if lt < 1.47:
            slide(img, 170, "ADI", B(170), CREAM, lt, 0, -1); pop(img, 425, "PICKLEBACK", B(200), ACC, lt, .2, rot=-2, pulse=.02)
            paste_c(img, rot(small(.7, WHI, t, 1.2), 5 * math.sin(t * 3)), PX - 160, 1250 + bob)
            paste_c(img, rot(small(.7, BRINE, t, 1.2), -5 * math.sin(t * 3)), PX + 160, 1250 - bob)
            return punch(img, lt)
        if lt < 4.11:
            skyline(img, lt - 1.47)
            slide(img, 170, "2006, NEW YORK", B(170), CREAM, lt, 1.47, -1); pop(img, 425, "BİR BARDA DOĞDU", B(160), ACC, lt, 1.83, rot=-2, pulse=.02)
            paste_c(img, rot(small(.7, WHI, t, 1.0), 5 * math.sin(t * 3)), PX - 120, 1700 + bob * .5)
            paste_c(img, rot(small(.7, BRINE, t, 1.0), -5 * math.sin(t * 3)), PX + 120, 1700 - bob * .5)
            return punch(img, lt - 1.47)
        slide(img, 170, "TUZU VE EKŞİLİĞİ", B(170), CREAM, lt, 4.11, -1); pop(img, 425, "VİSKİNİN SERT TADINI BASTIRIR", B(110), ACC, lt, 4.5, rot=-2, pulse=.02)
        paste_c(img, rot(PJ, 6 * math.sin(t * 2.4)), PX + 220, 1200 - bob)
        paste_c(img, rot(small(.7, WHI, t, 1.3), -6 * math.sin(t * 2)), PX - 240, 1250 + bob)
        if lt > 6.75: check(ImageDraw.Draw(img), PX - 240, 900, 90)
        return punch(img, lt - 4.11)
    else:
        cta_kitaplar_sade(img, lt, ai=True, indirim="%5"); parade(img, lt, t, small(.7, BRINE, t, .5))
    return punch(img, lt)


go(frame, SC, "reel90_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.0, .3, .5), ("dokme", 1, .3, 1.0, .55),
   ("kapak", 2, .0, .5, .5), ("dokme_kavanoz", 2, .3, 1.0, .5), ("kadeh", 3, .5, .3, .4), ("kadeh", 3, 1.9, .3, .4), ("kadeh", 4, .2, .3, .4), ("serefe", 4, 6.8, .8, .45)])
