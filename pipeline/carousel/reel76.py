"""Reels 76 (27 Aralık 21:00, Kalabalığa Kokteyl): 'VİETNAMLILAR BİRAYA BUZ ATAR!' ('X ülkesi Y katar' kalıbı; Y = buz, evde herkeste var.)
Kaynak: e.vnexpress.net/news/travel/food-recipes/beer-on-the-rocks-a-strong-vietnamese-preference-3872163 (682 kişilik anket: %64 'daha soğuk
olsun' diye, %46 tadı hafifletsin diye buz koyuyor; yaklaşık %75'i buzlu birayı seviyor), saigoneer.com/vietnam-heritage/28974 (sıcakla başa
çıkmak için her içki buzla; Saigon'da buz fabrikaları 1879'dan; 'most Vietnamese people today like to drink beer with ice'),
theculturetrip.com/asia/vietnam/articles/how-to-drink-beer-like-a-local-in-vietnam ('a glass with a huge chunk of ice'; buz eridikçe garson
yenisini ekler). Ölçü YOK, marka YOK. Ses r76 (atempo 1.04)."""
from reel_base import *
from bold import art_bottle
from reel_party import pint, bucket, BEER
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel76.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (36, 40, 30); DISC = (58, 66, 44); ACC = (255, 206, 60); RED = (214, 34, 44)
BB = down(art_bottle(BEER, glass=(150, 100, 40), label="BİRA", cap=(214, 180, 60), h=440))


