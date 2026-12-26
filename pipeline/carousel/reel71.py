"""Reels 71 (26 Aralık 15:30, e-kitaplar %20): 'CİN TONİĞE SALATALIK AT! ÇOK DAHA FERAH OLUR.'
Kaynak: peelwithzeal.com/cucumber-gin-and-tonic (buzlu bardağa salatalık dilimleri, cin, 'top with tonic'; 'refreshing', narenciyesiz
sevenlere; 'do not muddle the cucumber, it leaves large unpleasant chunks'), punchdrink.com/recipes/cucumber-g-t (salatalık dilimi +
cin + tonik; 'crisp cucumbers'). Ölçü YOK, marka YOK. Gaz uyarısı YOK. Ses r71."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel71.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (22, 64, 48); DISC = (34, 92, 66); ACC = (190, 240, 140)
GIN = (226, 238, 236); TON = (236, 244, 240); MIX = (214, 236, 222)
CB = down(art_bottle(GIN, glass=(200, 226, 220), label="CİN", cap=(40, 90, 70), h=450))
TB = down(art_bottle(TON, glass=(170, 210, 190), label="TONİK", cap=(230, 200, 60), h=440))
LB = None


def cuc_slice(r=60):
    L = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 4
    d.ellipse((c - r, c - r, c + r, c + r), fill=(40, 110, 50)); d.ellipse((c - r + 9, c - r + 9, c + r - 9, c + r - 9), fill=(196, 230, 150))
    d.ellipse((c - r * .55, c - r * .55, c + r * .55, c + r * .55), fill=(222, 240, 186))
    for i in range(8):
        a = i * math.pi / 4; d.ellipse((c + r * .32 * math.cos(a) - 6, c + r * .32 * math.sin(a) - 9, c + r * .32 * math.cos(a) + 6, c + r * .32 * math.sin(a) + 9), fill=(246, 250, 220))
    return L


def cucumber(s=1.0, cut=0.0):
    """bütün salatalık; cut 0-1: sağ ucundan dilimlenmiş kısım"""
    L = Image.new("RGBA", (620, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x1 = 600 - 300 * cut
    d.rounded_rectangle((20, 20, x1, 150), 65, fill=(46, 110, 50))
    for k in range(9): d.ellipse((60 + k * 58, 50 + 30 * (k % 2), 70 + k * 58, 60 + 30 * (k % 2)), fill=(120, 170, 90))
    d.ellipse((x1 - 40, 22, x1 + 20, 148), fill=(196, 230, 150))
    return L.resize((int(620 * s), int(170 * s)), Image.LANCZOS)


SL = cuc_slice(); SLs = SL.resize((70, 70)); FL = floaters(71, 16, .45, .8)
SC = load_sc([(0, 3.01), (3.01, 6.27), (6.27, 8.49), (8.49, 10.49), (10.49, 22.95), (22.95, 31.26)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=MIX, slices=0, bub=False, mush=False):
    G = glass(level, col, n, t, scale=1.0, tall=True, bubbles=bub); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    rs = random.Random(3)
    for k in range(slices):
        y = 640 - k * 110 if level < .05 else 700 - (level * 520) * (k + 1) / (slices + 1)
        L.alpha_composite(SL.resize((96, 96)).rotate(20 * k + 8 * math.sin(t * 2 + k), resample=Image.BICUBIC), (190 + 70 * (k % 2), int(y)))
    if mush:
        d = ImageDraw.Draw(L)
        for k in range(14): x = rs.uniform(150, 400); y = rs.uniform(380, 720) + 8 * math.sin(t * 3 + k); d.polygon([(x, y), (x + 22, y + 6), (x + 10, y + 24)], fill=(70, 140, 60))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [SLs]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(tall(.82, 5, t, 1.35, slices=3, bub=True), 2 * math.sin(t * 2.5)), PX, 1240 + bob)
        paste_c(img, rot(CB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob)
        paste_c(img, rot(cucumber(.75), -30 - 6 * math.sin(t * 3)), PX + 330, 1150 + bob)
        title(img, "CİN TONİĞE", size=190); hook_box(img, 340, "SALATALIK AT!", t, size=200)
        if t > 1.4: pop(img, 1790, "ÇOK DAHA FERAH OLUR", B(100), INK, t, 1.4, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞIN DİBİNE", "İNCE SALATALIK DİLİMİ", ACC, -1, 150)
        n = min(3, int(lt / .7)); paste_c(img, tall(0, 0, t, 1.4, slices=n), PX, 1330 + bob * .3)
        paste_c(img, cucumber(.9, cut=min(1, lt / 2.4)), PX, 720 + bob * .4)
        if n < 3: u = (lt % .7) / .7; paste_c(img, SL.rotate(lt * 200, resample=Image.BICUBIC), PX + 120 - 60 * u, 800 + 600 * u * u)
    elif sc == 2:
        if lt < 1.0:
            steps(img, lt, "2. BUZLA DOLDUR,", "CİNİ DÖK.", ACC, 1, 230)
            n = min(6, int(lt / .15)); paste_c(img, tall(0, n, t, 1.4, slices=3), PX, 1300 + bob * .3)
            if n < 6: u = (lt % .15) / .15; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 640 + 560 * u * u, 62, lt * 7)
        else:
            steps(img, lt, "2. BUZLA DOLDUR,", "CİNİ DÖK.", ACC, 1, 230); u = ease((lt - 1.0) / 1.0)
            paste_c(img, tall(.3 * u, 6, t, 1.4, GIN, slices=3), PX, 1300 + bob * .3)
            bottle_pour(img, CB, (PX + 10, 800), lt - 1.0, t_in=0, t_tilt=.05, t_back=.95, t_out=1.2, stream=((PX - 10, 1120), GIN))
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE", "SOĞUK TONİK EKLE.", ACC, -1, 190); u = ease((lt - .2) / 1.5)
        paste_c(img, tall(.3 + .52 * u, 6, t, 1.4, MIX, slices=3, bub=True), PX, 1300 + bob * .3)
        bottle_pour(img, TB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.95, stream=((PX - 10, 1060), TON))
    elif sc == 4:
        if lt < 5.0:
            slide(img, 170, "SALATALIĞIN TAZE KOKUSU", B(124), CREAM, lt, 0, -1); pop(img, 425, "CİNİN BİTKİLERİYLE ANLAŞIR", B(108), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(cucumber(.7), 8 * math.sin(t * 2)), PX - 250, 1000 + bob); paste_c(img, rot(CB, 6 * math.sin(t * 2.4)), PX + 280, 1000 - bob)
            d = ImageDraw.Draw(img); d.text((PX + 40, 940), "+", font=B(140), fill=ACC)
            for i, w in enumerate(("TAZE", "YEŞİL", "FERAH")):
                if lt > 1.6 + i * .7: label(img, 250 + i * 290, 1420 + 20 * (i % 2), w, 74)
            return punch(img, lt)
        if lt < 7.64:
            slide(img, 170, "LİMON OLMADAN DA", B(160), CREAM, lt, 5.0, -1); pop(img, 425, "FERAH BİR CİN TONİK", B(130), ACC, lt, 5.3, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.82, 6, t, 1.1, slices=3, bub=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            return punch(img, lt)
        if lt < 10.16:
            slide(img, 170, "SALATALIĞI EZME,", B(170), CREAM, lt, 7.64, -1); pop(img, 425, "DİLİM DİLİM BIRAK", B(140), ACC, lt, 7.9, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.82, 6, t, 1.0, slices=3, bub=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            if lt > 8.6: check(ImageDraw.Draw(img), PX + 300, 900, 90)
            return punch(img, lt)
        slide(img, 170, "EZERSEN BARDAKTA", B(160), CREAM, lt, 10.16, -1); pop(img, 425, "PARÇALAR YÜZER", B(160), ACC, lt, 10.4, rot=-2, pulse=.02)
        paste_c(img, rot(tall(.82, 4, t, 1.0, slices=0, bub=True, mush=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
        if lt > 10.9: xmark(ImageDraw.Draw(img), PX + 300, 900, 90)
    else:
        cta_kitaplar(img, lt); parade(img, lt, t, tall(.82, 5, t, .42, slices=2))
    return punch(img, lt)


go(frame, SC, "reel71_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.4, .3, .5)] + [("plop", 1, .5 + k * .7, .2, .45) for k in range(3)] +
   [("buz", 2, .05 + k * .15, .15, .5) for k in range(6)] + [("dokme", 2, 1.1, .8, .6), ("kopuk_dokme", 3, .3, 1.5, .65), ("kadeh", 4, .5, .3, .4),
   ("serefe", 4, 5.4, .8, .45)])
