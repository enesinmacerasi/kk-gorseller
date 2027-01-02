"""Reels 92 (2 Ocak 2027 15:30, e-kitaplar, %5 indirim): 'VOTKAYA ANANAS SUYU KAT! KAVANOZDA ÇALKALA.'
Kaynak: vinepair.com/articles/cocktails-without-egg-whites-guide (bartender Omar YeeFoon: ananas suyu 'will naturally foam when
agitated and adds texture'), vinepair.com/articles/fluffy-juice-explained (çırpılmış/havalandırılmış meyve suyu dokusu, ananas),
drinkripples.com/blog/recipe-french-martini (votka + taze ananas suyu shaker'da sert çalkalanınca köpük). Ölçü YOK, marka YOK.
reel89 iskeleti + reel_bar.jar (kavanoz, Evde Kokteyl'e bağlanır). Ses r92."""
from reel_base import *
from reel_cta import cta_kitaplar_sade
from bold import art_bottle
from reel_glass import glass, ice
from reel_bar import jar
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel92.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (26, 70, 60); DISC = (36, 96, 80); ACC = (255, 214, 60)
VOD = (232, 240, 244); PIN = (250, 214, 90); MIX = (248, 222, 120); FOAM = (255, 250, 232)
VB = down(art_bottle(VOD, glass=(210, 226, 236), label="VOTKA", cap=(180, 30, 40), h=450))
FL = floaters(92, 14, .4, .75)
SC = load_sc([(0, 3.17), (3.17, 5.69), (5.69, 7.53), (7.53, 11.25), (11.25, 19.36), (19.36, 29.35)])


def pineapple(scale=1.0):
    L = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k, (a, c) in enumerate(((-24, (40, 140, 60)), (24, (40, 140, 60)), (-14, (60, 170, 70)), (14, (60, 170, 70)), (0, (80, 190, 80)))):
        leaf = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); ImageDraw.Draw(leaf).polygon([(135, 190), (150, 20 + 10 * abs(k - 2)), (165, 190)], fill=c)
        L.alpha_composite(leaf.rotate(a, center=(150, 190), resample=Image.BICUBIC))
    LV = L.copy(); d = ImageDraw.Draw(L); d.ellipse((50, 160, 250, 460), fill=(226, 160, 40))
    for i in range(-4, 6):
        d.line([(50 + i * 40, 160), (50 + i * 40 + 220, 460)], fill=(170, 110, 30), width=6)
        d.line([(250 - i * 40, 160), (250 - i * 40 - 220, 460)], fill=(170, 110, 30), width=6)
    m = Image.new("L", (300, 480), 0); ImageDraw.Draw(m).ellipse((50, 160, 250, 460), fill=255)
    body = L.copy(); L2 = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); L2.paste(body, (0, 0), m)
    L3 = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); L3.alpha_composite(LV); L3.alpha_composite(L2)
    return L3.resize((int(300 * scale), int(480 * scale)), Image.LANCZOS)


def carton(scale=1.0):
    """meyve suyu kutusu (markasız)"""
    L = Image.new("RGBA", (300, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40, 110), (150, 40), (260, 110)], fill=(255, 230, 120)); d.rectangle((40, 110, 260, 460), fill=(250, 200, 50))
    d.rectangle((40, 110, 260, 140), fill=(255, 230, 120)); d.rectangle((200, 20, 232, 70), fill=(230, 230, 230))
    d.ellipse((95, 190, 205, 320), fill=(226, 160, 40)); d.polygon([(130, 200), (150, 150), (170, 200)], fill=(60, 160, 70))
    f = fit("ANANAS SUYU", B(44), 210); d.text((150 - d.textlength("ANANAS SUYU", font=f) / 2, 370), "ANANAS SUYU", font=f, fill=(60, 30, 10))
    return L.resize((int(300 * scale), int(480 * scale)), Image.LANCZOS)


