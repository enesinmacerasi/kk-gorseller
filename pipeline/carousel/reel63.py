"""Reels 63 (24 Aralık 15:30, e-kitaplar %20): 'VİSKİYE KOLA YERİNE ZENCEFİLLİ GAZOZ KAT!' (Whisky Ginger / highball)
Kaynak: whiskyadvocate.com/whiskey-ginger-cocktail-recipe (buzlu uzun bardak, viski, üstüne zencefilli gazoz, limon/lime; 'oak-aged spirits
and spicy ginger'; Prohibition'da yayıldı), vinepair.com/articles/the-history-of-the-ginger-highball-cocktail ('vanilla, spice, and malt'
zencefilin tatlı-acı notalarıyla; lime), foodrepublic.com/1481424 ('without overpowering the alcohol'; Prohibition 'may have' -> 'anlatılır').
Ölçü YOK, marka YOK. Ses r63."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import squeeze_scene, half, LIME
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel63.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (92, 44, 16); DISC = (128, 66, 26); ACC = (255, 210, 90)
WHISKY = (214, 140, 50); GING = (238, 214, 150); MIX = (228, 176, 92); COLA = (74, 30, 18)
VB = down(art_bottle(WHISKY, glass=(200, 140, 70), label="VİSKİ", cap=(40, 30, 24), h=450))
GB = down(art_bottle(GING, glass=(170, 200, 150), label="ZENCEFİLLİ GAZOZ", cap=(60, 140, 70), h=460))
KB = down(art_bottle(COLA, glass=(90, 50, 34), label="KOLA", cap=(214, 34, 44), h=420))
SHELL = half(LIME, 80).resize((130, 130))


def ginger(s=1.0):
    """zencefil kökü: boğumlu açık kahve gövde"""
    L = Image.new("RGBA", (320, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = (214, 170, 100); e = (176, 130, 70)
    for (x0, y0, x1, y1) in ((20, 80, 180, 150), (140, 60, 260, 130), (90, 20, 170, 100), (220, 100, 300, 170), (200, 20, 270, 80)):
        d.ellipse((x0, y0, x1, y1), fill=c)
    for x in (80, 150, 230): d.arc((x - 30, 70, x + 30, 150), 250, 290, fill=e, width=6)
    d.ellipse((240, 110, 290, 160), fill=(246, 222, 150))
    return L.resize((int(320 * s), int(200 * s)), Image.LANCZOS)


GR = ginger(.55); FL = floaters(63, 16, .45, .8)
SC = load_sc([(0, 4.5), (4.5, 7.13), (7.13, 8.53), (8.53, 11.97), (11.97, 22.73), (22.73, 31.18)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, shell=False, bub=False):
    G = glass(level, col, n, t, scale=1.0, tall=True, bubbles=bub); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    if shell: L.alpha_composite(rot(SHELL, 160 + 6 * math.sin(t * 2)), (200, int(500 + 6 * math.sin(t * 3))))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GR, SHELL]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(tall(.82, 5, t, 1.35, shell=True, bub=True), 2 * math.sin(t * 2.5)), PX, 1230 + bob)
        paste_c(img, rot(VB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob)
        if t < 2.2:
            paste_c(img, rot(KB, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + bob)
            if t > 1.1: xmark(ImageDraw.Draw(img), PX + 380, 1150, 120)
        else:
            k = ease((t - 2.2) / .4); paste_c(img, rot(GB, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + 500 * (1 - k) + bob)
        title(img, "VİSKİYE KOLA YERİNE", size=150); hook_box(img, 340, "ZENCEFİLLİ GAZOZ!", t, size=170)
        if t > 2.8: pop(img, 1790, "TADI BAMBAŞKA OLUR", B(100), INK, t, 2.8, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. UZUN BARDAĞI", "BUZLA DOLDUR.", ACC, -1, 210)
        n = min(7, int(lt / .22)); paste_c(img, tall(0, n, t, 1.4), PX, 1280 + bob * .3)
        if n < 7: u = (lt % .22) / .22; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
    elif sc == 2:
        steps(img, lt, "2. VİSKİYİ", "DÖK.", ACC, 1, 240); u = ease((lt - .2) / 1.0)
        paste_c(img, tall(.28 * u, 7, t, 1.4, WHISKY), PX, 1280 + bob * .3)
        bottle_pour(img, VB, (PX + 10, 800), lt, t_in=0, t_tilt=.1, t_back=1.05, t_out=1.3, stream=((PX - 10, 1120), WHISKY))
    elif sc == 3:
        if lt < 2.0:
            steps(img, lt, "3. ÜSTÜNE SOĞUK", "ZENCEFİLLİ GAZOZ.", ACC, -1, 175); u = ease((lt - .2) / 1.5)
            c = tuple(int(a + (b - a) * u) for a, b in zip(WHISKY, MIX)); paste_c(img, tall(.28 + .54 * u, 7, t, 1.4, c, bub=True), PX, 1280 + bob * .3)
            bottle_pour(img, GB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.95, stream=((PX - 10, 1060), GING))
        else:
            steps(img, lt - 2.0, "4. BİRAZ", "LİME SIK.", ACC, 1, 230)
            paste_c(img, tall(.82, 7, t, 1.4, MIX, shell=lt > 3.2, bub=True), PX, 1300 + bob * .3)
            squeeze_scene(img, lt - 2.0, PX + 10, 760, LIME, paste_c, target_y=1180)
    elif sc == 4:
        if lt < 5.6:
            slide(img, 170, "ZENCEFİLİN ACIMSI TADI", B(130), CREAM, lt, 0, -1); pop(img, 425, "VİSKİYLE ÇOK İYİ ANLAŞIR", B(110), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(GR.resize((int(GR.width * 2.2), int(GR.height * 2.2))), 8 * math.sin(t * 2)), PX - 230, 1000 + bob)
            paste_c(img, rot(VB, 6 * math.sin(t * 2.4)), PX + 250, 1000 - bob)
            d = ImageDraw.Draw(img); d.text((PX - 22, 940), "+", font=B(140), fill=ACC)
            for i, w in enumerate(("VANİLYA", "BAHARAT")):
                if lt > 1.8 + i * .8: label(img, PX + (-230 if i == 0 else 250), 1420 + 30 * i, w, 72)
            if lt > 3.4:
                paste_c(img, rot(KB.resize((int(KB.width * .7), int(KB.height * .7))), -8), PX - 300, 1690); xmark(ImageDraw.Draw(img), PX - 300, 1690, 80)
                pop(img, 1700, "TADI BASTIRMAZ", B(84), INK, lt, 3.4, box=CREAM)
            return punch(img, lt)
        slide(img, 170, "AMERİKA, İÇKİ YASAĞI", B(140), CREAM, lt, 5.6, -1); pop(img, 425, "YILLARINDA YAYILDI", B(130), ACC, lt, 5.9, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img)
        for k in range(3):  # gizli kasalar
            x = 230 + k * 310; y = 1050 + 10 * math.sin(t * 3 + k)
            d.rounded_rectangle((x - 120, y - 90, x + 120, y + 90), 14, fill=(120, 76, 40)); d.line((x - 120, y, x + 120, y), fill=(84, 50, 24), width=8)
            d.line((x - 120, y - 90, x + 120, y + 90), fill=(84, 50, 24), width=8)
            if lt > 6.6 + k * .4: paste_c(img, VB.resize((int(VB.width * .5), int(VB.height * .5))), x, y - 160)
        paste_c(img, rot(tall(.82, 6, t, .78, shell=True, bub=True), 3 * math.sin(t * 3)), PX, 1420 + bob)
        fade_lines(img, 1820, ["Öyle anlatılır."], lt, 7.6, size=62)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.82, 5, t, .42, shell=True))
    return punch(img, lt)


go(frame, SC, "reel63_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 2.2, .3, .5)] + [("buz", 1, .05 + k * .22, .22, .5) for k in range(7)] +
   [("dokme", 2, .3, .9, .6), ("kopuk_dokme", 3, .3, 1.5, .65), ("plop", 3, 3.3, .2, .4), ("kadeh", 4, .5, .3, .4), ("kapak", 4, 6.6, .3, .4), ("serefe", 4, 8.5, .8, .5)])
