"""Reels 72 (26 Aralık 18:30, e-kitaplar %20, barmen notu): 'VİSKİYE ELMA SUYU KAT! İKİSİ ÇOK İYİ ANLAŞIR.'
Kaynak: malts.com/en/articles/the-a-z-of-whisky-mixers ('tart, crisp sweetness of apple ... balances oak, spice'; 'a dream flavour pairing';
'served hot or cold'), wineenthusiast.com/recipe/best-highball-recipe-variations (viski + elma suyu highball; 'a squeeze of lemon';
'top it up with club soda' daha hafif). Ölçü YOK, marka YOK. Ses r72."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import squeeze_scene, half, LEMON
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel72.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (84, 36, 20); DISC = (118, 56, 28); ACC = (255, 206, 96)
WHISKY = (214, 140, 50); JUICE = (236, 186, 80); MIX = (226, 160, 66); SODA = (226, 236, 240)
VB = down(art_bottle(WHISKY, glass=(200, 140, 70), label="VİSKİ", cap=(40, 30, 24), h=450))
EB = down(art_bottle(JUICE, glass=(240, 214, 150), label="ELMA SUYU", cap=(70, 140, 60), h=450))
SB = down(art_bottle(SODA, glass=(190, 220, 230), label="SODA", cap=(40, 110, 170), h=420))
APPLE = ((200, 40, 44), (250, 238, 200), (255, 248, 224))


def apple(s=1.0):
    L = Image.new("RGBA", (260, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((14, 60, 150, 250), fill=APPLE[0]); d.ellipse((110, 60, 246, 250), fill=APPLE[0]); d.ellipse((50, 90, 210, 268), fill=APPLE[0])
    d.line((130, 84, 144, 20), fill=(96, 58, 34), width=11); d.ellipse((146, 18, 220, 56), fill=(96, 160, 60)); d.arc((34, 84, 130, 220), 160, 240, fill=(255, 170, 160), width=12)
    return L.resize((int(260 * s), int(280 * s)), Image.LANCZOS)


def slice_(s=1.0):
    """ince elma dilimi: kırmızı kabuk, krem iç, çekirdek yuvası"""
    L = Image.new("RGBA", (240, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for o, c in ((0, APPLE[0]), (11, APPLE[1])):
        d.ellipse((10 + o, 14 + o, 134 - o * .2, 200 - o), fill=c); d.ellipse((106 + o * .2, 14 + o, 230 - o, 200 - o), fill=c); d.ellipse((40 + o, 50 + o, 200 - o, 236 - o), fill=c)
    for k in (-1, 1): d.ellipse((120 + k * 24 - 12, 92, 120 + k * 24 + 12, 138), fill=(228, 204, 140)); d.ellipse((120 + k * 24 - 6, 102, 120 + k * 24 + 6, 128), fill=(96, 54, 28))
    return L.resize((int(240 * s), int(250 * s)), Image.LANCZOS)


AP = apple(.8); APs = apple(.35); SLc = slice_(.5); FL = floaters(72, 16, .45, .8)
SC = load_sc([(0, 3.44), (3.44, 6.48), (6.48, 8.53), (8.53, 14.1), (14.1, 26.01), (26.01, 34.4)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, sl=False, bub=False):
    G = glass(level, col, n, t, scale=1.0, tall=True, bubbles=bub); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    if sl: L.alpha_composite(rot(SLc, 30 + 5 * math.sin(t * 2)), (300, 40))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def mug(t, scale=1.0):
    L = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((60, 120, 300, 380), 30, fill=(236, 226, 206)); d.arc((260, 170, 380, 310), 270, 90, fill=(236, 226, 206), width=26)
    d.ellipse((72, 108, 288, 150), fill=MIX)
    for k in range(3):
        x = 120 + k * 60; ph = t * 3 + k
        d.line([(x + 14 * math.sin(ph + j * .6), 90 - j * 14) for j in range(6)], fill=(255, 255, 255, 170), width=8)
    return L.resize((int(420 * scale), int(420 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [APs, SLc]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(tall(.82, 5, t, 1.35, sl=True), 2 * math.sin(t * 2.5)), PX, 1230 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(AP, -10 - 6 * math.sin(t * 3)), PX + 370, 1250 + bob)
        title(img, "VİSKİYE", size=200); hook_box(img, 340, "ELMA SUYU KAT!", t, size=190)
        if t > 1.6: pop(img, 1790, "İKİSİ ÇOK İYİ ANLAŞIR", B(100), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        if lt < 1.5:
            steps(img, lt, "1. UZUN BARDAĞI BUZLA", "DOLDUR, VİSKİYİ DÖK.", ACC, -1, 150)
            n = min(6, int(lt / .22)); paste_c(img, tall(0, n, t, 1.4), PX, 1300 + bob * .3)
            if n < 6: u = (lt % .22) / .22; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
        else:
            steps(img, lt, "1. UZUN BARDAĞI BUZLA", "DOLDUR, VİSKİYİ DÖK.", ACC, -1, 150); u = ease((lt - 1.5) / 1.2)
            paste_c(img, tall(.3 * u, 6, t, 1.4, WHISKY), PX, 1300 + bob * .3)
            bottle_pour(img, VB, (PX + 10, 800), lt - 1.5, t_in=0, t_tilt=.05, t_back=1.2, t_out=1.5, stream=((PX - 10, 1120), WHISKY))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE SOĞUK", "ELMA SUYU EKLE.", ACC, 1, 190); u = ease((lt - .2) / 1.5)
        c = tuple(int(a + (b - a) * u) for a, b in zip(WHISKY, MIX)); paste_c(img, tall(.3 + .5 * u, 6, t, 1.4, c), PX, 1300 + bob * .3)
        bottle_pour(img, EB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.95, stream=((PX - 10, 1060), JUICE))
    elif sc == 3:
        if lt < 2.52:
            steps(img, lt, "3. FAZLA TATLI GELİRSE", "BİRAZ LİMON SIK.", ACC, -1, 180)
            paste_c(img, tall(.8, 6, t, 1.4), PX, 1300 + bob * .3)
            squeeze_scene(img, lt, PX + 10, 760, LEMON, paste_c, target_y=1180)
        else:
            steps(img, lt - 2.52, "DAHA HAFİF İSTERSEN", "ÜSTÜNE BİRAZ SODA.", ACC, 1, 170); u = ease((lt - 2.7) / 1.8)
            paste_c(img, tall(.8 + .06 * u, 6, t, 1.4, sl=lt > 4.6, bub=True), PX, 1300 + bob * .3)
            bottle_pour(img, SB, (PX + 10, 800), lt - 2.52, t_in=0, t_tilt=.15, t_back=1.9, t_out=2.3, stream=((PX - 10, 1060), SODA))
    elif sc == 4:
        if lt < 4.31:
            slide(img, 170, "ELMANIN EKŞİMSİ TATLILIĞI", B(118), CREAM, lt, 0, -1); pop(img, 425, "VİSKİNİN TADINI DENGELER", B(112), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(AP, 8 * math.sin(t * 2)), PX - 230, 1000 + bob); paste_c(img, rot(VB, 6 * math.sin(t * 2.4)), PX + 250, 1000 - bob)
            d = ImageDraw.Draw(img); d.text((PX - 22, 940), "+", font=B(140), fill=ACC)
            for i, w in enumerate(("MEŞE", "BAHARAT")):
                if lt > 1.8 + i * .8: label(img, PX + 250, 1400 + 110 * i, w, 72)
            if lt > 1.8: label(img, PX - 230, 1400, "EKŞİ-TATLI", 72)
            return punch(img, lt)
        if lt < 8.27:
            slide(img, 170, "BARMENLER BU İKİLİYİ", B(140), CREAM, lt, 4.31, -1); pop(img, 425, "EN İYİ EŞLEŞMELERDEN SAYAR", B(104), ACC, lt, 4.6, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.84, 6, t, 1.1, sl=True, bub=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            for k in range(3):
                if lt > 5.4 + k * .4: check(ImageDraw.Draw(img), 220 + k * 320, 1760, 70)
            return punch(img, lt)
        slide(img, 170, "ELMA SUYUNU ISIT,", B(160), CREAM, lt, 8.27, -1); pop(img, 425, "KIŞIN SICAK DA İÇİLİR", B(130), ACC, lt, 8.6, rot=-2, pulse=.02)
        paste_c(img, rot(mug(t, 1.6), 3 * math.sin(t * 2)), PX, 1200 + bob)
        if lt > 9.3: paste_c(img, rot(AP, -8), PX + 330, 1500 + bob)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, tall(.82, 5, t, .42, sl=True))
    return punch(img, lt)


go(frame, SC, "reel72_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5)] + [("buz", 1, .05 + k * .22, .22, .5) for k in range(6)] +
   [("dokme", 1, 1.6, 1.0, .6), ("dokme", 2, .3, 1.4, .6), ("kopuk_dokme", 3, 2.8, 1.6, .55), ("kadeh", 4, .5, .3, .4), ("serefe", 4, 4.8, .8, .45)])
