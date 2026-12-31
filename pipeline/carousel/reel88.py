"""Reels 88 (31 Aralık 21:00, Kalabalığa Kokteyl): 'HIRVATLAR ŞARABA SU KATAR!' (bevanda, Dalmaçya; kalabalık hâli)
Kaynak: tomicwinehvar.blogspot.com/2014/05/bevanda-as-cultural-heritage.html (Dalmaçya'da 'since time immemorial' bevanda = su + şarap;
çiftçiler yazın ağır işte, gün boyu içilebilecek kadar hafif; bugün kültürel miras), zaton.hr/en/blog/dalmatia-s-favourite-traditional-drinks
(Dalmaçyalılar şaraba su katar, adı bevanda, kırmızı şaraplarla), total-croatia-news.com/wine/ultimate-guide-to-croatian-summer-drinks
('Croatians blend wine (in this case red wine) with still water'). Ölçü YOK, marka YOK. Ses r88."""
from reel_base import *
from bold import art_bottle
from reel_glass import jug
from reel_party import wglass
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel88.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (50, 12, 24); DISC = (86, 22, 40); ACC = (255, 190, 90)
WINE = (128, 20, 40); MIXC = (176, 52, 70); WATER = (150, 200, 230)
WB = down(art_bottle(WINE, glass=(60, 30, 36), label="ŞARAP", cap=(150, 30, 50), h=460))
FL = floaters(88, 20, .5, .9)
SC = load_sc([(0, 2.13), (2.13, 4.19), (4.19, 5.7), (5.7, 24.01), (24.01, 33.35)])


