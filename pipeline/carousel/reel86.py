"""Reels 86 (31 Aralık 15:30, e-kitaplar %20): 'CİN TONİĞE LİMON YERİNE PORTAKAL AT!'
Kaynak: copenhagendistillery.com/cocktails/orange-gin-and-tonic (buzlu highball, cin, üstüne tonik, portakal dilimi; 'brings forth the
fruity notes of the gin, bringing down the herbal taste of the tonic'), rachelcooks.com/2020/11/23/orange-gin-and-tonic (portakallı cin tonik),
chowhound.com/1965407/no-more-limes-gin-tonic (lime her cine uymaz, 'many gins are made with citrus peels'). Ölçü YOK, marka YOK. Ses r86.
reel71 iskeleti (salatalık yerine portakal)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel86.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (70, 30, 12); DISC = (110, 50, 18); ACC = (255, 176, 60)
GIN = (226, 238, 236); TON = (236, 244, 240); MIX = (236, 230, 214)
ORANGE = ((236, 120, 30), (255, 170, 50), (255, 214, 140))
LEMONC = ((246, 214, 40), (255, 240, 150), (255, 248, 196))
CB = down(art_bottle(GIN, glass=(200, 226, 220), label="CİN", cap=(40, 90, 70), h=450))
TB = down(art_bottle(TON, glass=(170, 210, 190), label="TONİK", cap=(230, 200, 60), h=440))
SL = half(ORANGE, 60); SLs = SL.resize((70, 70)); OW = whole(ORANGE, 120); LW = whole(LEMONC, 100)
FL = floaters(86, 16, .45, .8)
SC = load_sc([(0, 2.72), (2.72, 5.61), (5.61, 7.55), (7.55, 10.07), (10.07, 21.77), (21.77, 30.71)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, slices=0, bub=False, drop=None):
    G = glass(level, col, n, t, scale=1.0, tall=True, bubbles=bub); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    for k in range(slices):
        y = 700 - (max(level, .3) * 520) * (k + 1) / (slices + 1)
        L.alpha_composite(SL.resize((120, 120)).rotate(25 * k + 8 * math.sin(t * 2 + k), resample=Image.BICUBIC), (180 + 80 * (k % 2), int(y)))
    if drop is not None:
        L.alpha_composite(SL.resize((120, 120)).rotate(drop * 300, resample=Image.BICUBIC), (220, int(-40 + drop * 560)))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [SLs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.82, 5, t, 1.35, slices=2, bub=True), 2 * math.sin(t * 2.5)), PX, 1240 + bob)
        paste_c(img, rot(CB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob)
        paste_c(img, rot(OW, -10 - 6 * math.sin(t * 3)), PX + 360, 1250 + bob)
        title(img, "CİN TONİĞE", size=190); hook_box(img, 340, "PORTAKAL AT!", t, size=200)
        if t > 1.2: pop(img, 1790, "LİMON YERİNE", B(110), INK, t, 1.2, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "CİNİ DÖK.", ACC, -1, 230)
        if lt < .9:
            n = min(6, int(lt / .15)); paste_c(img, tall(0, n, t, 1.4), PX, 1300 + bob * .3)
            if n < 6: u = (lt % .15) / .15; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
        else:
            u = ease((lt - .9) / 1.0); paste_c(img, tall(.3 * u, 6, t, 1.4, GIN), PX, 1300 + bob * .3)
            bottle_pour(img, CB, (PX + 10, 800), lt - .9, t_in=0, t_tilt=.05, t_back=1.3, t_out=1.6, stream=((PX - 10, 1120), GIN))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "SOĞUK TONİK EKLE.", ACC, 1, 190); u = ease((lt - .2) / 1.4)
        paste_c(img, tall(.3 + .52 * u, 6, t, 1.4, MIX, bub=True), PX, 1300 + bob * .3)
        bottle_pour(img, TB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.5, t_out=1.8, stream=((PX - 10, 1060), TON))
    elif sc == 3:
        steps(img, lt, "3. İNCE BİR PORTAKAL", "DİLİMİNİ AT.", ACC, -1, 200)
        if lt < .9:
            paste_c(img, tall(.82, 6, t, 1.4, bub=True), PX, 1300 + bob * .3)
            paste_c(img, rot(OW, 6 * math.sin(t * 4)), PX - 40, 720)
            if lt > .3: paste_c(img, rot(SL.resize((180, 180)), lt * 80), PX + 160, 720)
        else:
            u = min(1, (lt - .9) / .9); paste_c(img, tall(.82, 6, t, 1.4, slices=1 if u >= 1 else 0, bub=True, drop=None if u >= 1 else u), PX, 1300 + bob * .3)
            if lt > 1.9: label(img, PX, 1790, "PORTAKAL", 80)
    elif sc == 4:
        if lt < 3.42:
            slide(img, 170, "PORTAKAL LİMONDAN", B(150), CREAM, lt, 0, -1); pop(img, 425, "DAHA TATLI, DAHA AZ EKŞİ", B(116), ACC, lt, .6, rot=-2, pulse=.02)
            a = 8 * math.sin(t * 2.5); d = ImageDraw.Draw(img); cx, cy = PX, 1450
            d.polygon([(cx - 40, cy + 220), (cx + 40, cy + 220), (cx, cy + 20)], fill=CREAM)
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            d.line((cx - 380 * ca, cy - 380 * sa + 20, cx + 380 * ca, cy + 380 * sa + 20), fill=CREAM, width=18)
            paste_c(img, OW, cx - 330 * ca, cy - 330 * sa - 100); paste_c(img, LW, cx + 330 * ca, cy + 330 * sa - 90)
            if lt > 1.4: label(img, PX - 300, 1780, "TATLI", 74)
            if lt > 2.0: label(img, PX + 300, 1780, "EKŞİ", 74)
            return punch(img, lt)
        if lt < 5.77:
            slide(img, 170, "CİNİN MEYVEMSİ", B(170), CREAM, lt, 3.42, -1); pop(img, 425, "KOKUSUNU ÖNE ÇIKARIR", B(130), ACC, lt, 3.8, rot=-2, pulse=.02)
            paste_c(img, rot(CB, 6 * math.sin(t * 2.4)), PX - 220, 1150 - bob); paste_c(img, rot(OW, 8 * math.sin(t * 2)), PX + 250, 1200 + bob)
            d = ImageDraw.Draw(img); d.text((PX - 30, 1080), "+", font=B(140), fill=ACC)
            return punch(img, lt - 3.42)
        if lt < 7.88:
            slide(img, 170, "TONİĞİN ACIMSI", B(170), CREAM, lt, 5.77, -1); pop(img, 425, "TADINI YUMUŞATIR", B(150), ACC, lt, 6.1, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.82, 6, t, 1.1, slices=2, bub=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            if lt > 6.6: check(ImageDraw.Draw(img), PX + 300, 900, 90)
            return punch(img, lt - 5.77)
        slide(img, 170, "KIŞIN HER EVDE VAR,", B(150), CREAM, lt, 7.88, -1); pop(img, 425, "LİMON BİTİNCE DE OLUR", B(124), ACC, lt, 9.0, rot=-2, pulse=.02)
        for k, x in enumerate((PX - 300, PX, PX + 300)):
            if lt > 8.2 + k * .3: paste_c(img, rot(OW, 10 * math.sin(t * 3 + k)), x, 1250 + 20 * math.sin(t * 3 + k))
        return punch(img, lt - 7.88)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.82, 5, t, .42, slices=1))
    return punch(img, lt)


go(frame, SC, "reel86_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.2, .3, .5)] + [("buz", 1, .05 + k * .15, .15, .5) for k in range(6)] +
   [("dokme", 1, 1.0, .8, .6), ("kopuk_dokme", 2, .2, 1.4, .65), ("plop", 3, 1.75, .3, .5), ("kadeh", 4, .5, .3, .4), ("serefe", 4, 8.4, .8, .45)])
