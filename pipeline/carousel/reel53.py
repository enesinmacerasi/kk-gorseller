"""Reels 53 (21 Aralık 18:30, e-kitaplar %20, barmen notu): 'VİSKİYE KÜÇÜK BUZ ATMA! ÇABUK ERİR, VİSKİN SULANIR.'
Kaynak: gardenandgun.com/is-bourbon-really-better-over-one-large-ice-cube (büyük küpün yüzey/hacim oranı düşük, yavaş erir; viskiyi hızla
sulandırmaz; fazla soğukta aroma kapanır; kalıp almak en kolayı), foodrepublic.com/1371459/why-shape-ice-affects-cocktail-taste (yüzey/kütle
oranı büyüdükçe hızlı erir; 2x2 inç tek küp viskili içkilere), americastestkitchen.com/articles/2422 (büyük küp daha az soğutur, daha az
sulandırır: Old Fashioned gibi içkiler için). Ölçü YOK. Ses r53 (atempo 1.06)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import freezer
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel53.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (40, 30, 26); DISC = (66, 48, 36); ACC = (246, 176, 70)
WH = (206, 128, 44); WATER = (150, 200, 230)
VISKI = down(art_bottle(WH, glass=(214, 170, 110), label="VİSKİ", cap=(40, 30, 26), h=460))
FL = floaters(53, 12, .4, .7)
SC = load_sc([(0, 3.33), (3.33, 8.86), (8.86, 10.99), (10.99, 12.73), (12.73, 26.3), (26.3, 34.37)])


def cube(s=150, a=0.0, alpha=235):
    """iri buz küpü: ön yüz, açık üst yüz, sağ yan; parlak kenarlar"""
    L = Image.new("RGBA", (int(s * 1.6), int(s * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = s * .3; x, y = s * .15, s * .45
    d.polygon([(x, y), (x + o, y - o), (x + s + o, y - o), (x + s, y)], fill=(250, 253, 255, alpha))
    d.polygon([(x + s, y), (x + s + o, y - o), (x + s + o, y + s - o), (x + s, y + s)], fill=(200, 222, 236, alpha))
    d.rectangle((x, y, x + s, y + s), fill=(226, 240, 248, alpha)); d.line([(x, y), (x + s, y), (x + s, y + s), (x, y + s), (x, y)], fill=(255, 255, 255, 255), width=max(3, int(s / 30)))
    d.line((x + s * .18, y + s * .2, x + s * .18, y + s * .75), fill=(255, 255, 255, 200), width=max(3, int(s / 22)))
    return L.rotate(a, expand=True, resample=Image.BICUBIC)


ICON = cube(110)


def rocks(level=0.0, t=0.0, scale=1.3, big=1.0, small=0, melt=0.0, col=WH):
    """kısa bardak; big: iri küp boyu (0 yok), small: küçük küp sayısı, melt 0..1 küçüklerin erimesi"""
    G = glass(level, col, 0, t, scale=1.0); L = Image.new("RGBA", (460, 600), (0, 0, 0, 0)); L.alpha_composite(G, (0, 40))
    if big > 0:
        C = cube(int(190 * big), 4 * math.sin(t * 2)); L.alpha_composite(C, (int(230 - C.width / 2 + 20), int(430 - C.height / 2 + 3 * math.sin(t * 3))))
    d = ImageDraw.Draw(L); rr = random.Random(5)
    for i, (cx, cy) in enumerate([(150, 480), (300, 470), (225, 400), (140, 320), (310, 310), (225, 250), (170, 470), (270, 360)][:small]):
        r = 50 * (1 - melt * (.7 + .25 * rr.random())); ice(d, cx, cy + 4 * math.sin(t * 6 + i) + 60 * melt, max(6, r), rr.uniform(-.5, .5), 215)
    return L.resize((int(460 * scale), int(600 * scale)), Image.LANCZOS)


def mold(fill=0.0, t=0.0, frozen=False, s=1.0):
    """silikon buz kalıbı: 4 büyük göz"""
    L = Image.new("RGBA", (560, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 40, 550, 230), 34, fill=(40, 44, 52)); d.rounded_rectangle((10, 30, 550, 200), 34, fill=(70, 76, 88))
    for k in range(4):
        x0 = 36 + k * 128; d.rounded_rectangle((x0, 54, x0 + 108, 180), 18, fill=(30, 32, 40))
        if fill > 0:
            yy = 176 - 116 * min(1, max(0, fill * 4 - k)); d.rounded_rectangle((x0 + 6, yy, x0 + 102, 176), 14, fill=(236, 244, 250) if frozen else WATER + (230,))
            if frozen: d.line((x0 + 22, yy + 14, x0 + 22, 160), fill=(255, 255, 255), width=8)
    return L.resize((int(560 * s), int(240 * s)), Image.LANCZOS)


def tap(img, x, y, t):
    """musluk + akan su"""
    d = ImageDraw.Draw(img); d.rounded_rectangle((x - 160, y - 40, x + 40, y + 10), 20, fill=(190, 198, 210)); d.rounded_rectangle((x - 10, y - 10, x + 40, y + 60), 14, fill=(190, 198, 210))
    for k in range(6): yy = y + 70 + ((t * 600 + k * 60) % 360); d.ellipse((x + 4, yy, x + 26, yy + 40), fill=WATER)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [ICON]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        m = (t * .35) % 1
        paste_c(img, rot(rocks(.62 + .2 * m, t, 1.6, 0, 6, m, tuple(int(a + (b - a) * m * .6) for a, b in zip(WH, (226, 190, 140)))), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(VISKI, 14 + 6 * math.sin(t * 3)), PX - 390, 1110 - bob)
        title(img, "VİSKİYE KÜÇÜK BUZ"); hook_box(img, 350, "ATMA!", t, size=260)
        slide(img, 1730, "ÇABUK ERİR, VİSKİN SULANIR.", B(130), INK, t, .7, 1, box=ACC); d = ImageDraw.Draw(img)
        for i in range(4):  # erime damlaları
            p = (t * 1.3 + i / 4) % 1; x = PX - 120 + i * 80; yy = 1050 + 260 * p; d.ellipse((x - 10, yy - 14, x + 10, yy + 14), fill=WATER + (int(255 * (1 - p)),))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "BARMEN NOTU:", "BUZU BÜYÜK YAP.", ACC, -1, 230)
        if lt < 2.6:
            paste_c(img, mold(ease(lt / 2.3), t, s=1.5), PX, 1300); tap(img, PX - 140 + 400 * min(1, lt / 2.3) * 0, 820, t)
            pop(img, 1650, "BÜYÜK BUZ KALIBI + SU", B(96), INK, lt, .4, box=CREAM)
        else:
            k = ease((lt - 2.6) / .8); paste_c(img, freezer(t, 1.45), PX, 1250)
            paste_c(img, mold(1, t, frozen=lt > 4.4, s=1.1), PX, 1250 + 700 * (1 - k))
            pop(img, 1730, "DONDURUCUYA", B(110), INK, lt, 2.8, box=CREAM)
    elif sc == 2:
        steps(img, lt, "1. TEK İRİ BUZU", "KISA BARDAĞA KOY.", ACC, 1, 210)
        u = ease(lt / .7); y0 = 620 + 640 * u * u
        if lt < .7: paste_c(img, rocks(0, t, 1.6, 0), PX, 1280); paste_c(img, cube(260, lt * 200), PX + 20, y0)
        else: paste_c(img, rocks(0, t, 1.6, 1.0), PX, 1280 + 10 * math.sin((lt - .7) * 20) * max(0, 1 - (lt - .7) * 3))
    elif sc == 3:
        steps(img, lt, "2. VİSKİYİ BUZUN", "ÜSTÜNE DÖK.", ACC, -1, 230)
        paste_c(img, rocks(.62 * ease((lt - .2) / 1.2), t, 1.6, 1.0), PX, 1280 + bob * .3)
        bottle_pour(img, VISKI, (PX + 10, 860), lt, t_in=0, t_tilt=.15, t_back=1.3, t_out=1.55, stream=((PX - 10, 1120), WH))
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(170), CREAM, lt, 0, -1)
        pop(img, 425, "AROMA KAPANMAZ!" if lt > 8.8 else ("İRİ BUZ YAVAŞ ERİR!" if lt > 5.2 else "YÜZEY BÜYÜKSE HIZLI ERİR!"), B(120), ACC, lt, 8.8 if lt > 8.8 else (5.2 if lt > 5.2 else .4), rot=-2, pulse=.02)
        m = min(1, max(0, (lt - 1.5) / 6)); light = tuple(int(a + (b - a) * m * .55) for a, b in zip(WH, (226, 196, 150)))
        paste_c(img, rocks(.62 + .22 * m, t, .95, 0, 6, m * .9, light), PX - 250, 880 + bob)
        paste_c(img, rocks(.62 + .04 * m, t + 1, .95, 1.0 - .12 * m), PX + 250, 880 - bob); d = ImageDraw.Draw(img)
        label(img, PX - 250, 1180, "KÜÇÜK BUZ: SULANIR" if lt > 3 else "KÜÇÜK BUZ", 58); label(img, PX + 250, 1180, "İRİ BUZ: YAVAŞ" if lt > 5.2 else "İRİ BUZ", 58)
        if lt > 3.2: xmark(d, PX - 250, 640, 70 * ease((lt - 3.2) / .25))
        if lt > 5.6: check(d, PX + 250, 660, 66)
        panel(img, lt, 1290, 1720, BG, 1.6)
        fade_lines(img, 1335, ["Küçük buzların viskiye değen", "yüzeyi çok daha geniş: hızlı erir.", "İri buz yavaş erir, sulandırmadan", "serinletir. Aroma da kapanmaz."], lt, 1.8, step=2.2, size=58, gap=86)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, rocks(.62, t, .45, 1.0))
    return punch(img, lt)


go(frame, SC, "reel53_frames", OUT, ONLY, [("buz", 0, .2, .4, .6), ("kadeh", 0, 1.0, .3, .4), ("dokme_kavanoz", 1, .2, 2.0, .45), ("kapak", 1, 2.7, .3, .5), ("kapak", 1, 4.6, .3, .45),
   ("buz", 2, .65, .5, .75), ("dokme", 3, .2, 1.2, .65), ("buz", 4, .5, .3, .4), ("kadeh", 4, 5.6, .3, .45), ("serefe", 4, 9.0, .8, .5)])