PA = pineapple(.9); PAs = pineapple(.32); CT = down(carton(.95))


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, foam=0.0):
    G = glass(level, col, n, t, scale=1.0, tall=True)
    if foam > 0 and level > .05:
        d = ImageDraw.Draw(G); lt = 640 - 510 * level; h = 70 * foam; x0 = 80 + 10 + (110 - lt) * 0 + 14; x1 = 380 - 24
        d.rounded_rectangle((x0, lt - h, x1, lt + 14), 26, fill=FOAM)
        rb = random.Random(int(t * 6))
        for _ in range(int(16 * foam)):
            bx = rb.uniform(x0 + 16, x1 - 16); by = rb.uniform(lt - h + 10, lt + 4); r = rb.uniform(4, 9)
            d.ellipse((bx - r, by - r, bx + r, by + r), outline=(236, 226, 196), width=3)
    L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [PAs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        a = 16 * math.sin(t * 14) if t > 1.4 else 0
        paste_c(img, rot(jar(.5, MIX, 5, True, t, 1.6), a), PX + 250, 1200 + bob)
        paste_c(img, rot(VB, 10 + 5 * math.sin(t * 3)), PX - 330, 1150 - bob)
        paste_c(img, rot(PA, -6 * math.sin(t * 2.5)), PX - 40, 1330 + bob)
        title(img, "VOTKAYA ANANAS SUYU KAT!", size=150); hook_box(img, 340, "KAVANOZDA ÇALKALA!", t, size=130)
        if t > 1.2: pop(img, 1790, "KÖPÜRSÜN", B(120), INK, t, 1.2, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KAVANOZA BUZ KOY,", "VOTKAYI DÖK.", ACC, -1, 220)
        if lt < .9:
            n = min(6, int(lt / .15)); paste_c(img, jar(0, MIX, n, False, t, 1.9), PX, 1300 + bob * .3)
            if n < 6: u = (lt % .15) / .15; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
        else:
            u = ease((lt - .9) / 1.0); paste_c(img, jar(.25 * u, VOD, 6, False, t, 1.9), PX, 1300 + bob * .3)
            bottle_pour(img, VB, (PX + 10, 800), lt - .9, t_in=0, t_tilt=.05, t_back=1.2, t_out=1.5, stream=((PX - 10, 1060), VOD))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "ANANAS SUYUNU EKLE.", ACC, 1, 170); u = ease((lt - .2) / 1.3)
        paste_c(img, jar(.25 + .4 * u, MIX, 6, False, t, 1.9), PX, 1300 + bob * .3)
        bottle_pour(img, CT, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.7, stream=((PX - 10, 1060), PIN))
        if lt > .5: label(img, PX, 1790, "ANANAS SUYU", 80)
    elif sc == 3:
        steps(img, lt, "3. KAPAĞI KAPAT, ÇALKALA,", "BUZLU BARDAĞA DÖK.", ACC, -1, 170)
        if lt < 2.2:
            a = 26 * math.sin(lt * 18) if lt > .3 else 0
            paste_c(img, rot(jar(.65, MIX, 6, True, t, 1.8), a), PX + 50 * math.sin(lt * 18) * (lt > .3), 1250 - 40 * abs(math.sin(lt * 18)))
            if lt > .6: pop(img, 1790, "İYİCE ÇALKALA", B(100), INK, lt, .6, box=CREAM)
        else:
            u = ease((lt - 2.4) / 1.0)
            paste_c(img, tall(.7 * u, 5, t, 1.25, foam=u), PX - 130, 1330)
            ang = 115 * ease((lt - 2.2) / .3); paste_c(img, rot(jar(.65 * (1 - u), MIX, 6, False, t, 1.2), ang), PX + 230, 820)
            if .3 < u < .98: ImageDraw.Draw(img).line([(PX + 60, 880), (PX - 60, 960), (PX - 110, 1200)], fill=MIX, width=22, joint="curve")
    elif sc == 4:
        if lt < 3.4:
            slide(img, 170, "ANANAS SUYU", B(180), CREAM, lt, 0, -1); pop(img, 425, "ÇALKALANINCA KÖPÜRÜR", B(120), ACC, lt, .8, rot=-2, pulse=.02)
            a = 20 * math.sin(t * 16); paste_c(img, rot(jar(.65, MIX, 6, True, t, 1.4), a), PX - 220, 1200 + bob)
            paste_c(img, tall(.7, 5, t, 1.0, foam=min(1, lt / 1.2)), PX + 220, 1250 - bob)
            return punch(img, lt)
        slide(img, 170, "ÜSTÜNDE İNCE,", B(180), CREAM, lt, 3.4, -1); pop(img, 425, "YUMUŞAK BİR KÖPÜK", B(140), ACC, lt, 3.7, rot=-2, pulse=.02)
        paste_c(img, rot(tall(.7, 5, t, 1.35, foam=1), 3 * math.sin(t * 3)), PX, 1250 + bob)
        if lt > 5.6: pop(img, 1790, "TADI DA YUMUŞAK", B(110), INK, lt, 5.6, box=ACC)
        return punch(img, lt - 3.4)
    else:
        cta_kitaplar_sade(img, lt, indirim="%5"); parade(img, lt, t, tall(.7, 5, t, .42, foam=1))
    return punch(img, lt)


go(frame, SC, "reel92_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.2, .3, .5)] + [("buz", 1, .05 + k * .15, .15, .5) for k in range(6)] +
   [("dokme", 1, 1.0, .8, .6), ("dokme", 2, .2, 1.3, .6), ("calkalama", 3, .3, 1.8, .6), ("kapak", 3, .1, .3, .5), ("dokme_kavanoz", 3, 2.4, 1.0, .55), ("serefe", 4, 5.6, .8, .45)])
