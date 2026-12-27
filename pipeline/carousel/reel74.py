"""Reels 74 (27 Aralık 15:30, e-kitaplar %20): 'VİSKİYE PORTAKAL KABUĞU SIK! KOKUSU BAMBAŞKA OLUR.'
Kaynak: vinepair.com/wine-blog/why-good-cocktail-bars-twist-your-citrus-peel ('expressing the orange peel lets fragrant oils loose';
'float the citrus oils on the drink, both for flavor and smell'; tatlandırmadan portakal aroması), diffordsguide.com/g/1269/cocktail-garnishes/
citrus-zest-twists (kabuğu bükünce yağ içkinin yüzeyine sıçrar, aroma ve algılanan tat değişir; arkada az beyaz kısım), viski üreticisinin
garnitür rehberi (soyacakla uzun şerit, 'avoiding too much pith'; portakal yağı viskinin derinliğini ortaya çıkarır). Ölçü YOK, marka YOK. Ses r74 (atempo 1.24)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass
from reel_bar import peel
from reel_party import whole, half, _drops
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel74.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (52, 30, 22); DISC = (86, 48, 28); ACC = (255, 170, 60)
WH = (206, 128, 44); ORANGE = ((240, 140, 30), (250, 176, 60), (255, 214, 140)); OIL = (255, 200, 90, 230)
VB = down(art_bottle(WH, glass=(214, 170, 110), label="VİSKİ", cap=(40, 30, 26), h=450))
OR = whole(ORANGE, 150); ORs = whole(ORANGE, 60); HF = half(ORANGE, 70); PL = peel(0, 1.0); PLs = peel(0, .45)
FL = floaters(74, 24, .55, .95)
SC = load_sc([(0, 3.12), (3.12, 8.07), (8.07, 10.57), (10.57, 15.77), (15.77, 27.96), (27.96, 35.0)])


def rocks(level=.45, n=3, t=0.0, scale=1.5, pl=False):
    G = glass(level, WH, n, t, scale=1.0)
    if pl: G.alpha_composite(peel(-30 + 4 * math.sin(t * 2), .9), (190, 40))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def peeler(scale=1.0):
    L = Image.new("RGBA", (380, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((150, 40, 370, 80), 20, fill=(60, 120, 170)); d.rounded_rectangle((20, 30, 160, 90), 14, outline=(200, 206, 214), width=10)
    d.line((40, 60, 140, 60), fill=(230, 234, 240), width=8)
    return L.resize((int(380 * scale), int(120 * scale)), Image.LANCZOS)


PEELER = peeler(1.0)


def folded(u, scale=1.0):
    """kabuk ortadan ikiye bükülür: u 0 düz, 1 tam bükük (renkli yüz aşağıda)"""
    a = 70 * u; P = peel(0, scale); w, h = P.size
    Lh = P.crop((0, 0, w // 2, h)).rotate(-a, expand=True, resample=Image.BICUBIC); Rh = P.crop((w // 2, 0, w, h)).rotate(a, expand=True, resample=Image.BICUBIC)
    C = Image.new("RGBA", (w + 80, h + 260), (0, 0, 0, 0))
    C.alpha_composite(Lh, (int(w // 2 + 40 - Lh.width + 10 * u), int(40 + 80 * u - (Lh.height - h) / 2)))
    C.alpha_composite(Rh, (int(w // 2 + 30 - 10 * u), int(40 + 80 * u - (Rh.height - h) / 2)))
    return C


def mist(img, cx, cy, lt, seed=1, n=22):
    d = ImageDraw.Draw(img); rr = random.Random(seed)
    for i in range(n):
        a = rr.uniform(math.pi * .2, math.pi * .8); v = rr.uniform(200, 520); r = rr.uniform(5, 11) * max(0, 1 - lt * 1.2)
        x = cx + math.cos(a) * v * lt * (1 if i % 2 else -1) * .6; y = cy + math.sin(a) * v * lt
        if r > 1: d.ellipse((x - r, y - r, x + r, y + r), fill=OIL)


def aroma(img, cx, cy, t, n=3, col=(255, 200, 110, 190)):
    d = ImageDraw.Draw(img)
    for k in range(n):
        x = cx - 90 + k * 90; ph = t * 3 + k
        d.line([(x + 22 * math.sin(ph + j * .7), cy - j * 26) for j in range(9)], fill=col, width=10, joint="curve")


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [ORs, PLs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(rocks(.5, 3, t, 1.6, pl=True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(OR, -10 - 6 * math.sin(t * 3)), PX + 360, 1320 + bob)
        title(img, "VİSKİYE", size=200); hook_box(img, 340, "PORTAKAL KABUĞU SIK!", t, size=150)
        if t > 1.4: aroma(img, PX, 980, t)
        if t > 1.6: pop(img, 1790, "KOKUSU BAMBAŞKA OLUR", B(100), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SOYACAKLA İNCE BİR", "KABUK ŞERİDİ KES.", ACC, -1, 170)
        paste_c(img, rot(OR, 6 * math.sin(t * 2)), PX, 1250 + bob)
        u = min(1, lt / 2.4); px = PX - 260 + 520 * ease(u)
        if lt < 2.6:
            paste_c(img, rot(PEELER, -8), px + 120, 1060 + 10 * math.sin(lt * 20))
            P = peel(0, .3 + .9 * ease(u)); paste_c(img, rot(P, 10 * math.sin(lt * 9)), px - P.width / 2 + 60, 1000 - 60 * u)
        else:
            k = ease((lt - 2.6) / .5); paste_c(img, rot(PL, -12 + 8 * math.sin(t * 3)), PX, 1000 - 200 * k)
            if lt > 2.75:
                pop(img, 1640, "BEYAZ KISMI AZ OLSUN", B(100), INK, lt, 2.75, box=ACC)
                if lt > 3.3: label(img, PX, 1780, "BEYAZ KISIM ACIDIR", 70)
    elif sc == 2:
        steps(img, lt, "2. VİSKİYİ BARDAĞA DÖK,", "İSTERSEN BUZ EKLE.", ACC, 1, 170); u = ease((lt - .2) / 1.3)
        n = 0 if lt < 1.4 else min(3, int((lt - 1.4) / .25) + 1)
        paste_c(img, rocks(.1 + .4 * u, n, t, 1.7), PX, 1350 + bob)
        bottle_pour(img, VB, (PX + 10, 880), lt, t_in=0, t_tilt=.12, t_back=1.3, t_out=1.6, stream=((PX - 10, 1220), WH))
    elif sc == 3:
        if lt < 3.3:
            steps(img, lt, "3. KABUĞU BARDAĞIN", "ÜSTÜNDE TUT.", ACC, -1, 190)
            paste_c(img, rot(rocks(.5, 3, t, 1.7), 2 * math.sin(t * 2.5)), PX, 1400 + bob); paste_c(img, rot(PL, 6 * math.sin(t * 4)), PX + 30 * math.sin(t * 2), 960 + bob)
            if lt > 1.2: label(img, PX, 1100, "RENKLİ YÜZÜ VİSKİYE BAKSIN", 64)
        elif lt < 4.24:
            steps(img, lt - 3.3, "3. İKİYE BÜK!", "YAĞ VİSKİYE SIÇRAR.", ACC, 1, 170); u = ease((lt - 3.3) / .3)
            paste_c(img, rot(rocks(.5, 3, t, 1.7), 2 * math.sin(t * 2.5)), PX, 1400 + bob); paste_c(img, folded(u), PX, 1000)
            if lt > 3.45: mist(img, PX, 1040, lt - 3.45, seed=3)
        else:
            steps(img, lt - 4.24, "SONRA", "BARDAĞA AT.", ACC, -1, 190); u = ease((lt - 4.24) / .5)
            paste_c(img, rot(rocks(.5, 3, t, 1.7, pl=u > .95), 2 * math.sin(t * 2.5)), PX, 1400 + bob)
            if u < .95: paste_c(img, rot(folded(1, .8), 40 * u), PX + 40 * u, 1000 + 260 * u)
    elif sc == 4:
        if lt < 3.72:
            slide(img, 170, "BÜKÜNCE KABUKTAKİ YAĞ", B(124), CREAM, lt, 0, -1); pop(img, 425, "VİSKİNİN ÜSTÜNE SIÇRAR", B(120), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(rocks(.5, 3, t, 1.6), 2 * math.sin(t * 2.5)), PX, 1420 + bob); k = (lt * 1.3) % 1.3
            paste_c(img, folded(min(1, k / .3), .9), PX, 980); mist(img, PX, 1020, k, seed=int(lt / 1.3) + 5)
            return punch(img, lt)
        if lt < 8.63:
            slide(img, 170, "ÖNCE PORTAKAL KOKUSU", B(130), CREAM, lt, 3.72, -1); pop(img, 425, "TATLANDIRMADAN DERİNLEŞTİRİR", B(98), ACC, lt, 4.0, rot=-2, pulse=.02)
            paste_c(img, rot(rocks(.5, 3, t, 1.4, pl=True), 3 * math.sin(t * 3)), PX, 1250 + bob); aroma(img, PX, 1000, t)
            d = ImageDraw.Draw(img)
            if lt > 5.0: label(img, PX - 240, 1640, "KOKU", 76); check(d, PX - 240, 1800, 60)
            if lt > 5.8: label(img, PX + 240, 1640, "ŞEKER", 76); xmark(ImageDraw.Draw(img), PX + 240, 1800, 60)
            return punch(img, lt - 3.72)
        slide(img, 170, "BARMENLER KLASİK VİSKİ", B(124), CREAM, lt, 8.63, -1); pop(img, 425, "KOKTEYLLERİNE DE SIKAR", B(124), ACC, lt, 8.9, rot=-2, pulse=.02)
        for k, x in enumerate((PX - 300, PX, PX + 300)):
            if lt > 9.2 + k * .35: paste_c(img, rot(rocks(.5, 2, t + k, .9, pl=True), 4 * math.sin(t * 3 + k)), x, 1250 + 12 * math.sin(t * 3 + k))
        for k in range(3):
            if lt > 10.4 + k * .3: check(ImageDraw.Draw(img), PX - 300 + k * 300, 1700, 60)
        return punch(img, lt - 8.63)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, rocks(.5, 3, t, .5, pl=True))
    return punch(img, lt)


go(frame, SC, "reel74_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5), ("kapak", 1, .3, .6, .4), ("kapak", 1, 1.3, .6, .4),
   ("dokme", 2, .3, 1.0, .6)] + [("buz", 2, 1.4 + k * .25, .22, .5) for k in range(3)] +
   [("pop", 3, 3.4, .3, .55), ("plop", 3, 4.7, .5, .5), ("pop", 4, .3, .3, .4), ("kadeh", 4, 9.4, .3, .4), ("serefe", 4, 10.6, .8, .45)])
