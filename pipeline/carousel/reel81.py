"""Reels 81 (29 Aralık 18:30, e-kitaplar %20, barmen notu): 'VOTKAYA DOMATES SUYU KAT! ADI BLOODY MARY.'
Kaynak: en.wikipedia.org/wiki/Fernand_Petiot (bar geleneğine göre 1920'lerin başında Paris'te Harry's New York Bar'da; 'at first consisted
only of vodka and tomato juice'; ABD'de tuz, limon, acı sos eklendi), diffordsguide.com/encyclopedia/496/cocktails/the-history-of-the-bloody-mary
(köken tartışmalı; Petiot'nun 1964 tarifi: tuz, karabiber, kırmızı biber, limon, votka, domates suyu). 'En bilinen anlatıya göre' denir.
Barmen notu: tuz ve karabiber domatesin tadını açar. Ölçü YOK, marka YOK. Ses r81 (atempo 1.12)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass
from reel_party import squeeze_scene, LEMON, half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel81.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (44, 18, 16); DISC = (82, 30, 24); ACC = (255, 200, 80)
TOM = (196, 40, 30); TOM_L = (226, 80, 60); VOD = (226, 236, 240)
VB = down(art_bottle(VOD, glass=(210, 228, 236), label="VOTKA", cap=(170, 30, 40), h=450))
TB = down(art_bottle(TOM, glass=(220, 130, 120), label="DOMATES SUYU", cap=(60, 120, 50), h=440))
LW = down(art_wheel(*LEMON, r=80, seg=10, seed=4))


def tomato(s=1.0):
    L = Image.new("RGBA", (300, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 40, 290, 270), fill=(206, 40, 30)); d.ellipse((40, 56, 200, 200), fill=(226, 70, 52))
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5; d.polygon([(150, 52), (150 + 70 * math.cos(a), 52 + 34 * math.sin(a) + 10), (150 + 20 * math.cos(a + .6), 52 + 10 * math.sin(a + .6))], fill=(70, 140, 50))
    d.line((150, 50, 154, 14), fill=(70, 120, 40), width=12); d.arc((70, 90, 160, 180), 200, 260, fill=(255, 255, 255, 170), width=10)
    return L.resize((int(300 * s), int(280 * s)), Image.LANCZOS)


def shaker_(lbl, body=(236, 236, 240), cap=(170, 174, 184), s=1.0, tc=(40, 34, 30)):
    L = Image.new("RGBA", (200, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30, 90, 170, 310), 30, fill=body); d.rounded_rectangle((40, 30, 160, 100), 24, fill=cap)
    for k in range(5): d.ellipse((60 + k * 18, 48, 68 + k * 18, 56), fill=(60, 60, 66))
    f = B(46 if len(lbl) < 4 else 30); w = d.textlength(lbl, font=f); d.text((100 - w / 2, 180), lbl, font=f, fill=tc)
    return L.resize((int(200 * s), int(320 * s)), Image.LANCZOS)


SALT = shaker_("TUZ"); PEP = shaker_("KARABİBER", body=(60, 56, 60), cap=(150, 150, 160), tc=CREAM)
PEPw = ImageDraw.Draw(PEP)


def sprinkle(img, cx, cy, lt, col, n=14, seed=1):
    d = ImageDraw.Draw(img); rr = random.Random(seed)
    for k in range(n):
        ph = (lt * 1.6 + rr.random()) % 1; x = cx + rr.uniform(-40, 40); y = cy + ph * 380
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col)


def tall(level, col, n, t, scale=1.5, wedge=False, spoon=None):
    G = glass(level, col, n, t, wedge=LW if wedge else None, scale=1.0, tall=True)
    if spoon is not None:
        d = ImageDraw.Draw(G); x = 230 + 90 * math.cos(spoon); d.line((x, 620, x + 60, 30), fill=(210, 214, 220), width=12)
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def mixc(u): return tuple(int(VOD[i] + (TOM[i] - VOD[i]) * u) for i in range(3))


def eiffel(s=1.0):
    L = Image.new("RGBA", (400, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = (220, 200, 170)
    d.polygon([(50, 690), (150, 420), (178, 260), (192, 110), (196, 40), (204, 40), (208, 110), (222, 260), (250, 420), (350, 690),
               (290, 690), (200, 520), (110, 690)], fill=c)
    d.rectangle((120, 410, 280, 436), fill=c); d.rectangle((162, 250, 238, 268), fill=c); d.rectangle((184, 100, 216, 112), fill=c)
    d.line((200, 0, 200, 50), fill=c, width=8)
    return L.resize((int(400 * s), int(700 * s)), Image.LANCZOS)


TS = tomato(.4); FL = floaters(81, 24, .55, .95)
SC = load_sc([(0, 3.17), (3.17, 5.67), (5.67, 8.21), (8.21, 12.6), (12.6, 27.6), (27.6, 34.79)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [TS, LW]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, TOM, 4, t, 1.45, True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(tomato(1.0), -8 - 4 * math.sin(t * 3)), PX + 370, 1340 + bob)
        title(img, "VOTKAYA", size=200); hook_box(img, 340, "DOMATES SUYU KAT!", t, size=170)
        if t > 1.6: pop(img, 1790, "ADI: BLOODY MARY", B(110), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "VOTKAYI DÖK.", ACC, -1, 190)
        n = min(5, int(lt / .14)); lv = .28 * ease((lt - .8) / 1.0)
        paste_c(img, tall(lv, VOD, n, t, 1.6), PX, 1330 + bob * .3)
        if lt > .7: bottle_pour(img, VB, (PX + 20, 860), lt - .7, t_in=0, t_tilt=.12, t_back=1.1, t_out=1.4, stream=((PX, 1060), VOD))
        if lt > .8: label(img, PX, 1780, "VOTKA", 80)
    elif sc == 2:
        steps(img, lt, "2. DOMATES SUYU,", "BİRAZ LİMON.", ACC, 1, 200); u = ease((lt - .1) / 1.1)
        paste_c(img, tall(.28 + .5 * u, mixc(u), 5, t, 1.6, lt > 2.4), PX, 1330 + bob * .3)
        if lt < 1.4: bottle_pour(img, TB, (PX + 20, 860), lt, t_in=0, t_tilt=.1, t_back=1.0, t_out=1.3, stream=((PX, 1060), TOM))
        else: squeeze_scene(img, (lt - 1.4) * 1.4, PX, 680, LEMON, paste_c, target_y=1060)
        if lt > .3: label(img, PX, 1780, "DOMATES SUYU" if lt < 1.4 else "LİMON", 80)
    elif sc == 3:
        steps(img, lt, "3. TUZ VE KARABİBER,", "İSTERSEN ACI SOS.", ACC, -1, 160)
        paste_c(img, tall(.8, TOM, 5, t, 1.6, True, t * 9 if lt > 3.2 else None), PX, 1330 + bob * .3)
        if lt < 1.5:
            paste_c(img, rot(SALT, 160 + 10 * math.sin(t * 12)), PX - 40, 760); sprinkle(img, PX - 40, 880, lt, (250, 250, 250), seed=2)
        elif lt < 3.0:
            paste_c(img, rot(PEP, 160 + 10 * math.sin(t * 12)), PX + 40, 760); sprinkle(img, PX + 40, 880, lt, (30, 26, 24), seed=3)
        if lt > .2: label(img, PX, 1780, "TUZ" if lt < 1.5 else ("KARABİBER" if lt < 3.0 else "KARIŞTIR"), 80)
    elif sc == 4:
        if lt < 2.47:
            slide(img, 170, "BARMEN NOTU:", B(160), CREAM, lt, 0, -1); pop(img, 425, "TUZU VE KARABİBERİ UNUTMA!", B(112), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(SALT, -8 + 6 * math.sin(t * 3)), PX - 220, 1250 + bob); paste_c(img, rot(PEP, 8 - 6 * math.sin(t * 3)), PX + 220, 1250 - bob)
            return punch(img, lt)
        if lt < 3.9:
            slide(img, 170, "DOMATESİN TADINI", B(150), CREAM, lt, 2.47, -1); pop(img, 425, "ONLAR AÇAR", B(190), ACC, lt, 2.7, rot=-2, pulse=.02)
            paste_c(img, rot(tomato(1.3), 4 * math.sin(t * 3)), PX, 1250 + bob)
            if lt > 3.0: check(ImageDraw.Draw(img), PX + 280, 1050, 60)
            return punch(img, lt - 2.47)
        if lt < 5.33:
            slide(img, 170, "HİKÂYESİ DE", B(160), CREAM, lt, 3.9, -1); pop(img, 425, "İLGİNÇ", B(180), ACC, lt, 4.1, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.8, TOM, 4, t, 1.3, True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            return punch(img, lt - 3.9)
        if lt < 9.47:
            slide(img, 170, "EN BİLİNEN ANLATI:", B(140), CREAM, lt, 5.33, -1); pop(img, 425, "1920'LER, PARİS", B(180), ACC, lt, 5.6, rot=-2, pulse=.02)
            paste_c(img, eiffel(1.4), PX - 200, 1300 + bob * .5)
            paste_c(img, rot(tall(.8, TOM, 4, t, .9, True), 3 * math.sin(t * 3)), PX + 250, 1400 - bob)
            if lt > 6.6: label(img, PX, 1830, "PARİS'TE BİR BARDA DOĞDU", 70)
            return punch(img, lt - 5.33)
        if lt < 12.04:
            slide(img, 170, "İLK HÂLİ SADECE", B(160), CREAM, lt, 9.47, -1); pop(img, 425, "VOTKA + DOMATES SUYU", B(130), ACC, lt, 9.7, rot=-2, pulse=.02)
            paste_c(img, rot(VB, 6 * math.sin(t * 3)), PX - 250, 1250 + bob); paste_c(img, rot(TB, -6 * math.sin(t * 3)), PX + 250, 1250 - bob)
            d = ImageDraw.Draw(img); d.text((PX - 40, 1150), "+", font=B(200), fill=ACC)
            return punch(img, lt - 9.47)
        slide(img, 170, "TUZ, KARABİBER, LİMON", B(130), CREAM, lt, 12.04, -1); pop(img, 425, "SONRADAN EKLENDİ", B(150), ACC, lt, 12.3, rot=-2, pulse=.02)
        paste_c(img, rot(tall(.8, TOM, 4, t, 1.2, True), 3 * math.sin(t * 3)), PX, 1300 + bob)
        for k, (L_, x) in enumerate(((SALT, PX - 360), (PEP, PX + 360))):
            if lt > 12.6 + k * .4: paste_c(img, rot(L_.resize((140, 224)), 6 * math.sin(t * 3 + k)), x, 1300 - bob)
        if lt > 13.4: paste_c(img, rot(half(LEMON, 90), t * 40), PX, 820)
        return punch(img, lt - 12.04)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, tall(.8, TOM, 3, t, .4, True))
    return punch(img, lt)


go(frame, SC, "reel81_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5)] + [("buz", 1, k * .14, .22, .5) for k in range(5)] +
   [("dokme", 1, .8, .9, .6), ("dokme", 2, .1, 1.1, .6), ("plop", 2, 1.7, .4, .4), ("kapak", 3, .1, .5, .4), ("kapak", 3, 1.6, .5, .4),
    ("pop", 4, .5, .3, .5), ("pop", 4, 5.6, .3, .5), ("kadeh", 4, 12.4, .3, .4), ("serefe", 4, 13.4, .8, .45)])
