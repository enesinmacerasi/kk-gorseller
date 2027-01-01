"""Reels 91 (1 Ocak 2027 21:00, Kalabalığa Kokteyl, %5 indirim kapanışı (Enes, 1 Ocak 2027)): 'ÇİNLİLER VİSKİYE YEŞİL ÇAY KATAR!'
Kaynak: scmp.com/magazines/post-magazine/food-drink/article/3237038 (Hong Kong karaoke odalarında 2000'lerde harmanlanmış viski + tatlı şişe
yeşil çay; plastik sürahide soğuk yeşil çay, kırık buz ve viski masaya gelir; 'easier to drink than neat scotch', 'tempering the sharp edge'),
thebeijinger.com/blog/2015/08/07/crossing-every-tea-scotch-stimulating-way-whisky (Çin'deki kulüp ve KTV'lerde sürahiyle içilen klasik
karışım; çay 'takes away some of the burn'). Ölçü YOK, marka YOK. Ses r91. Kapanış cta_yilbasi(fiyat=False) (1 Ocak: yılbaşı kampanyası bitti)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice, jug
from reel_bar import sugar_cube
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel91.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (30, 56, 36); DISC = (46, 84, 50); ACC = (250, 210, 80)
TEA = (196, 204, 96); WHI = (206, 128, 44); MIX = (204, 176, 78)
WB = down(art_bottle(WHI, glass=(190, 120, 50), label="VİSKİ", cap=(30, 30, 30), h=450))
FL = floaters(91, 16, .45, .8)
SC = load_sc([(0, 2.37), (2.37, 6.0), (6.0, 8.73), (8.73, 10.79), (10.79, 18.73), (18.73, 25.6)])


def demlik(t=0.0, scale=1.0, steam=True):
    """demlik (reel77'den, tek katlı)"""
    L = Image.new("RGBA", (420, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L); M = (200, 206, 214); Md = (150, 156, 166)
    d.rounded_rectangle((80, 140, 320, 380), 80, fill=M); d.polygon([(310, 220), (410, 150), (398, 184), (318, 280)], fill=M)
    d.ellipse((170, 100, 230, 150), fill=Md); d.arc((100, 60, 300, 300), 200, 340, fill=Md, width=14)
    d.line((110, 200, 118, 330), fill=(255, 255, 255, 170), width=12)
    if steam:
        for k in range(2):
            ph = (t * .8 + k * .5) % 1; sx = 400 + k * 10; sy = 140 - ph * 110
            d.line([(sx - 20 + 14 * math.sin(ph * 8 + j * .7), sy - j * 12) for j in range(7)], fill=(255, 245, 240, int(200 * (1 - ph))), width=9)
    return L.resize((int(420 * scale), int(400 * scale)), Image.LANCZOS)


def mic(scale=1.0):
    L = Image.new("RGBA", (200, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(70, 150), (130, 150), (112, 460), (88, 460)], fill=(40, 40, 46)); d.ellipse((30, 10, 170, 160), fill=(170, 176, 186))
    for k in range(5): d.line((45 + k * 27, 30, 45 + k * 27, 140), fill=(120, 126, 136), width=5)
    return L.resize((int(200 * scale), int(480 * scale)), Image.LANCZOS)


DM = demlik(0, .9, False); MIC = mic(.9); Js = jug(.8, MIX, 2, 0, .3)
SUG = sugar_cube(70)


def tall(level, col, t, scale=.9):
    return glass(level, col, 4, t, scale=scale, tall=True)


def stir(img, cx, cy, lt):
    d = ImageDraw.Draw(img); a = lt * 9; x = cx + 60 * math.cos(a); y = cy + 20 * math.sin(a)
    d.line((x, y, x + 60, y - 420), fill=(210, 214, 220), width=14)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [Js, SUG]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(jug(.8, MIX, 3, t, 1.35), 3 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(WB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob)
        paste_c(img, rot(DM, -8 - 5 * math.sin(t * 3)), PX + 360, 1250 + bob)
        title(img, "ÇİNLİLER VİSKİYE", size=180); hook_box(img, 340, "YEŞİL ÇAY KATAR!", t, size=180)
        if t > 1.0: pop(img, 1790, "SÜRAHİYLE, KALABALIĞA", B(100), INK, t, 1.0, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. YEŞİL ÇAYI DEMLE,", "ŞEKERLE TATLANDIR, SOĞUT.", ACC, -1, 130)
        u = ease((lt - .2) / 1.3); lv = .5 * u
        if lt < 2.4:
            paste_c(img, jug(lv, TEA, 0, t, 1.4), PX, 1330 + bob * .3)
            bottle_pour(img, demlik(t, 1.0), (PX + 40, 820), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.8, ang_max=70, stream=((PX + 10, 1150), TEA), width=26)
            for k in range(2):
                v = (lt - 1.6 - k * .3) / .4
                if 0 < v < 1: paste_c(img, rot(SUG, v * 200), PX - 30 + 60 * k, 700 + 520 * v * v)
        else:
            paste_c(img, jug(.5, TEA, 0, t, 1.4, frost=ease((lt - 2.4) / .8)), PX, 1330 + bob * .3)
            label(img, PX, 1790, "SOĞUSUN", 80)
    elif sc == 2:
        steps(img, lt, "2. SÜRAHİYİ BUZLA DOLDUR,", "SOĞUK ÇAYI DÖK.", ACC, 1, 190)
        n = min(3, int(lt / .25)); u = ease((lt - .9) / 1.3)
        paste_c(img, jug(.15 + .55 * u, TEA, n, t, 1.4, frost=1), PX, 1330 + bob * .3)
        if lt < .75: v = (lt % .25) / .25; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 700 + 500 * v * v, 50, lt * 7)
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE VİSKİYİ EKLE,", "KARIŞTIR.", ACC, -1, 230)
        u = ease((lt - .2) / 1.0); c = tuple(int(TEA[i] + (MIX[i] - TEA[i]) * u) for i in range(3))
        paste_c(img, jug(.7 + .12 * u, c, 3, t, 1.4, frost=1), PX, 1330 + bob * .3)
        if lt < 1.3: bottle_pour(img, WB, (PX + 20, 820), lt, t_in=0, t_tilt=.1, t_back=1.0, t_out=1.3, stream=((PX, 1120), WHI))
        else: stir(img, PX - 20, 1300, lt)
    elif sc == 4:
        if lt < 2.92:
            slide(img, 170, "HONG KONG'DA", B(170), CREAM, lt, 0, -1); pop(img, 425, "KARAOKE ODALARINA SÜRAHİYLE GELİR", B(96), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(MIC, 12 * math.sin(t * 3)), PX - 280, 1250 + bob)
            paste_c(img, rot(jug(.8, MIX, 3, t, 1.1, frost=1), -3 * math.sin(t * 2.5)), PX + 150, 1250 - bob)
            d = ImageDraw.Draw(img)
            for k in range(3):
                ph = (t * .9 + k * .33) % 1; nx, ny = PX - 380 + 60 * k, 940 - 220 * ph
                d.ellipse((nx, ny, nx + 34, ny + 26), fill=ACC); d.line((nx + 31, ny + 12, nx + 31, ny - 60), fill=ACC, width=7); d.line((nx + 31, ny - 60, nx + 58, ny - 44), fill=ACC, width=7)
            return punch(img, lt)
        if lt < 5.03:
            slide(img, 170, "HERKES KENDİ", B(170), CREAM, lt, 2.92, -1); pop(img, 425, "BARDAĞINI DOLDURUR", B(140), ACC, lt, 3.23, rot=-2, pulse=.02)
            paste_c(img, rot(jug(.6, MIX, 2, t, .9, frost=1), 2 * math.sin(t * 2)), PX, 1050)
            for k, x in enumerate((PX - 340, PX - 115, PX + 115, PX + 340)):
                v = ease((lt - 3.03 - k * .25) / .5); paste_c(img, tall(.75 * v, MIX, t + k, .62), x, 1560 + 10 * math.sin(t * 3 + k))
            return punch(img, lt - 2.92)
        slide(img, 170, "TATLI ÇAY VİSKİNİN", B(150), CREAM, lt, 5.03, -1); pop(img, 425, "KESKİNLİĞİNİ ALIR", B(160), ACC, lt, 5.33, rot=-2, pulse=.02)
        paste_c(img, rot(WB, 6 * math.sin(t * 2.4)), PX - 240, 1180 - bob)
        paste_c(img, rot(tall(.78, MIX, t, 1.0), -3 * math.sin(t * 2)), PX + 220, 1220 + bob)
        d = ImageDraw.Draw(img); d.text((PX - 30, 1080), "+", font=B(140), fill=ACC)
        if lt > 7.21: label(img, PX, 1790, "DAHA KOLAY İÇİLİR", 80); check(ImageDraw.Draw(img), PX + 220, 820, 80)
        return punch(img, lt - 5.03)
    else:
        cta_yilbasi(img, lt, fiyat=False, indirim="%5"); parade(img, lt, t, tall(.78, MIX, t, .42))
    return punch(img, lt)


go(frame, SC, "reel91_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.0, .3, .5), ("dokme_kavanoz", 1, .3, 1.2, .55), ("plop", 1, 2.0, .3, .5),
   ("plop", 1, 2.3, .3, .5)] + [("buz", 2, .05 + k * .25, .2, .5) for k in range(3)] +
   [("dokme_kavanoz", 2, .9, 1.2, .55), ("dokme", 3, .2, .9, .6), ("kadeh", 4, 3.0, .3, .4), ("serefe", 4, 7.3, .8, .45)])
