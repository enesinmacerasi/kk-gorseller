"""Reels 83 (30 Aralık 15:30, e-kitaplar %20): 'VOTKAYA PORTAKAL YERİNE MANDALİNA SIK!'
Kaynak: uk.inshaker.com/cocktails/280-vodka-with-tangerine-juice (buzla dolu highball, votka, üstüne mandalina suyu, hafifçe karıştır),
today.com/recipes/tdrp52851 (votka + taze sıkılmış mandalina/klementin suyu). Neden: healthline.com/nutrition/tangerine-vs-orange ('less tart
and sweeter', 'stronger flavor', mevsim ekim sonu-ocak), gardeningchannel.com/tangerines-vs-oranges (biraz daha tatlı, portakal daha asitli,
daha güçlü narenciye tadı). Ölçü YOK, marka YOK. Ses r83 (tek parça)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass
from reel_party import squeeze_scene, half, whole, cut_scene
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel83.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (52, 26, 10); DISC = (96, 50, 18); ACC = (255, 200, 70)
MAND = ((240, 120, 10), (255, 160, 40), (255, 204, 110)); MJ = (250, 150, 30)
ORANGE = ((240, 140, 30), (252, 176, 70), (255, 210, 130)); VOD = (226, 236, 240)
VB = down(art_bottle(VOD, glass=(210, 228, 236), label="VOTKA", cap=(170, 30, 40), h=450))
MW = down(art_wheel(*MAND, r=80, seg=10, seed=5))


def mandalina(s=1.0, leaf=True):
    """bütün mandalina: basık, gözenekli, yapraklı"""
    L = Image.new("RGBA", (300, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((14, 60, 286, 270), fill=MAND[0]); d.ellipse((36, 74, 240, 220), fill=(250, 140, 24))
    rr = random.Random(7)
    for _ in range(40):
        x = rr.uniform(50, 250); y = rr.uniform(90, 250); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(222, 104, 8))
    d.arc((70, 100, 170, 190), 200, 260, fill=(255, 255, 255, 170), width=10)
    d.line((150, 66, 150, 40), fill=(90, 60, 20), width=10)
    if leaf: d.polygon([(150, 44), (210, 6), (250, 20), (200, 50)], fill=(70, 140, 50)); d.line((152, 44, 236, 18), fill=(50, 110, 40), width=4)
    return L.resize((int(300 * s), int(280 * s)), Image.LANCZOS)


def tall(level, col, n, t, scale=1.5, wedge=False, spoon=None):
    G = glass(level, col, n, t, wedge=MW if wedge else None, scale=1.0, tall=True)
    if spoon is not None:
        d = ImageDraw.Draw(G); x = 230 + 90 * math.cos(spoon); d.line((x, 620, x + 60, 30), fill=(210, 214, 220), width=12)
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def mixc(u): return tuple(int(VOD[i] + (MJ[i] - VOD[i]) * u) for i in range(3))


MH = half(MAND, 60); MO = mandalina(.4); FL = floaters(83, 24, .55, .95)
SC = load_sc([(0, 2.77), (2.77, 5.58), (5.58, 8.17), (8.17, 10.77), (10.77, 21.11), (21.11, 29.59)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [MH, MO, MW]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, MJ, 4, t, 1.45, True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(mandalina(1.0), -8 - 4 * math.sin(t * 3)), PX + 370, 1320 + bob)
        title(img, "VOTKAYA PORTAKAL YERİNE", size=130); hook_box(img, 330, "MANDALİNA SIK!", t, size=190)
        if lt > 1.2:
            paste_c(img, whole(ORANGE, 95), PX - 300, 1790 + 6 * math.sin(t * 5)); xmark(ImageDraw.Draw(img), PX - 300, 1790, 95 * ease((lt - 1.2) / .25))
            paste_c(img, mandalina(.7), PX + 300, 1770 + 6 * math.sin(t * 5 + 1)); check(ImageDraw.Draw(img), PX + 300, 1790, 80 * ease((lt - 1.4) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "VOTKAYI DÖK.", ACC, -1, 190)
        n = min(5, int(lt / .16)); lv = .3 * ease((lt - 1.0) / 1.0)
        paste_c(img, tall(lv, VOD, n, t, 1.6), PX, 1330 + bob * .3)
        if lt > .9: bottle_pour(img, VB, (PX + 20, 860), lt - .9, t_in=0, t_tilt=.12, t_back=1.2, t_out=1.5, stream=((PX, 1060), VOD))
        if lt > 1.0: label(img, PX, 1780, "VOTKA", 80)
    elif sc == 2:
        steps(img, lt, "2. MANDALİNALARI", "İKİYE KES, SIK.", ACC, 1, 190)
        paste_c(img, tall(.3, VOD, 5, t, 1.2), PX + 280, 1420 + bob * .3)
        if lt < 1.0: cut_scene(img, lt, PX - 120, 1100, MAND, paste_c)
        else: squeeze_scene(img, (lt - 1.0) * 1.2, PX - 60, 760, MAND, paste_c, target_y=1150)
        if lt > .3: label(img, PX, 1800, "TAZE MANDALİNA", 80)
    elif sc == 3:
        steps(img, lt, "3. SUYUNU EKLE,", "KARIŞTIR.", ACC, -1, 210); u = ease((lt - .1) / 1.2)
        paste_c(img, tall(.3 + .5 * u, mixc(u), 5, t, 1.6, False, t * 9 if lt > 1.3 else None), PX, 1330 + bob * .3)
        if lt < 1.3:
            d = ImageDraw.Draw(img); w = 18 * (1 - u)
            d.line((PX + 10, 760, PX, 1150), fill=MJ, width=max(2, int(w)))
            paste_c(img, rot(half(MAND, 110), 140 + 10 * math.sin(t * 6)), PX + 30, 700)
        if lt > .3: label(img, PX, 1780, "MANDALİNA SUYU", 80)
    elif sc == 4:
        if lt < 4.2:
            slide(img, 170, "MANDALİNA PORTAKALDAN", B(110), CREAM, lt, 0, -1); pop(img, 425, "DAHA TATLI, DAHA AZ EKŞİ", B(120), ACC, lt, .9, rot=-2, pulse=.02)
            paste_c(img, rot(mandalina(1.1), 4 * math.sin(t * 2)), PX + 220, 1250 + bob); paste_c(img, rot(whole(ORANGE, 150), -6 * math.sin(t * 2)), PX - 240, 1300 - bob)
            if lt > 1.6: label(img, PX + 220, 1560, "TATLI", 70)
            if lt > 2.4: label(img, PX - 240, 1560, "EKŞİ", 70)
            return punch(img, lt)
        if lt < 5.66:
            slide(img, 170, "KOKUSU DA", B(160), CREAM, lt, 4.2, -1); pop(img, 425, "DAHA YOĞUN", B(190), ACC, lt, 4.4, rot=-2, pulse=.02)
            paste_c(img, rot(half(MAND, 190), t * 25), PX, 1250 + bob)
            d = ImageDraw.Draw(img)
            for k in range(6):
                ph = (t * .8 + k / 6) % 1; x = PX - 250 + k * 100 + 30 * math.sin(t * 3 + k); y = 1050 - ph * 400
                d.arc((x - 40, y - 20, x + 40, y + 20), 180, 360, fill=(255, 210, 120, int(255 * (1 - ph))), width=8)
            return punch(img, lt - 4.2)
        if lt < 8.08:
            slide(img, 170, "HAZIR MEYVE SUYU DEĞİL", B(116), CREAM, lt, 5.66, -1); pop(img, 425, "TAZE SIK", B(200), ACC, lt, 7.1, rot=-2, pulse=.02)
            paste_c(img, rot(down(art_bottle(MJ, glass=(230, 170, 100), label="HAZIR", cap=(120, 60, 20), h=560)), 8 * math.sin(t * 2)), PX - 240, 1250 + bob)
            if lt > 6.3: xmark(ImageDraw.Draw(img), PX - 240, 1250, 120 * ease((lt - 6.3) / .25))
            if lt > 7.1:
                squeeze_scene(img, (lt - 7.1) * 1.4, PX + 230, 900, MAND, paste_c, target_y=1300)
            return punch(img, lt - 5.66)
        slide(img, 170, "TAM MEVSİMİ:", B(170), CREAM, lt, 8.08, -1); pop(img, 425, "ŞU SIRALAR HER EVDE", B(130), ACC, lt, 9.0, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.ellipse((PX - 330, 1450, PX + 330, 1610), fill=(150, 96, 50)); d.ellipse((PX - 300, 1440, PX + 300, 1570), fill=(190, 130, 70))
        for k, (x, y) in enumerate([(-170, 1380), (0, 1350), (170, 1380), (-90, 1260), (90, 1260)]):
            if lt > 8.3 + k * .25: paste_c(img, rot(mandalina(.6, k % 2 == 0), 8 * math.sin(t * 3 + k)), PX + x, y + 6 * math.sin(t * 4 + k))
        paste_c(img, rot(tall(.8, MJ, 4, t, .9, True), 3 * math.sin(t * 3)), PX + 380, 1150 - bob)
        return punch(img, lt - 8.08)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.8, MJ, 3, t, .4, True))
    return punch(img, lt)


go(frame, SC, "reel83_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.3, .3, .5)] + [("buz", 1, k * .16, .22, .5) for k in range(5)] +
   [("dokme", 1, 1.0, 1.0, .6), ("plop", 2, .5, .4, .45), ("dokme", 2, 1.3, .8, .4), ("dokme", 3, .1, 1.1, .6), ("buz", 3, 1.5, .3, .35),
    ("plop", 4, 7.2, .4, .4), ("plop", 4, 8.4, .3, .35), ("plop", 4, 8.9, .3, .35)])
