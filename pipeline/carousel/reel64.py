"""Reels 64 (24 Aralık 18:30, e-kitaplar %20, barmen notu): 'KOKTEYLİ ILIK KADEHE DÖKME! KADEHİ ÖNCEDEN SOĞUT.'
Kaynak: fashioned.deathandcompany.com/pages/glassware-temperature-the-overlooked-upgrade (ılık kadeh içkiyi ısıtır; en çok 'up' içkilerde:
Martini, Daiquiri; buzlu su doldur, içki hazırlanırken beklesin, dök; dondurucuda ~30 dk; ıslak peçete ~5 dk), tastingtable.com/917408
('chilled glasses replace ice in up drinks', buzla doldur, hazırlarken beklet, dök; dondurucu 30 dk; ıslak peçete), mentalfloss.com
how-should-i-chill-my-glassware (soğuk kadeh içkiyi daha uzun soğuk tutar). Ölçü YOK, marka YOK. Ses r64 (atempo 1.055)."""
from reel_base import *
from kk5 import art_shaker
from reel_bar import coupe
from reel_glass import ice
from reel_party import freezer
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel64.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (18, 50, 78); DISC = (32, 76, 110); ACC = (120, 220, 250); GOLD = (255, 214, 100)
WATER = (190, 226, 246); DAI = (236, 232, 180); MART = (226, 236, 230)
SH = down(art_shaker(.5)); SHs = SH.resize((int(SH.width * .45), int(SH.height * .45)))


def flake(s=60):
    L = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for a in range(3):
        an = a * math.pi / 3; d.line((s - s * .9 * math.cos(an), s - s * .9 * math.sin(an), s + s * .9 * math.cos(an), s + s * .9 * math.sin(an)), fill=(236, 248, 255), width=7)
    return L


FLK = flake(); FL = floaters(64, 18, .45, .8)
SC = load_sc([(0, 3.39), (3.39, 5.39), (5.39, 7.52), (7.52, 10.41), (10.41, 26.38), (26.38, 34.76)])


def iced(level, t, s=1.5, n=5, frost=False, col=WATER, lime=False):
    """kadeh + üstünde yüzen buzlar"""
    C = coupe(level, col, t, 1.0, frost=frost, lime=lime)
    if n:
        d = ImageDraw.Draw(C); rr = random.Random(3)
        y = 250 - 140 * level
        for i in range(n): ice(d, 110 + i * 50, y + 8 * math.sin(t * 5 + i) - 10, 34, rr.uniform(-.5, .5), 220)
    return C.resize((int(C.width * s), int(C.height * s)), Image.LANCZOS)


