"""Reels 89 (1 Ocak 2027 15:30, e-kitaplar, kapanış %5 indirim (Enes, 1 Ocak 2027)): 'VOTKAYI MEYVE SUYU YERİNE SODAYLA İÇ! LİMON SIK.'
Kaynak: healthline.com/health/food-nutrition/vodka-calories (votka 'Sugar: 0 g'; portakal suyu 1 bardak 117 kalori, 20,3 g şeker;
'soda water or club soda with a squeeze of lemon or lime' düşük şekerli karışım), vinepair.com/articles/calorie-count-in-every-spirit-
and-cocktail-ingredient (club soda 0 kalori, portakal suyu 13 kalori/oz). Ölçü YOK, marka YOK, gaz uyarısı YOK. Ses r89.
reel86 iskeleti (cin tonik portakal yerine votka soda limon). Kapanış cta_kitaplar_sade (1 Ocak: %20 bitti, Enes'e soruldu)."""
from reel_base import *
from reel_cta import cta_kitaplar_sade
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel89.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (20, 52, 78); DISC = (30, 76, 110); ACC = (250, 226, 90)
VOD = (232, 240, 244); SODA = (236, 244, 248); MIX = (228, 238, 240)
LEMONC = ((236, 200, 30), (252, 232, 120), (255, 246, 190)); ORANGE = ((236, 120, 30), (255, 170, 50), (255, 214, 140))
VB = down(art_bottle(VOD, glass=(210, 226, 236), label="VOTKA", cap=(180, 30, 40), h=450))
SB = down(art_bottle(SODA, glass=(170, 214, 226), label="SODA", cap=(40, 120, 200), h=440))
SL = half(LEMONC, 60); SLs = SL.resize((70, 70)); LW = whole(LEMONC, 120); OW = whole(ORANGE, 100)
FL = floaters(89, 16, .45, .8)
SC = load_sc([(0, 2.31), (2.31, 4.71), (4.71, 6.73), (6.73, 9.05), (9.05, 15.46), (15.46, 25.6)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, slices=0, bub=False, drop=None):
    G = glass(level, col, n, t, scale=1.0, tall=True, bubbles=bub); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    for k in range(slices):
        y = 700 - (max(level, .3) * 520) * (k + 1) / (slices + 1)
        L.alpha_composite(SL.resize((120, 120)).rotate(25 * k + 8 * math.sin(t * 2 + k), resample=Image.BICUBIC), (180 + 80 * (k % 2), int(y)))
    if drop is not None:
        L.alpha_composite(SL.resize((120, 120)).rotate(drop * 300, resample=Image.BICUBIC), (220, int(-40 + drop * 560)))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def carton(scale=1.0):
    """meyve suyu kutusu (markasız)"""
    L = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40, 110), (150, 40), (260, 110)], fill=(250, 190, 80)); d.rectangle((40, 110, 260, 460), fill=(255, 150, 40))
    d.rectangle((40, 110, 260, 140), fill=(250, 190, 80)); d.rectangle((200, 20, 232, 70), fill=(230, 230, 230))
    d.ellipse((90, 220, 210, 340), fill=(255, 196, 80)); d.ellipse((110, 240, 190, 320), fill=(255, 220, 140))
    d.text((150 - d.textlength("MEYVE SUYU", font=B(46)) / 2, 370), "MEYVE SUYU", font=B(46), fill=(60, 30, 10))
    return L.resize((int(300 * scale), int(480 * scale)), Image.LANCZOS)