def grape(s=1.0):
    L = Image.new("RGBA", (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for r_, row in enumerate([3, 4, 3, 2, 1]):
        for k in range(row): x = 100 + (k - (row - 1) / 2) * 44; y = 60 + r_ * 40; d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=(110, 40, 90))
    d.line((100, 40, 106, 6), fill=(90, 120, 40), width=8); d.polygon([(106, 20), (170, 0), (150, 40)], fill=(90, 150, 60))
    return L.resize((int(200 * s), int(260 * s)), Image.LANCZOS)


def mixc(u): return tuple(int(WINE[i] + (MIXC[i] - WINE[i]) * u) for i in range(3))


def drop(s=1.0):
    L = Image.new("RGBA", (120, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 50, 110, 150), fill=WATER); d.polygon([(60, 0), (16, 90), (104, 90)], fill=WATER); d.ellipse((34, 80, 54, 110), fill=(230, 244, 252))
    return L.resize((int(120 * s), int(160 * s)), Image.LANCZOS)


def flag_hr(img, cx, cy, t):
    d = ImageDraw.Draw(img); w, h = 420, 270; x0, y0 = cx - w / 2, cy - h / 2 + 6 * math.sin(t * 4)
    d.rectangle((x0 - 14, y0 - 10, x0 - 4, y0 + h + 160), fill=(200, 190, 170))
    for k, c in enumerate(((214, 30, 44), (248, 248, 244), (24, 50, 140))): d.rectangle((x0, y0 + k * h / 3, x0 + w, y0 + (k + 1) * h / 3), fill=c)
    sx, sy, q = cx - 45, y0 + 70, 18
    for i in range(5):
        for j in range(5): d.rectangle((sx + i * q, sy + j * q, sx + (i + 1) * q, sy + (j + 1) * q), fill=(214, 30, 44) if (i + j) % 2 == 0 else (248, 248, 244))
    d.rectangle((sx, sy, sx + 5 * q, sy + 5 * q), outline=(214, 30, 44), width=3)


def sun(img, cx, cy, t):
    d = ImageDraw.Draw(img)
    for k in range(12):
        a = k * math.pi / 6 + t * .6; d.line((cx + 120 * math.cos(a), cy + 120 * math.sin(a), cx + 175 * math.cos(a), cy + 175 * math.sin(a)), fill=(255, 210, 80), width=16)
    d.ellipse((cx - 100, cy - 100, cx + 100, cy + 100), fill=(255, 200, 60))


def field(img, t):
    d = ImageDraw.Draw(img)
    for r_ in range(4):
        y = 1500 + r_ * 90
        for k in range(9): x = (k * 140 + r_ * 70 + t * 30) % (RW + 140) - 70; d.ellipse((x - 46, y - 30, x + 46, y + 30), fill=(70 + r_ * 10, 120, 50))


GR = grape(.45); DR = drop(.5)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GR, DR]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(wglass(.6, t, 1.6, col=MIXC), 2 * math.sin(t * 2.5)), PX, 1280 + bob)
        paste_c(img, rot(WB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(jug(.7, WATER, 0, t, .9), -8 - 4 * math.sin(t * 3)), PX + 360, 1250 + bob)
        title(img, "HIRVATLAR", size=190); hook_box(img, 340, "ŞARABA SU KATAR!", t, size=170)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KADEHE", "KIRMIZI ŞARABI DÖK.", ACC, -1, 170)
        lv = .35 * ease((lt - .3) / 1.2); paste_c(img, wglass(lv, t, 1.7, col=WINE), PX, 1350 + bob * .3)
        bottle_pour(img, WB, (PX + 20, 860), lt, t_in=0, t_tilt=.12, t_back=1.6, t_out=1.9, stream=((PX, 1080), WINE))
        if lt > .4: label(img, PX, 1800, "KIRMIZI ŞARAP", 80)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "SOĞUK SU EKLE.", ACC, 1, 200); u = ease((lt - .15) / 1.2)
        paste_c(img, wglass(.35 + .3 * u, t, 1.7, col=mixc(u)), PX, 1350 + bob * .3)
        bottle_pour(img, jug(.7, WATER, 0, t, .8), (PX + 40, 840), lt, t_in=0, t_tilt=.1, t_back=1.3, t_out=1.5, ang_max=80, stream=((PX, 1080), WATER))
        if lt > .4: label(img, PX, 1800, "SOĞUK SU", 80)
    elif sc == 3:
        if lt < 3.89:
            slide(img, 170, "ADI: BEVANDA", B(180), CREAM, lt, 0, -1); pop(img, 425, "DALMAÇYA'DA YÜZYILLARDIR", B(120), ACC, lt, 1.3, rot=-2, pulse=.02)
            flag_hr(img, PX - 160, 1080, t); paste_c(img, rot(wglass(.65, t, 1.0, col=MIXC), 3 * math.sin(t * 3)), PX + 260, 1450 + bob)
            return punch(img, lt)
        if lt < 9.53:
            slide(img, 170, "ESKİDEN SICAKTA, TARLADA", B(118), CREAM, lt, 3.89, -1); pop(img, 425, "GÜN BOYU İÇİLSİN DİYE", B(130), ACC, lt, 5.3, rot=-2, pulse=.02)
            sun(img, PX + 280, 860, t); field(img, t)
            paste_c(img, rot(jug(.7, MIXC, 0, t, 1.0), 4 * math.sin(t * 2)), PX - 150, 1200 + bob)
            if lt > 7.4: label(img, PX, 1830, "ŞARABI SUYLA AÇARLARMIŞ", 70)
            return punch(img, lt - 3.89)
        if lt < 12.73:
            slide(img, 170, "ŞARAP HAFİFLER,", B(170), CREAM, lt, 9.53, -1); pop(img, 425, "UZUN SOFRADA AĞIR GELMEZ", B(116), ACC, lt, 10.5, rot=-2, pulse=.02)
            paste_c(img, rot(wglass(.65, t, 1.5, col=MIXC), 3 * math.sin(t * 3)), PX, 1280 + bob)
            if lt > 10.9: check(ImageDraw.Draw(img), PX + 300, 950, 80)
            return punch(img, lt - 9.53)
        slide(img, 170, "KALABALIKTA:", B(180), CREAM, lt, 12.73, -1); pop(img, 425, "ŞARAP VE SU YAN YANA", B(130), ACC, lt, 13.4, rot=-2, pulse=.02)
        paste_c(img, rot(WB, 2 * math.sin(t * 2)), PX - 170, 1050 + bob * .5); paste_c(img, rot(jug(.75, WATER, 0, t, .75, .6), -2 * math.sin(t * 2)), PX + 180, 1080 - bob * .5)
        for k, x in enumerate((PX - 330, PX - 110, PX + 110, PX + 330)):
            if lt > 13.8 + k * .3:
                u = ease((lt - 16.2 - k * .3) / .6); paste_c(img, rot(wglass(.35 + .25 * u, t + k, .55, col=mixc(u)), 4 * math.sin(t * 3 + k)), x, 1600 + 10 * math.sin(t * 3 + k))
        if lt > 16.19: label(img, PX, 1840, "HERKES SUYU KENDİ KATSIN", 66)
        return punch(img, lt - 12.73)
    else:
        cta_yilbasi(img, lt); parade(img, lt, t, wglass(.6, t, .45, col=MIXC))
    return punch(img, lt)


go(frame, SC, "reel88_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("dokme", 1, .2, 1.4, .6), ("dokme", 2, .15, 1.2, .5),
   ("pop", 3, 1.3, .3, .5), ("pop", 3, 9.6, .3, .5), ("kadeh", 3, 13.9, .3, .4), ("kadeh", 3, 14.5, .3, .4), ("serefe", 3, 16.3, .8, .45)])