def heat(d, cx, cy, t):
    for k in range(3):
        x = cx - 60 + k * 60; pts = [(x + 14 * math.sin(j / 3 + t * 6 + k), cy - j * 10) for j in range(14)]
        d.line(pts, fill=(255, 130, 80), width=8)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [FLK]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(iced(0, t, 1.0, 0), -6), PX - 250, 1180 + bob); heat(ImageDraw.Draw(img), PX - 250, 1020, t)
        paste_c(img, rot(iced(.75, t, 1.0, 0, True, DAI), 6), PX + 250, 1180 - bob)
        d = ImageDraw.Draw(img); xmark(d, PX - 250, 1450, 70); check(d, PX + 250, 1450, 70)
        label(img, PX - 250, 1560, "ILIK", 70); label(img, PX + 250, 1560, "SOĞUK", 70)
        title(img, "KOKTEYLİ ILIK KADEHE", size=150); hook_box(img, 340, "DÖKME!", t, size=210)
        if t > 1.8: pop(img, 1790, "KADEHİ ÖNCEDEN SOĞUT", B(100), INK, t, 1.8, box=GOLD)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KADEHİ BUZ", "VE SUYLA DOLDUR.", GOLD, -1, 190); u = ease((lt - .2) / 1.4)
        n = min(5, int(lt / .25)); paste_c(img, iced(.85 * u, t, 1.6, n), PX, 1260 + bob * .3)
        if n < 5: u2 = (lt % .25) / .25; ice(ImageDraw.Draw(img), PX - 80 + 40 * n, 640 + 480 * u2 * u2, 50, lt * 7)
    elif sc == 2:
        steps(img, lt, "2. KOKTEYLİ HAZIRLARKEN", "ÖYLE BEKLESİN.", GOLD, 1, 190)
        paste_c(img, iced(.85, t, 1.25, 5, frost=lt > .8), PX - 230, 1300 + bob * .3)
        paste_c(img, rot(SH, 18 * math.sin(t * 22)), PX + 260, 1150 + 40 * math.sin(t * 22))
        if lt > .8: pop(img, 1790, "KADEH BUZ GİBİ OLUR", B(90), INK, lt, .8, box=CREAM)
    elif sc == 3:
        if lt < 1.4:
            steps(img, lt, "3. BUZLU SUYU", "DÖK.", GOLD, -1, 230); a = 110 * ease(lt / .6)
            paste_c(img, rot(iced(.85 * (1 - ease((lt - .3) / .8)), t, 1.4, 5, True), -a), PX + 60, 1200)
            if .3 < lt < 1.2:
                d = ImageDraw.Draw(img)
                for k in range(14): y = 1220 + k * 40 + (lt * 600) % 40; d.ellipse((PX - 200 - 6, y - 10, PX - 200 + 16, y + 10), fill=WATER)
        else:
            steps(img, lt - 1.4, "KOKTEYLİ SOĞUK", "KADEHE SÜZ.", GOLD, 1, 220); u = ease((lt - 1.7) / 1.0)
            paste_c(img, iced(.78 * u, t, 1.5, 0, True, DAI, lime=lt > 2.6), PX - 40, 1300 + bob * .3)
            bottle_pour(img, SH, (PX + 130, 800), lt - 1.4, t_in=0, t_tilt=.2, t_back=1.3, t_out=1.5, stream=((PX - 40, 1120), DAI))
    elif sc == 4:
        if lt < 5.6:
            slide(img, 170, "MARTİNİ, DAIQUIRI GİBİ", B(130), CREAM, lt, 0, -1); pop(img, 425, "BUZSUZ KOKTEYLLERDE", B(130), GOLD, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(iced(.78, t, 1.1, 0, True, MART), 4 * math.sin(t * 2)), PX - 230, 1150 + bob)
            paste_c(img, rot(iced(.78, t, 1.1, 0, True, DAI, lime=True), -4 * math.sin(t * 2)), PX + 230, 1150 - bob)
            if lt > 2.2: pop(img, 1700, "BUZUN İŞİNİ KADEH GÖRÜR", B(90), INK, lt, 2.2, box=GOLD)
            return punch(img, lt)
        if lt < 9.2:
            slide(img, 170, "ILIK KADEH", B(170), CREAM, lt, 5.6, -1); pop(img, 425, "KOKTEYLİ ISITIR", B(150), (255, 140, 90), lt, 5.9, rot=-2, pulse=.02)
            paste_c(img, iced(.78, t, 1.4, 0, False, DAI), PX, 1180 + bob); heat(ImageDraw.Draw(img), PX, 1000, t)
            d = ImageDraw.Draw(img); x0 = PX + 330; d.rounded_rectangle((x0 - 26, 820, x0 + 26, 1300), 26, fill=CREAM)
            k = ease((lt - 6.2) / 2.5); d.rounded_rectangle((x0 - 12, 1240 - 380 * k, x0 + 12, 1290), 12, fill=(230, 60, 50)); d.ellipse((x0 - 46, 1260, x0 + 46, 1352), fill=(230, 60, 50))
            fade_lines(img, 1700, ["İlk yudumdan önce."], lt, 6.6, size=62)
            return punch(img, lt)
        if lt < 12.5:
            slide(img, 170, "VAKTİN VARSA", B(170), CREAM, lt, 9.2, -1); pop(img, 425, "YARIM SAAT DONDURUCUDA", B(110), GOLD, lt, 9.5, rot=-2, pulse=.02)
            paste_c(img, freezer(t, 1.45), PX, 1180); k = ease((lt - 9.6) / .7)
            paste_c(img, iced(0, t, 1.0, 0, frost=lt > 10.8), PX, 640 + 560 * k)
            return punch(img, lt)
        slide(img, 170, "ACELEN VARSA", B(170), CREAM, lt, 12.5, -1); pop(img, 425, "ISLAK PEÇETEYE SAR", B(130), GOLD, lt, 12.8, rot=-2, pulse=.02)
        C = iced(0, t, 1.4, 0, frost=lt > 14.2); paste_c(img, C, PX, 1150 + bob); d = ImageDraw.Draw(img); u = ease((lt - 13.0) / .8)
        if u > 0:
            w = int(470 * u); d.rounded_rectangle((PX - w // 2, 930, PX + w // 2, 1080), 30, fill=(236, 244, 250, 235))
            for k in range(4): d.line((PX - w // 2 + 20, 960 + k * 30, PX + w // 2 - 20, 960 + k * 30), fill=(190, 214, 230), width=4)
        for k in range(6):  # damlalar
            y = 1090 + ((lt * 260 + k * 70) % 260); d.ellipse((PX - 160 + k * 64 - 7, y - 9, PX - 160 + k * 64 + 7, y + 9), fill=WATER)
        if lt > 14.0: pop(img, 1700, "BİRKAÇ DAKİKA YETER", B(100), INK, lt, 14.0, box=CREAM)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, iced(.78, t, .5, 0, True, DAI, lime=True))
    return punch(img, lt)


go(frame, SC, "reel64_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.8, .3, .5)] + [("buz", 1, .05 + k * .25, .22, .5) for k in range(5)] +
   [("dokme", 1, .3, 1.2, .4), ("calkalama", 2, .1, 1.9, .6), ("dokme", 3, .3, .8, .5), ("dokme_kavanoz", 3, 1.6, 1.1, .5), ("kadeh", 4, .5, .3, .4),
    ("kapak", 4, 9.6, .3, .5), ("kadeh", 4, 12.8, .3, .4)], "muzik_kis")
