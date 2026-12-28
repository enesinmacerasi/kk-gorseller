"""Reels 79 (28 Aralık 21:00, Kalabalığa Kokteyl): 'JAPONLAR VİSKİYE SICAK SU KATAR!'
Kaynak: nonjatta.blogspot.com/2007/12/how-to-make-oyuwari.html ('oyuwari' means 'mixed with hot water'; önce taze kaynamış su soğuk bardağa, sonra
viski; ideal sıcaklık 80-85; tadı toddy'den daha çok korur; kış ayları), nomunication.jp/2018/09/10/10-ways-to-drink-japanese-whisky-6-hot-whisky
('heat up your water first, then add it to your whisky'; 'ordinarily considered a winter drink'; 'soothing and relaxing aromas').
Ölçü YOK, marka YOK. Ses r79 (tek parça)."""
from reel_base import *
from bold import art_bottle
from reel_pot import hotglass
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel79.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (40, 22, 26); DISC = (74, 34, 38); ACC = (255, 186, 80)
WH = (206, 128, 44); WATER = (196, 214, 222); MIXC = (222, 170, 100)
VB = down(art_bottle(WH, glass=(214, 170, 110), label="VİSKİ", cap=(40, 30, 26), h=450))


def termos(scale=1.0, t=0.0, steam=False):
    L = Image.new("RGBA", (260, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 110, 220, 540), 40, fill=(196, 44, 50)); d.rounded_rectangle((60, 40, 200, 120), 20, fill=(60, 56, 60))
    d.rounded_rectangle((40, 240, 220, 300), 10, fill=(230, 220, 200)); d.line((64, 150, 70, 500), fill=(255, 255, 255, 120), width=12)
    d.polygon([(200, 60), (250, 40), (250, 70), (200, 90)], fill=(60, 56, 60))
    if steam:
        for k in range(2):
            ph = (t * .8 + k * .5) % 1; sx = 236 + k * 10
            d.line([(sx + 10 * math.sin(ph * 8 + j * .7), 36 - ph * 30 - j * 5) for j in range(5)], fill=(255, 245, 240, int(200 * (1 - ph))), width=6)
    return L.resize((int(260 * scale), int(560 * scale)), Image.LANCZOS)


def flake(s=1.0):
    L = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(3):
        a = k * math.pi / 3; d.line((60 - 50 * math.cos(a), 60 - 50 * math.sin(a), 60 + 50 * math.cos(a), 60 + 50 * math.sin(a)), fill=(230, 240, 250), width=8)
    return L.resize((int(120 * s), int(120 * s)), Image.LANCZOS)


def aroma(img, cx, cy, t, n=3, col=(255, 200, 110, 190)):
    d = ImageDraw.Draw(img)
    for k in range(n):
        x = cx - 90 + k * 90; ph = t * 3 + k
        d.line([(x + 22 * math.sin(ph + j * .7), cy - j * 26) for j in range(9)], fill=col, width=10, joint="curve")


def mixc(u): return tuple(int(WATER[i] + (MIXC[i] - WATER[i]) * u) for i in range(3))


