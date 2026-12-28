"""Reels 77 (28 Aralık 15:30, e-kitaplar %20): 'VOTKAYA DEMLİ ÇAY KAT! LİMONLA BUZLU ÇAY GİBİ OLUR.'
Kaynak: themixer.com/en-us/recipes/vodka-iced-tea (buzlu highball bardağa votka, şekersiz siyah buzlu çay, limon suyu, şurup; karıştır;
'brew your tea ahead of time and store it in a pitcher in the fridge to cool'), jocooks.com/recipes/boozy-arnold-palmer (siyah çay demlenir,
limon ve votka buzlu sürahide; 'neutrally flavored vodka'; 'black tea works best'). Ölçü YOK, marka YOK. Ses r77 (tek parça)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass, jug
from reel_party import squeeze_scene, LEMON, half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel77.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (52, 26, 18); DISC = (92, 42, 26); ACC = (255, 178, 70)
TEA = (176, 70, 26); TEA_L = (196, 100, 40); VOD = (226, 236, 240)
VB = down(art_bottle(VOD, glass=(210, 228, 236), label="VOTKA", cap=(170, 30, 40), h=450))
SY = down(art_bottle((246, 236, 200), glass=(220, 224, 214), label="ŞURUP", cap=(200, 150, 60), h=300))
LW = down(art_wheel(*LEMON, r=80, seg=10, seed=4)); LEM = whole(LEMON, 70)


def demlik(t=0.0, scale=1.0, steam=True):
    """çift katlı Türk çaydanlığı: altta büyük, üstte demlik"""
    L = Image.new("RGBA", (420, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L); M = (200, 206, 214); Md = (150, 156, 166)
    d.rounded_rectangle((60, 300, 340, 520), 60, fill=M); d.polygon([(330, 360), (410, 300), (400, 330), (336, 410)], fill=M)
    d.rounded_rectangle((110, 150, 290, 300), 44, fill=(230, 234, 240)); d.polygon([(280, 190), (360, 150), (352, 178), (286, 236)], fill=(230, 234, 240))
    d.ellipse((170, 118, 230, 160), fill=Md); d.arc((120, 60, 280, 250), 200, 340, fill=Md, width=12)
    d.line((88, 340, 96, 480), fill=(255, 255, 255, 170), width=12); d.line((130, 180, 134, 270), fill=(255, 255, 255, 170), width=9)
    if steam:
        for k in range(2):
            ph = (t * .8 + k * .5) % 1; sx = 362 + k * 20; sy = 140 - ph * 120
            d.line([(sx + 14 * math.sin(ph * 8 + j * .7), sy - j * 12) for j in range(7)], fill=(255, 245, 240, int(200 * (1 - ph))), width=9)
    return L.resize((int(420 * scale), int(560 * scale)), Image.LANCZOS)


def ince(level=.85, t=0.0, scale=1.0, steam=False):
    """ince belli çay bardağı"""
    L = Image.new("RGBA", (240, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    out = [(40, 30), (52, 120), (80, 165), (56, 230), (52, 290), (188, 290), (184, 230), (160, 165), (188, 120), (200, 30)]
    d.polygon(out, fill=(236, 244, 246, 60))
    y0 = 290 - 255 * level
    m = Image.new("L", L.size, 0); ImageDraw.Draw(m).polygon(out, fill=255); liq = Image.new("RGBA", L.size, (0, 0, 0, 0))
    ImageDraw.Draw(liq).rectangle((0, y0 + 3 * math.sin(t * 6), 240, 290), fill=TEA + (255,)); liq.putalpha(Image.composite(liq.split()[3], Image.new("L", L.size, 0), m)); L.alpha_composite(liq)
    d = ImageDraw.Draw(L); d.line(out + [out[0]], fill=CREAM, width=7); d.rectangle((50, 286, 190, 300), fill=CREAM)
    d.ellipse((12, 296, 228, 326), fill=(214, 60, 50)); d.line((64, 50, 72, 120), fill=(255, 255, 255, 160), width=7)
    if steam:
        for k in range(2):
            ph = (t * .8 + k * .5) % 1; sx = 100 + k * 40; sy = 20 - ph * 10
            d.line([(sx + 10 * math.sin(ph * 8 + j * .7), 28 - j * 4) for j in range(5)], fill=(255, 245, 240, int(180 * (1 - ph))), width=6)
    return L.resize((int(240 * scale), int(330 * scale)), Image.LANCZOS)


def tall(level, col, n, t, scale=1.5, wedge=False):
    return glass(level, col, n, t, wedge=LW if wedge else None, scale=scale, tall=True)


DM = demlik(0, 1.0); INs = ince(.85, 0, .5); FL = floaters(77, 24, .55, .95)
SC = load_sc([(0, 3.85), (3.85, 5.85), (5.85, 9.67), (9.67, 13.41), (13.41, 24.81), (24.81, 33.12)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [INs, LW]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, TEA, 4, t, 1.45, True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(demlik(t, .8), -8 - 4 * math.sin(t * 3)), PX + 370, 1300 + bob)
        title(img, "VOTKAYA", size=200); hook_box(img, 340, "DEMLİ ÇAY KAT!", t, size=190)
        if t > 1.6: pop(img, 1790, "LİMONLA BUZLU ÇAY GİBİ", B(100), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ÇAYI DEMLE,", "SOĞUMAYA BIRAK.", ACC, -1, 190)
        paste_c(img, rot(demlik(t, 1.15), 3 * math.sin(t * 3)), PX - 170, 1250 + bob)
        paste_c(img, jug(.75, TEA, 0, t, .9, frost=ease((lt - .6) / 1.0)), PX + 250, 1350 - bob)
        if lt > .8: label(img, PX + 250, 1680, "SOĞUK ÇAY", 76)
    elif sc == 2:
        steps(img, lt, "2. BUZLU BARDAĞA VOTKA,", "ÜSTÜNE SOĞUK ÇAY.", ACC, 1, 160)
        n = min(4, int(lt / .18)) if lt < .8 else 4
        lv = .22 * ease((lt - .8) / .8) + .5 * ease((lt - 2.0) / 1.2)
        col = VOD if lt < 2.0 else tuple(int(VOD[i] + (TEA[i] - VOD[i]) * ease((lt - 2.0) / .8)) for i in range(3))
        paste_c(img, tall(lv, col, n, t, 1.6), PX, 1330 + bob * .3)
        if lt < 2.0: bottle_pour(img, VB, (PX + 20, 860), lt - .7, t_in=0, t_tilt=.12, t_back=.9, t_out=1.15, stream=((PX, 1060), VOD))
        else: bottle_pour(img, jug(.7, TEA, 0, t, .7), (PX + 30, 860), lt - 2.0, t_in=0, t_tilt=.12, t_back=1.4, t_out=1.7, ang_max=110, stream=((PX, 1060), TEA))
        if lt > .9: label(img, PX, 1760, "VOTKA" if lt < 2.0 else "SOĞUK ÇAY", 80)
    elif sc == 3:
        steps(img, lt, "3. BİRAZ LİMON SIK,", "İSTERSEN ŞEKER ŞURUBU.", ACC, -1, 150)
        paste_c(img, tall(.78, TEA, 4, t, 1.6, lt > 3.0), PX, 1330 + bob * .3)
        if lt < 1.7: squeeze_scene(img, lt, PX, 680, LEMON, paste_c, target_y=1060)
        elif lt < 3.0: bottle_pour(img, SY, (PX + 20, 860), lt - 1.7, t_in=0, t_tilt=.1, t_back=.9, t_out=1.15, ang_max=110, stream=((PX, 1060), (246, 236, 200)))
        if lt > .3: label(img, PX, 1780, "LİMON" if lt < 1.7 else "ŞEKER ŞURUBU (İSTERSEN)", 72)
    elif sc == 4:
        if lt < 4.27:
            slide(img, 170, "VOTKANIN BELİRGİN", B(140), CREAM, lt, 0, -1); pop(img, 425, "BİR TADI YOK", B(160), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(VB, 6 * math.sin(t * 3)), PX - 240, 1200 + bob); paste_c(img, rot(tall(.8, TEA, 4, t, 1.2, True), -3 * math.sin(t * 3)), PX + 220, 1220 - bob)
            if lt > 2.0: label(img, PX, 1700, "ÇAYIN TADINI BASTIRMAZ", 76)
            if lt > 2.5: check(ImageDraw.Draw(img), PX, 1850, 55)
            return punch(img, lt)
        if lt < 6.31:
            slide(img, 170, "LİMON DA ÇAYLA", B(150), CREAM, lt, 4.27, -1); pop(img, 425, "ZATEN İYİ ANLAŞIR", B(150), ACC, lt, 4.5, rot=-2, pulse=.02)
            paste_c(img, rot(ince(.85, t, 1.5, True), 2 * math.sin(t * 2)), PX - 150, 1250 + bob); paste_c(img, rot(half(LEMON, 110), t * 30), PX + 230, 1300 - bob)
            return punch(img, lt - 4.27)
        if lt < 8.1:
            slide(img, 170, "EN İYİSİ:", B(170), CREAM, lt, 6.31, -1); pop(img, 425, "DEMLİ SİYAH ÇAY", B(160), ACC, lt, 6.5, rot=-2, pulse=.02)
            paste_c(img, rot(demlik(t, 1.3), 3 * math.sin(t * 3)), PX, 1250 + bob)
            return punch(img, lt - 6.31)
        slide(img, 170, "ÇAYI SICAK DÖKME!", B(150), CREAM, lt, 8.1, -1); pop(img, 425, "BUZU ERİTİR, SULANIR", B(140), ACC, lt, 8.4, rot=-2, pulse=.02)
        k = ease((lt - 8.4) / 2.0); n = max(0, 4 - int(k * 4.5))
        paste_c(img, rot(tall(.55 + .2 * k, TEA_L, n, t, 1.4), 2 * math.sin(t * 2)), PX, 1250 + bob)
        d = ImageDraw.Draw(img)
        for j in range(3):
            ph = (t * .8 + j * .33) % 1; sx = PX - 80 + j * 80; sy = 860 - ph * 160
            d.line([(sx + 16 * math.sin(ph * 8 + q * .6), sy - q * 14) for q in range(8)], fill=(255, 245, 240, int(200 * (1 - ph))), width=10)
        if lt > 9.2: xmark(ImageDraw.Draw(img), PX, 1250, 120 * ease((lt - 9.2) / .25))
        return punch(img, lt - 8.1)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.8, TEA, 3, t, .4, True))
    return punch(img, lt)


go(frame, SC, "reel77_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5), ("fokur", 1, .2, 1.2, .35),
   ] + [("buz", 2, k * .18, .22, .5) for k in range(4)] + [("dokme", 2, .9, .8, .6), ("dokme", 2, 2.1, 1.3, .6),
   ("plop", 3, .5, .4, .4), ("dokme", 3, 1.8, .7, .45), ("kadeh", 4, 4.4, .3, .4), ("plop", 4, 9.0, .5, .4)])
