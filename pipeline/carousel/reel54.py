"""Reels 54 (21 Aralık 21:00, Kalabalığa Kokteyl): 'FİNLİLER CİNE GREYFURT GAZOZU KATAR!' ('X ülkesi Y katar' kalıbı; Lonkero)
Kaynak: europeana.eu/hr/blog/lonkero-the-finnish-long-drinks-invented-for-the-1952-olympics (lonkero = 'long drink'in Fince adı; 1952 Helsinki
Olimpiyatı için Alko'nun şişede hazır cin + greyfurt içkisi), chowhound.com/1806013/finnish-long-drink-history (kalabalığa kolay ve çok servis;
evde: bardakta buz, cin, üstüne greyfurt gazozu), en.wikipedia.org/wiki/Hartwall_Original_Long_Drink (Hartwall; barmenlerin yükünü
hafifletmek için). Greyfurt gazozu yoksa taze greyfurt + soda (Paloma #27'deki gibi). Ölçü YOK. Ses r54 (atempo 1.046)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import squeeze_scene, half
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel54.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (16, 58, 120); DISC = (32, 86, 160); ACC = (255, 206, 80)
GRAPE = ((236, 130, 70), (238, 96, 96), (255, 200, 186)); LONK = (246, 196, 178); CLEAR = (226, 236, 240); SODA = (214, 236, 246)
CIN = down(art_bottle(CLEAR, glass=(190, 226, 220), label="CİN", cap=(40, 90, 70), h=440))
GG = down(art_bottle(LONK, glass=(240, 170, 150), label="GREYFURT", cap=(236, 90, 70), h=460))
SB = down(art_bottle(SODA, glass=(170, 210, 230), label="SODA", cap=(40, 110, 170), h=420))
MINI = down(art_bottle(LONK, glass=(240, 170, 150), label="LONKERO", cap=(236, 90, 70), h=300))
GH = half(GRAPE, 80).resize((140, 140)); FL = floaters(54, 14, .4, .7)
SC = load_sc([(0, 3.64), (3.64, 6.23), (6.23, 8.17), (8.17, 11.94), (11.94, 25.54), (25.54, 34.37)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=LONK, bub=False):
    return glass(level, col, n, t, scale=scale, tall=True, bubbles=bub)


def torch(t, s=1.0):
    """meşale: altın sap, titreyen alev"""
    L = Image.new("RGBA", (300, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(110, 230), (190, 230), (166, 500), (134, 500)], fill=(214, 170, 70)); d.rounded_rectangle((90, 200, 210, 250), 16, fill=(240, 200, 100))
    for k, (c, sc_) in enumerate((((240, 90, 30), 1.0), ((255, 170, 40), .72), ((255, 236, 150), .44))):
        w = 100 * sc_; h = 190 * sc_ * (1 + .08 * math.sin(t * 13 + k)); cx = 150 + 8 * math.sin(t * 9 + k)
        d.polygon([(cx - w, 205), (cx - w * .6, 205 - h * .5), (cx + 6 * math.sin(t * 11), 205 - h), (cx + w * .6, 205 - h * .55), (cx + w, 205)], fill=c)
    return L.resize((int(300 * s), int(520 * s)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GH]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(tall(.82, 6, t, 1.45, bub=True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(CIN, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(GG, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + bob)
        title(img, "FİNLİLER CİNE GREYFURT", size=150); hook_box(img, 340, "GAZOZU KATAR!", t, size=200)
        if t > 1.9: pop(img, 1760, "ADI: LONKERO", B(130), INK, t, 1.9, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞA BOL BUZ KOY,", "CİNİ DÖK.", ACC, -1, 230)
        n = min(6, int(lt / .2)); paste_c(img, tall(.22 * ease((lt - 1.4) / .9), n, t, 1.45, CLEAR), PX, 1280 + bob * .3)
        if n < 6: u = (lt % .2) / .2; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 620 + 560 * u * u, 62, lt * 7)
        if lt > 1.15: bottle_pour(img, CIN, (PX + 10, 800), lt - 1.15, t_in=0, t_tilt=.15, t_back=1.0, t_out=1.3, stream=((PX - 10, 1100), CLEAR))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE GREYFURT", "GAZOZUNU EKLE.", ACC, 1, 210); u = ease((lt - .2) / 1.4); c = tuple(int(a + (b - a) * u) for a, b in zip(CLEAR, LONK))
        paste_c(img, tall(.22 + .6 * u, 6, t, 1.45, c, bub=True), PX, 1280 + bob * .3)
        bottle_pour(img, GG, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.45, t_out=1.75, stream=((PX - 10, 1060), LONK))
    elif sc == 3:
        steps(img, lt, "GAZOZ YOKSA:", "TAZE GREYFURT + SODA", ACC, -1, 170)
        u1 = ease((lt - .4) / 1.4); u2 = ease((lt - 2.1) / 1.3); c = tuple(int(a + (b - a) * u1) for a, b in zip(CLEAR, (244, 150, 140)))
        c = tuple(int(a + (b - a) * u2) for a, b in zip(c, LONK)); paste_c(img, tall(.22 + .3 * u1 + .3 * u2, 6, t, 1.45, c, bub=u2 > .1), PX, 1300 + bob * .3)
        if lt < 2.0: squeeze_scene(img, lt, PX + 10, 640, GRAPE, paste_c, target_y=1220); label(img, PX - 330, 1180, "TAZE GREYFURT", 56)
        else: bottle_pour(img, SB, (PX + 10, 800), lt - 1.9, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.75, stream=((PX - 10, 1060), SODA)); label(img, PX - 330, 1180, "SODA", 64)
    elif sc == 4:
        if lt < 4.9:
            slide(img, 170, "NEDEN FİNLİLER?", B(160), CREAM, lt, 0, -1); pop(img, 425, "HELSİNKİ, 1952", B(150), ACC, lt, .9, rot=-2, pulse=.02)
            paste_c(img, torch(t, .95), PX, 760 + 10 * math.sin(t * 2), shadow=False); d = ImageDraw.Draw(img)
            rr = random.Random(7)
            P = sorted([(rr.uniform(1150, 1700), rr.uniform(0, RW), rr.uniform(34, 50), i) for i in range(40)])
            for (y0, x0, r, i) in P:  # kalabalık: arkadan öne
                x = (x0 + 40 * math.sin(t * 2 + i)) % RW; y = y0 + 14 * abs(math.sin(t * 6 + i))
                d.rounded_rectangle((x - r * 1.5, y + r * .7, x + r * 1.5, y + r * 3.2), int(r), fill=rr.choice([(214, 34, 44), (60, 150, 90), (240, 140, 30), (90, 90, 200), (246, 234, 214)]))
                c = rr.choice([(232, 180, 140), (200, 146, 108), (170, 120, 90)]); d.ellipse((x - r, y - r, x + r, y + r), fill=c); d.pieslice((x - r, y - r - 6, x + r, y + r - 10), 180, 360, fill=rr.choice([(60, 40, 30), (200, 160, 90), (30, 30, 34), (120, 80, 50)]))
            if lt > 2.0: pop(img, 1000, "OLİMPİYAT KALABALIĞI!", B(110), INK, lt, 2.0, box=CREAM)
            return punch(img, lt)
        slide(img, 170, "BARMENLER YETİŞSİN DİYE", B(130), CREAM, lt, 4.9, -1)
        pop(img, 425, "LONKERO = LONG DRINK" if lt > 9.7 else "HAZIR ŞİŞEDE!", B(140), ACC, lt, 9.7 if lt > 9.7 else 5.3, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rounded_rectangle((-20, 1040, RW + 20, 1080), 16, fill=(60, 66, 80))  # bant
        for i in range(5): x = (i * 260 + (lt - 4.9) * 240) % 1300 - 110; paste_c(img, MINI, x, 900 + 4 * math.sin(t * 8 + i))
        panel(img, lt, 1200, 1660, BG, 5.6)
        fade_lines(img, 1245, ["1952 Helsinki Olimpiyatı için", "cin ve greyfurt hazır şişede", "karıştırıldı. Lonkero, long drink'in,", "yani uzun içkinin Fince adı."], lt, 5.8, step=1.9, size=58, gap=86)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, tall(.82, 6, t, .42))
    return punch(img, lt)


go(frame, SC, "reel54_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.9, .3, .5)] + [("buz", 1, .05 + k * .2, .22, .5) for k in range(6)] + [("dokme", 1, 1.35, .9, .6),
   ("kopuk_dokme", 2, .25, 1.4, .65), ("plop", 3, .6, .2, .4), ("kopuk_dokme", 3, 2.1, 1.3, .6), ("kadeh", 4, .9, .3, .4), ("kadeh", 4, 5.4, .3, .4), ("serefe", 4, 9.8, .8, .5)], "muzik_yilbasi")
