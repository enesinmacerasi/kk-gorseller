"""Reels 80 (29 Aralık 15:30, e-kitaplar %20): 'VOTKAYA NAR SUYU KAT! BİRAZ DA LİMON SIK.'
Kaynak: saveur.com/fresh-pomegranate-juice-vodka-cocktail-recipe (votka, taze nar suyu, taze limon suyu; buzlu uzun bardağa süzülür),
justapinch.com/recipes/drink/cocktail/pomegranate-lemon-vodka-spritzers.html (nar suyu, limon, votka, buzlu bardak). Nar: Türkiye'de yılbaşı
sofrasında. Ölçü YOK, marka YOK. Ses r80 (tek parça)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass
from reel_party import squeeze_scene, LEMON, half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel80.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (48, 14, 26); DISC = (86, 22, 40); ACC = (255, 196, 80)
NAR = (176, 20, 48); NAR_L = (214, 50, 74); VOD = (226, 236, 240)
VB = down(art_bottle(VOD, glass=(210, 228, 236), label="VOTKA", cap=(170, 30, 40), h=450))
NB = down(art_bottle(NAR, glass=(200, 120, 130), label="NAR SUYU", cap=(120, 20, 30), h=430))
LW = down(art_wheel(*LEMON, r=80, seg=10, seed=4)); LEM = whole(LEMON, 70)


def nar(s=1.0):
    """bütün nar: taçlı, parlak"""
    L = Image.new("RGBA", (300, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((20, 50, 280, 310), fill=(168, 24, 40)); d.ellipse((40, 66, 250, 270), fill=(192, 34, 52))
    d.polygon([(120, 62), (110, 14), (134, 36), (150, 4), (166, 36), (190, 14), (180, 62)], fill=(140, 20, 34))
    d.arc((70, 100, 200, 230), 200, 260, fill=(255, 255, 255, 170), width=12)
    return L.resize((int(300 * s), int(320 * s)), Image.LANCZOS)


def nar_half(s=1.0, seed=3):
    """yarım nar: kesit, taneler"""
    L = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 10, 290, 290), fill=(160, 22, 38)); d.ellipse((26, 26, 274, 274), fill=(246, 222, 190))
    rr = random.Random(seed)
    for _ in range(70):
        a = rr.uniform(0, 6.28); r = rr.uniform(0, 105); x = 150 + r * math.cos(a); y = 150 + r * math.sin(a)
        d.ellipse((x - 13, y - 15, x + 13, y + 15), fill=(200, 20, 50)); d.ellipse((x - 5, y - 8, x + 1, y - 2), fill=(255, 150, 160))
    return L.resize((int(300 * s), int(300 * s)), Image.LANCZOS)


def tall(level, col, n, t, scale=1.5, wedge=False):
    return glass(level, col, n, t, wedge=LW if wedge else None, scale=scale, tall=True)


def mixc(u): return tuple(int(VOD[i] + (NAR[i] - VOD[i]) * u) for i in range(3))


NH = nar_half(.45); NW = nar(.4); FL = floaters(80, 24, .55, .95)
SC = load_sc([(0, 2.98), (2.98, 5.69), (5.69, 7.39), (7.39, 9.53), (9.53, 24.09), (24.09, 33.04)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [NH, NW, LW]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, NAR, 4, t, 1.45, True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(nar(1.0), -8 - 4 * math.sin(t * 3)), PX + 370, 1320 + bob)
        title(img, "VOTKAYA", size=200); hook_box(img, 340, "NAR SUYU KAT!", t, size=200)
        if t > 1.5: pop(img, 1790, "BİRAZ DA LİMON SIK", B(110), INK, t, 1.5, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "VOTKAYI DÖK.", ACC, -1, 190)
        n = min(5, int(lt / .16)); lv = .3 * ease((lt - 1.0) / 1.0)
        paste_c(img, tall(lv, VOD, n, t, 1.6), PX, 1330 + bob * .3)
        if lt > .9: bottle_pour(img, VB, (PX + 20, 860), lt - .9, t_in=0, t_tilt=.12, t_back=1.2, t_out=1.5, stream=((PX, 1060), VOD))
        if lt > 1.0: label(img, PX, 1780, "VOTKA", 80)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "NAR SUYU.", ACC, 1, 210); u = ease((lt - .2) / 1.2)
        paste_c(img, tall(.3 + .48 * u, mixc(u), 5, t, 1.6), PX, 1330 + bob * .3)
        bottle_pour(img, NB, (PX + 20, 860), lt, t_in=0, t_tilt=.1, t_back=1.2, t_out=1.5, stream=((PX, 1060), NAR))
        if lt > .4: label(img, PX, 1780, "NAR SUYU", 80)
    elif sc == 3:
        steps(img, lt, "3. BİRAZ LİMON SIK,", "KARIŞTIR.", ACC, -1, 200)
        paste_c(img, tall(.8, NAR, 5, t, 1.6, lt > 1.7), PX, 1330 + bob * .3)
        if lt < 1.7: squeeze_scene(img, lt, PX, 680, LEMON, paste_c, target_y=1060)
        else:
            d = ImageDraw.Draw(img); x = PX + 60 * math.cos(t * 9); d.line((x, 1500, x + 70, 820), fill=(210, 214, 220), width=14)
        if lt > .3: label(img, PX, 1780, "LİMON", 80)
    elif sc == 4:
        if lt < 4.12:
            slide(img, 170, "NAR SUYU HEM TATLI", B(140), CREAM, lt, 0, -1); pop(img, 425, "HEM EKŞİ, BİRAZ BURUK", B(130), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(nar_half(1.5), 4 * math.sin(t * 2)), PX - 170, 1250 + bob); paste_c(img, rot(nar(1.1), -6 * math.sin(t * 2)), PX + 260, 1350 - bob)
            return punch(img, lt)
        if lt < 6.84:
            slide(img, 170, "LİMON TATLILIĞI", B(160), CREAM, lt, 4.12, -1); pop(img, 425, "DENGELER", B(190), ACC, lt, 4.4, rot=-2, pulse=.02)
            paste_c(img, rot(half(LEMON, 130), t * 30), PX - 260, 1250 + bob); paste_c(img, rot(tall(.8, NAR, 4, t, 1.2, True), 3 * math.sin(t * 3)), PX + 180, 1250 - bob)
            if lt > 5.6: label(img, PX, 1720, "TADI CANLANIR", 80)
            if lt > 5.9: check(ImageDraw.Draw(img), PX, 1860, 50)
            return punch(img, lt - 4.12)
        if lt < 10.2:
            slide(img, 170, "HAZIR NAR SUYU ÇOK TATLIYSA", B(110), CREAM, lt, 6.84, -1); pop(img, 425, "LİMONU BİRAZ ARTIR", B(150), ACC, lt, 7.1, rot=-2, pulse=.02)
            paste_c(img, rot(NB, 8 * math.sin(t * 2)), PX - 230, 1250 + bob)
            for k in range(2): paste_c(img, rot(half(LEMON, 100), t * 40 + k * 90), PX + 200 + k * 60, 1150 + k * 260 - bob)
            return punch(img, lt - 6.84)
        slide(img, 170, "YILBAŞI SOFRASINDA", B(150), CREAM, lt, 10.2, -1); pop(img, 425, "NAR ZATEN VAR", B(180), ACC, lt, 10.5, rot=-2, pulse=.02)
        paste_c(img, rot(tall(.8, NAR, 4, t, 1.2, True), 3 * math.sin(t * 3)), PX + 200, 1250 - bob)
        if lt < 12.7: paste_c(img, rot(nar(1.1), 4 * math.sin(t * 3)), PX - 220, 1250 + bob)
        else:
            paste_c(img, rot(nar_half(1.0), 10 * math.sin(t * 3)), PX - 220, 1200 + bob)
            d = ImageDraw.Draw(img); rr = random.Random(int(t * 10))
            for _ in range(8):
                x = rr.uniform(PX - 120, PX + 120); y = rr.uniform(1100, 1400); d.ellipse((x - 10, y - 12, x + 10, y + 12), fill=(210, 20, 50))
            label(img, PX, 1720, "BİR TANESİNİ BARDAĞINA SIK", 70)
        return punch(img, lt - 10.2)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.8, NAR, 3, t, .4, True))
    return punch(img, lt)


go(frame, SC, "reel80_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.5, .3, .5)] + [("buz", 1, k * .16, .22, .5) for k in range(5)] +
   [("dokme", 1, 1.0, 1.0, .6), ("dokme", 2, .1, 1.2, .6), ("plop", 3, .5, .4, .4), ("buz", 3, 1.9, .3, .35),
    ("plop", 4, 12.8, .5, .4), ("kadeh", 4, 13.5, .3, .4)])