def cube(s=150, a=0.0, alpha=235):
    L = Image.new("RGBA", (int(s * 1.6), int(s * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = s * .3; x, y = s * .15, s * .45
    d.polygon([(x, y), (x + o, y - o), (x + s + o, y - o), (x + s, y)], fill=(250, 253, 255, alpha))
    d.polygon([(x + s, y), (x + s + o, y - o), (x + s + o, y + s - o), (x + s, y + s)], fill=(200, 222, 236, alpha))
    d.rectangle((x, y, x + s, y + s), fill=(226, 240, 248, alpha)); d.line([(x, y), (x + s, y), (x + s, y + s), (x, y + s), (x, y)], fill=(255, 255, 255, 255), width=max(3, int(s / 30)))
    d.line((x + s * .18, y + s * .2, x + s * .18, y + s * .75), fill=(255, 255, 255, 200), width=max(3, int(s / 22)))
    return L.rotate(a, expand=True, resample=Image.BICUBIC)


def flag(s=1.0):
    L = Image.new("RGBA", (180, 120), RED + (255,)); d = ImageDraw.Draw(L); cx, cy, R, r = 90, 62, 40, 16
    d.polygon([(cx + (R if k % 2 == 0 else r) * math.cos(-math.pi / 2 + k * math.pi / 5), cy + (R if k % 2 == 0 else r) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)], fill=(255, 220, 0))
    return L.resize((int(180 * s), int(120 * s)), Image.LANCZOS)


def person(on, s=1.0):
    L = Image.new("RGBA", (160, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = ACC if on else (120, 120, 110)
    d.ellipse((45, 10, 115, 80), fill=c); d.rounded_rectangle((25, 95, 135, 250), 40, fill=c)
    return L.resize((int(160 * s), int(260 * s)), Image.LANCZOS)


def iced(level=.8, foam=.5, t=0.0, scale=1.5, ice_s=1.0, ice_y=0.0, col=None):
    """bira bardağı + içinde iri buz (ice_s 0 -> buz yok; ice_y bardak içi düşey konum 0 dip, 1 ağız)"""
    import reel_party as rp
    old = rp.BEER; rp.BEER = col or BEER; G = pint(level, foam, t, 1.0); rp.BEER = old
    if ice_s > .05:
        C = cube(int(120 * ice_s), 8 * math.sin(t * 2), 200); y = 600 - 40 - C.height + 20 - 440 * ice_y + 6 * math.sin(t * 3)
        G.alpha_composite(C, (int(180 - C.width / 2), int(y)))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


FLG = flag(.55); ICEs = cube(60); FL = floaters(76, 24, .55, .95)
SC = load_sc([(0, 2.23), (2.23, 4.32), (4.32, 6.36), (6.36, 8.33), (8.33, 25.7), (25.7, 35.02)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [FLG, ICEs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(iced(.8, .5, t, 1.5), 2 * math.sin(t * 2.5)), PX, 1230 + bob)
        paste_c(img, rot(BB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(cube(150), -10 + 20 * math.sin(t * 2)), PX + 370, 1250 + bob)
        title(img, "VİETNAMLILAR", size=190); hook_box(img, 340, "BİRAYA BUZ ATAR!", t, size=180)
        if t > 1.2: pop(img, 1790, "SICAK ÜLKENİN USULÜ", B(100), INK, t, 1.2, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞA İRİ BİR", "BUZ PARÇASI KOY.", ACC, -1, 190); u = min(1, lt / .6)
        if lt < .6:
            paste_c(img, iced(0, 0, t, 1.7, 0), PX, 1300 + bob * .5); paste_c(img, rot(cube(170), lt * 200), PX, 600 + 650 * u * u)
        else:
            k = min(1, (lt - .6) / .3); paste_c(img, iced(0, 0, t, 1.7, 1.0, .08 * math.sin(k * math.pi)), PX, 1300 + bob * .5)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE SOĞUK BİRAYI", "YAVAŞÇA DÖK.", ACC, 1, 190); u = ease((lt - .2) / 1.5)
        paste_c(img, iced(.8 * u, .5 * u, t, 1.7, 1.0, .35 * u), PX, 1300 + bob * .5)
        bottle_pour(img, BB, (PX + 20, 830), lt, t_in=0, t_tilt=.12, t_back=1.6, t_out=1.9, stream=((PX, 1060), BEER))
    elif sc == 3:
        steps(img, lt, "3. BUZ ERİDİKÇE", "YENİSİNİ EKLE.", ACC, -1, 200)
        if lt < 1.0: paste_c(img, iced(.8, .4, t, 1.7, 1 - .55 * ease(lt / .9), .35), PX, 1300 + bob * .5)
        else:
            u = min(1, (lt - 1.0) / .5); paste_c(img, iced(.8, .4, t, 1.7, .45 if u < 1 else 1.0, .35), PX, 1300 + bob * .5)
            if u < 1: paste_c(img, rot(cube(150), lt * 200), PX, 600 + 500 * u * u)
            else: pop(img, 1790, "HEP BUZ GİBİ", B(110), INK, lt, 1.5, box=ACC)
    elif sc == 4:
        if lt < 2.68:
            slide(img, 170, "VİETNAM'DA BİRA", B(160), CREAM, lt, 0, -1); pop(img, 425, "NEREDEYSE HEP BUZLA", B(130), ACC, lt, .3, rot=-2, pulse=.02)
            paste_c(img, rot(FLG.resize((540, 360)), 4 * math.sin(t * 2)), PX, 900 + bob); paste_c(img, iced(.8, .4, t, 1.0), PX, 1430 - bob)
            return punch(img, lt)
        if lt < 10.75:
            slide(img, 170, "ANKETTE HER 3 KİŞİDEN 2'Sİ:", B(118), CREAM, lt, 2.68, -1); pop(img, 425, "BİRA DAHA SOĞUK KALSIN", B(120), ACC, lt, 3.0, rot=-2, pulse=.02)
            for i in range(3):
                k = ease((lt - 3.4 - i * .3) / .4); paste_c(img, person(i < 2 and lt > 4.6, 1.3), PX - 300 + 300 * i, 1050 + 60 * (1 - k) + 6 * math.sin(t * 4 + i))
            if lt > 6.2: paste_c(img, rot(iced(.8, .4, t, .75), 4 * math.sin(t * 3)), PX - 220, 1500 + bob)
            if lt > 6.9: label(img, PX + 170, 1420, "TADI DA", 84); label(img, PX + 170, 1540, "HAFİFLER", 84)
            return punch(img, lt - 2.68)
        if lt < 13.63:
            slide(img, 170, "KALABALIK ODADA", B(160), CREAM, lt, 10.75, -1); pop(img, 425, "BİRA HEMEN ILINIR", B(140), ACC, lt, 11.0, rot=-2, pulse=.02)
            paste_c(img, rot(pint(.8, .2, t, 1.5), 3 * math.sin(t * 3)), PX, 1250 + bob); d = ImageDraw.Draw(img)
            for k in range(3):
                x = PX - 120 + k * 120; d.line([(x + 18 * math.sin(t * 4 + k + j * .7), 760 - j * 30) for j in range(8)], fill=(255, 140, 90, 200), width=10)
            return punch(img, lt - 10.75)
        slide(img, 170, "MASAYA BİR KOVA BUZ", B(150), CREAM, lt, 13.63, -1); pop(img, 425, "HERKES KENDİSİ ATSIN", B(130), ACC, lt, 13.9, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1560, RW - 40, 1620), 20, fill=(120, 76, 40))
        paste_c(img, bucket(t, .9, 0, 9), PX, 1100 + bob * .5)
        for i in range(4):
            k = ease((lt - 14.3 - i * .3) / .4); paste_c(img, iced(.8, .4, t + i, .5), 160 + i * 253, 1470 + 40 * (1 - k) + 4 * math.sin(t * 5 + i))
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, iced(.8, .4, t, .42))
    return punch(img, lt)


go(frame, SC, "reel76_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.2, .3, .5), ("buz", 1, .5, .3, .7), ("kopuk_dokme", 2, .3, 1.6, .65),
   ("buz", 3, 1.4, .3, .6), ("kadeh", 4, .3, .3, .4), ("pop", 4, 4.6, .3, .5), ("buz", 4, 14.0, .3, .5), ("serefe", 4, 15.5, .8, .45)], "muzik_yilbasi")