CT = carton(.9)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [SLs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.82, 5, t, 1.35, slices=2, bub=True), 2 * math.sin(t * 2.5)), PX, 1240 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob)
        paste_c(img, rot(SB, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + bob)
        title(img, "VOTKAYI SODAYLA İÇ!", size=170); hook_box(img, 340, "LİMON SIK!", t, size=210)
        if t > 1.0: pop(img, 1790, "MEYVE SUYU YERİNE", B(110), INK, t, 1.0, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "VOTKAYI DÖK.", ACC, -1, 230)
        if lt < .9:
            n = min(6, int(lt / .15)); paste_c(img, tall(0, n, t, 1.4), PX, 1300 + bob * .3)
            if n < 6: u = (lt % .15) / .15; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
        else:
            u = ease((lt - .9) / 1.0); paste_c(img, tall(.3 * u, 6, t, 1.4, VOD), PX, 1300 + bob * .3)
            bottle_pour(img, VB, (PX + 10, 800), lt - .9, t_in=0, t_tilt=.05, t_back=1.3, t_out=1.6, stream=((PX - 10, 1120), VOD))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "SOĞUK SODA EKLE.", ACC, 1, 200); u = ease((lt - .2) / 1.4)
        paste_c(img, tall(.3 + .52 * u, 6, t, 1.4, MIX, bub=True), PX, 1300 + bob * .3)
        bottle_pour(img, SB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.5, t_out=1.8, stream=((PX - 10, 1060), SODA))
    elif sc == 3:
        steps(img, lt, "3. BİR DİLİM LİMONU", "SIK, BARDAĞA AT.", ACC, -1, 200)
        if lt < 1.0:
            paste_c(img, tall(.82, 6, t, 1.4, bub=True), PX, 1300 + bob * .3)
            from reel_party import squeeze_scene
            squeeze_scene(img, lt, PX, 700, LEMONC, paste_c, target_y=1000, dur=1.0)
        else:
            u = min(1, (lt - 1.0) / .8); paste_c(img, tall(.82, 6, t, 1.4, slices=1 if u >= 1 else 0, bub=True, drop=None if u >= 1 else u), PX, 1300 + bob * .3)
            if lt > 1.9: label(img, PX, 1790, "LİMON", 80)
    elif sc == 4:
        if lt < 3.36:
            slide(img, 170, "MEYVE SUYUNDA", B(170), CREAM, lt, 0, -1); pop(img, 425, "ŞEKER VE KALORİ VAR", B(140), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(CT, 6 * math.sin(t * 2.5)), PX - 250, 1200 + bob)
            paste_c(img, rot(SB, -6 * math.sin(t * 2.5)), PX + 250, 1200 - bob)
            d = ImageDraw.Draw(img)
            if lt > .9: xmark(d, PX - 250, 850, 90)
            if lt > 2.51:
                check(d, PX + 250, 850, 90); label(img, PX + 250, 1700, "SODADA YOK", 74)
            return punch(img, lt)
        if lt < 5.16:
            slide(img, 170, "VOTKANIN TADI", B(170), CREAM, lt, 3.36, -1); pop(img, 425, "TEMİZ KALIR", B(170), ACC, lt, 3.7, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.82, 6, t, 1.1, slices=1, bub=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            paste_c(img, rot(VB, 8 * math.sin(t * 2)), PX - 330, 1200 - bob)
            return punch(img, lt - 3.36)
        slide(img, 170, "LİMON DA", B(170), CREAM, lt, 5.16, -1); pop(img, 425, "FERAHLIK KATAR", B(160), ACC, lt, 5.46, rot=-2, pulse=.02)
        for k, x in enumerate((PX - 300, PX, PX + 300)):
            if lt > 5.36 + k * .25: paste_c(img, rot(LW, 10 * math.sin(t * 3 + k)), x, 1250 + 20 * math.sin(t * 3 + k))
        return punch(img, lt - 5.16)
    else:
        cta_kitaplar_sade(img, lt, indirim="%5"); parade(img, lt, t, tall(.82, 5, t, .42, slices=1))
    return punch(img, lt)


go(frame, SC, "reel89_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.0, .3, .5)] + [("buz", 1, .05 + k * .15, .15, .5) for k in range(6)] +
   [("dokme", 1, 1.0, .8, .6), ("kopuk_dokme", 2, .2, 1.4, .65), ("plop", 3, 1.75, .3, .5), ("kadeh", 4, .5, .3, .4), ("serefe", 4, 5.46, .8, .45)])