HG = lambda lv, col, t, s=1.2, st=True: hotglass(lv, 0, t, s, st, col)
TM = termos(1.0); FLs = flake(.6); FL = floaters(79, 24, .5, .9)
SC = load_sc([(0, 2.45), (2.45, 7.07), (7.07, 8.89), (8.89, 11.33), (11.33, 25.75), (25.75, 34.71)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [FLs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(HG(.75, MIXC, t, 1.4), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 390, 1150 - bob); paste_c(img, rot(termos(.9, t, True), -10 - 4 * math.sin(t * 3)), PX + 380, 1300 + bob)
        title(img, "JAPONLAR VİSKİYE", size=170); hook_box(img, 340, "SICAK SU KATAR!", t, size=180)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞA ÖNCE", "SICAK SUYU KOY.", ACC, -1, 190)
        u = ease((lt - .3) / 1.8); paste_c(img, HG(.05 + .5 * u, WATER, t, 1.4, u > .3), PX, 1350 + bob * .3)
        bottle_pour(img, termos(.8), (PX + 30, 880), lt, t_in=0, t_tilt=.15, t_back=2.0, t_out=2.4, ang_max=110, stream=((PX - 20, 1120), WATER))
        if lt > 2.4: pop(img, 1790, "KAYNAR DEĞİL, BİRAZ BEKLEMİŞ", B(90), INK, lt, 2.4, box=ACC)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE VİSKİYİ", "YAVAŞÇA DÖK.", ACC, 1, 190); u = ease((lt - .2) / 1.4)
        paste_c(img, HG(.55 + .2 * u, mixc(u), t, 1.4), PX, 1350 + bob * .3)
        bottle_pour(img, VB, (PX + 20, 880), lt, t_in=0, t_tilt=.12, t_back=1.3, t_out=1.6, stream=((PX - 20, 1120), WH))
    elif sc == 3:
        steps(img, lt, "3. KOKUSUNU ÇEKEREK", "YUDUM YUDUM İÇ.", ACC, -1, 170)
        paste_c(img, rot(HG(.75, MIXC, t, 1.5, False), 3 * math.sin(t * 2)), PX, 1350 + bob); aroma(img, PX - 20, 1060, t)
    elif sc == 4:
        if lt < 4.74:
            slide(img, 170, "JAPONYA'DA ADI:", B(160), CREAM, lt, 0, -1); pop(img, 425, "OYUWARI", B(220), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(HG(.75, MIXC, t, 1.3), 2 * math.sin(t * 2)), PX, 1220 + bob)
            if lt > 2.0: label(img, PX, 1700, "SICAK SUYLA KARIŞTIRILMIŞ", 72)
            return punch(img, lt)
        if lt < 5.74:
            slide(img, 170, "KIŞIN", B(170), CREAM, lt, 4.74, -1); pop(img, 425, "İÇİLİR", B(170), ACC, lt, 4.9, rot=-2, pulse=.02)
            paste_c(img, rot(HG(.75, MIXC, t, 1.3), 2 * math.sin(t * 2)), PX, 1220 + bob)
            for k in range(6): paste_c(img, rot(flake(.8), t * 60 + k * 30), PX - 400 + k * 160, 800 + ((t * 220 + k * 170) % 1100), shadow=False)
            return punch(img, lt - 4.74)
        if lt < 9.4:
            slide(img, 170, "SICAK SU KOKUYU AÇAR,", B(130), CREAM, lt, 5.74, -1); pop(img, 425, "TADINI KAPATMAZ", B(160), ACC, lt, 6.0, rot=-2, pulse=.02)
            paste_c(img, rot(HG(.75, MIXC, t, 1.3, False), 2 * math.sin(t * 2)), PX, 1250 + bob); aroma(img, PX - 20, 990, t)
            if lt > 7.2: check(ImageDraw.Draw(img), PX, 1760, 60)
            return punch(img, lt - 5.74)
        slide(img, 170, "KALABALIKTA:", B(170), CREAM, lt, 9.4, -1); pop(img, 425, "MASAYA BİR TERMOS", B(150), ACC, lt, 9.6, rot=-2, pulse=.02)
        paste_c(img, rot(termos(1.0, t, True), 3 * math.sin(t * 2)), PX, 1100 + bob)
        for k, x in enumerate((PX - 330, PX - 110, PX + 110, PX + 330)):
            if lt > 10.0 + k * .3: paste_c(img, rot(HG(.7, MIXC, t + k, .55), 4 * math.sin(t * 3 + k)), x, 1560 + 10 * math.sin(t * 3 + k))
        if lt > 11.6: label(img, PX, 1800, "HERKES KENDİ VİSKİSİNİ EKLESİN", 64)
        return punch(img, lt - 9.4)
    else:
        cta_yilbasi(img, lt); parade(img, lt, t, HG(.75, MIXC, t, .45))
    return punch(img, lt)


go(frame, SC, "reel79_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("dokme", 1, .3, 1.8, .5), ("dokme", 2, .3, 1.2, .55),
   ("pop", 3, .4, .3, .4), ("pop", 4, .5, .3, .5), ("kadeh", 4, 10.0, .3, .4), ("kadeh", 4, 10.6, .3, .4), ("serefe", 4, 11.6, .8, .45)])
