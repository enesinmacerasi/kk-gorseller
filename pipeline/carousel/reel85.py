"""Reels 85 (30 Aralık 21:00, Kalabalığa Kokteyl): 'AMERİKALILAR BİRAYA DOMATES SUYU KATAR!' (Red Eye / red beer)
Kaynak: en.wikipedia.org/wiki/Tomato_beer ('Red Eye' / 'Red Beer' ABD ve Kanada'da bira + domates suyu; Midwest'te popüler; bir tutam tuz,
bazen biraz lime), mashed.com/2283806/why-tomato-juice-belongs-in-beer (Midwest; önce domates suyu bardağa, sonra bira; asitliği biranın tadını
dengeler), gurunavi.com/en/japanfoodie/2017/05/9-japanese-cocktails.html (Japonya'da Red Eye: hafif lager + domates suyu + limon; bar/izakaya).
Ölçü YOK, marka YOK. Ses r85 (atempo 1.03)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass, jug
from reel_party import squeeze_scene, LEMON, half
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel85.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (46, 16, 14); DISC = (86, 28, 22); ACC = (255, 200, 70)
TOM = (196, 40, 30); BEERC = (232, 160, 40); RED = (214, 84, 40)
TB = down(art_bottle(TOM, glass=(220, 130, 120), label="DOMATES SUYU", cap=(60, 120, 50), h=440))
BB = down(art_bottle(BEERC, glass=(120, 80, 30), label="BİRA", cap=(200, 170, 60), h=450))
LW = down(art_wheel(*LEMON, r=80, seg=10, seed=4))


def tomato(s=1.0):
    L = Image.new("RGBA", (300, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 40, 290, 270), fill=(206, 40, 30)); d.ellipse((40, 56, 200, 200), fill=(226, 70, 52))
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5; d.polygon([(150, 52), (150 + 70 * math.cos(a), 52 + 34 * math.sin(a) + 10), (150 + 20 * math.cos(a + .6), 52 + 10 * math.sin(a + .6))], fill=(70, 140, 50))
    d.line((150, 50, 154, 14), fill=(70, 120, 40), width=12); d.arc((70, 90, 160, 180), 200, 260, fill=(255, 255, 255, 170), width=10)
    return L.resize((int(300 * s), int(280 * s)), Image.LANCZOS)


def salt_shaker(s=1.0):
    L = Image.new("RGBA", (200, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30, 90, 170, 310), 30, fill=(236, 236, 240)); d.rounded_rectangle((40, 30, 160, 100), 24, fill=(170, 174, 184))
    for k in range(5): d.ellipse((60 + k * 18, 48, 68 + k * 18, 56), fill=(60, 60, 66))
    f = B(46); w = d.textlength("TUZ", font=f); d.text((100 - w / 2, 180), "TUZ", font=f, fill=(40, 34, 30))
    return L.resize((int(200 * s), int(320 * s)), Image.LANCZOS)


def sprinkle(img, cx, cy, lt, col=(250, 250, 250), n=14, seed=1):
    d = ImageDraw.Draw(img); rr = random.Random(seed)
    for k in range(n):
        ph = (lt * 1.6 + rr.random()) % 1; x = cx + rr.uniform(-40, 40); y = cy + ph * 380
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col)


def mixc(u): return tuple(int(TOM[i] + (RED[i] - TOM[i]) * u) for i in range(3))


def tall(level, col, t, scale=1.5, wedge=False, bub=True, foam=0.0):
    G = glass(level, col, 0, t, wedge=LW if wedge else None, scale=1.0, bubbles=bub, tall=True)
    if foam > 0 and level > .1:
        d = ImageDraw.Draw(G); y = 670 - 30 - 540 * level
        for k in range(6): d.ellipse((96 + k * 46, y - 24 - 6 * math.sin(t * 5 + k), 150 + k * 46, y + 18), fill=(255, 238, 220, int(250 * foam)))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


TO = tomato(.4); FL = floaters(85, 24, .55, .95)
SC = load_sc([(0, 2.43), (2.43, 4.81), (4.81, 7.16), (7.16, 9.65), (9.65, 25.88), (25.88, 34.66)])


def flag(img, cx, cy, t, kind):
    d = ImageDraw.Draw(img); w, h = 380, 240; x0, y0 = cx - w / 2, cy - h / 2 + 6 * math.sin(t * 4)
    d.rectangle((x0 - 14, y0 - 10, x0 - 4, y0 + h + 160), fill=(200, 190, 170))
    if kind == "jp":
        d.rectangle((x0, y0, x0 + w, y0 + h), fill=(248, 248, 244)); d.ellipse((cx - 55, y0 + h / 2 - 55, cx + 55, y0 + h / 2 + 55), fill=(200, 20, 40))
    elif kind == "ca":
        d.rectangle((x0, y0, x0 + w, y0 + h), fill=(248, 248, 244)); d.rectangle((x0, y0, x0 + 75, y0 + h), fill=(210, 30, 40)); d.rectangle((x0 + w - 75, y0, x0 + w, y0 + h), fill=(210, 30, 40))
        pts = [(cx + (60 if k % 2 == 0 else 26) * math.sin(k * math.pi / 5), y0 + h / 2 - 8 - (60 if k % 2 == 0 else 26) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill=(210, 30, 40)); d.rectangle((cx - 5, y0 + h / 2 + 20, cx + 5, y0 + h / 2 + 70), fill=(210, 30, 40))
    else:
        for k in range(7): d.rectangle((x0, y0 + k * h / 7, x0 + w, y0 + (k + .5) * h / 7), fill=(200, 30, 46))
        d.rectangle((x0, y0, x0 + w * .42, y0 + h * .54), fill=(40, 60, 130))


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [TO, LW]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.78, RED, t, 1.45, True, foam=1), 2 * math.sin(t * 2.5)), PX, 1260 + bob)
        paste_c(img, rot(BB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(tomato(1.0), -8 - 4 * math.sin(t * 3)), PX + 370, 1320 + bob)
        title(img, "AMERİKALILAR BİRAYA", size=140); hook_box(img, 330, "DOMATES SUYU KATAR!", t, size=128)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞA ÖNCE", "SOĞUK DOMATES SUYU.", ACC, -1, 150)
        lv = .3 * ease((lt - .3) / 1.2); paste_c(img, tall(lv, TOM, t, 1.6, bub=False), PX, 1330 + bob * .3)
        bottle_pour(img, TB, (PX + 20, 860), lt, t_in=0, t_tilt=.12, t_back=1.6, t_out=1.9, stream=((PX, 1060), TOM))
        if lt > .4: label(img, PX, 1790, "DOMATES SUYU", 80)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE SOĞUK BİRA,", "YAVAŞÇA.", ACC, 1, 200); u = ease((lt - .2) / 1.6)
        paste_c(img, tall(.3 + .48 * u, mixc(u), t, 1.6, foam=u), PX, 1330 + bob * .3)
        bottle_pour(img, BB, (PX + 20, 860), lt, t_in=0, t_tilt=.12, t_back=1.7, t_out=2.0, stream=((PX, 1060), BEERC))
        if lt > .4: label(img, PX, 1790, "BİRA", 80)
    elif sc == 3:
        steps(img, lt, "3. BİR TUTAM TUZ,", "BİRAZ LİMON SIK.", ACC, -1, 180)
        paste_c(img, tall(.78, RED, t, 1.6, lt > 2.2, foam=1), PX, 1330 + bob * .3)
        if lt < 1.0:
            paste_c(img, rot(salt_shaker(1.0), 160 + 10 * math.sin(t * 12)), PX + 30, 680); sprinkle(img, PX, 760, lt)
            label(img, PX, 1790, "TUZ", 80)
        else:
            squeeze_scene(img, (lt - 1.0) * 1.3, PX, 680, LEMON, paste_c, target_y=1060); label(img, PX, 1790, "LİMON", 80)
    elif sc == 4:
        if lt < 2.31:
            slide(img, 170, "ADI: RED EYE", B(170), CREAM, lt, 0, -1); pop(img, 425, "YANİ KIRMIZI GÖZ", B(160), ACC, lt, 1.08, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.78, RED, t, 1.4, True, foam=1), 3 * math.sin(t * 3)), PX, 1280 + bob)
            return punch(img, lt)
        if lt < 5.49:
            slide(img, 170, "AMERİKA'NIN ORTABATISI", B(120), CREAM, lt, 2.31, -1); pop(img, 425, "VE KANADA'DA SEVİLİR", B(130), ACC, lt, 3.4, rot=-2, pulse=.02)
            flag(img, PX - 230, 1080, t, "us")
            if lt > 3.4: flag(img, PX + 240, 1150, t + 1, "ca")
            paste_c(img, rot(tall(.78, RED, t, .8, True, foam=1), 3 * math.sin(t * 3)), PX, 1600 + bob)
            return punch(img, lt - 2.31)
        if lt < 7.14:
            slide(img, 170, "JAPONYA'DA DA", B(170), CREAM, lt, 5.49, -1); pop(img, 425, "BARLARDA İÇİLİR", B(170), ACC, lt, 5.8, rot=-2, pulse=.02)
            flag(img, PX - 150, 1120, t, "jp"); paste_c(img, rot(tall(.78, RED, t, .9, True, foam=1), 3 * math.sin(t * 3)), PX + 250, 1400 + bob)
            return punch(img, lt - 5.49)
        if lt < 9.77:
            slide(img, 170, "DOMATESİN EKŞİLİĞİ", B(140), CREAM, lt, 7.14, -1); pop(img, 425, "BİRANIN TADINI DENGELER", B(110), ACC, lt, 7.9, rot=-2, pulse=.02)
            a = 8 * math.sin(t * 2.5); d = ImageDraw.Draw(img); cx, cy = PX, 1450
            d.polygon([(cx - 40, cy + 220), (cx + 40, cy + 220), (cx, cy + 20)], fill=CREAM)
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            d.line((cx - 380 * ca, cy - 380 * sa + 20, cx + 380 * ca, cy + 380 * sa + 20), fill=CREAM, width=18)
            paste_c(img, tomato(.8), cx - 330 * ca, cy - 330 * sa - 90); paste_c(img, rot(BB, 0), cx + 330 * ca, cy + 330 * sa - 200)
            return punch(img, lt - 7.14)
        if lt < 11.43:
            slide(img, 170, "HAFİF,", B(180), CREAM, lt, 9.77, -1); pop(img, 425, "FERAH BİR İÇKİ", B(180), ACC, lt, 10.2, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.78, RED, t, 1.4, True, foam=1), 4 * math.sin(t * 3)), PX, 1280 + bob)
            if lt > 10.4: check(ImageDraw.Draw(img), PX + 330, 1000, 70)
            return punch(img, lt - 9.77)
        slide(img, 170, "KALABALIKTA:", B(180), CREAM, lt, 11.43, -1); pop(img, 425, "SÜRAHİ MASADA DURSUN", B(130), ACC, lt, 11.8, rot=-2, pulse=.02)
        paste_c(img, rot(jug(.8, TOM, 0, t, .9, 1.0), 2 * math.sin(t * 2)), PX, 1150 + bob * .5)
        for k, x in enumerate((PX - 330, PX - 110, PX + 110, PX + 330)):
            if lt > 12.2 + k * .3: paste_c(img, rot(tall(.78, RED if lt > 14.3 + k * .3 else BEERC, t + k, .5, foam=1), 4 * math.sin(t * 3 + k)), x, 1620 + 10 * math.sin(t * 3 + k))
        if lt > 14.28: label(img, PX, 1830, "HERKES BİRASINA KENDİ KATSIN", 64)
        return punch(img, lt - 11.43)
    else:
        cta_yilbasi(img, lt); parade(img, lt, t, tall(.78, RED, t, .4, True, foam=1))
    return punch(img, lt)


go(frame, SC, "reel85_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("dokme", 1, .2, 1.4, .6), ("kopuk_dokme", 2, .2, 1.6, .55),
   ("plop", 3, .3, .3, .35), ("plop", 3, 1.3, .4, .4), ("pop", 4, .3, .3, .5), ("kadeh", 4, 12.3, .3, .4), ("kadeh", 4, 12.9, .3, .4), ("serefe", 4, 14.4, .8, .45)])
