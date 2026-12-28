"""Reels 78 (28 Aralık 18:30, e-kitaplar %20, barmen notu): 'CİNE LİMON, ŞEKER VE SODA KAT! ADI TOM COLLINS.'
Kaynak: en.wikipedia.org/wiki/Tom_Collins (cin, limon suyu, şeker şurubu, soda; 'Mix the gin, lemon juice and sugar syrup in a tall glass with
ice, top up with soda water'; 1874 'Great Tom Collins Hoax': New York, Pennsylvania; 'Have you seen Tom Collins?' seni bir barda kötülüyor),
vinepair.com/wine-blog/the-great-tom-collins-hoax-of-1874-that-birthed-the-famous-drink (New York ve Philadelphia; bir barmen aynı adla içki
yaptı, Tom Collins'i soran içkisini aldı). Barmen notu: toz şeker soğukta zor erir, önce limon suyunda eritilir. Ölçü YOK, marka YOK. Ses r78 (atempo 1.15)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass
from reel_party import squeeze_scene, LEMON, half, whole
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel78.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (24, 40, 52); DISC = (34, 62, 80); ACC = (255, 214, 70)
GIN = (232, 240, 244); MIX = (240, 238, 196); LEMJ = (250, 236, 150); SUG = (252, 252, 248)
CB = down(art_bottle(GIN, glass=(200, 226, 230), label="CİN", cap=(40, 90, 130), h=450))
SB = down(art_bottle((220, 236, 240), glass=(190, 220, 226), label="SODA", cap=(60, 140, 200), h=420))
LW = down(art_wheel(*LEMON, r=80, seg=10, seed=4)); LEM = whole(LEMON, 140)


def tall(level, col, n, t, scale=1.5, wedge=False, bub=False, sugar=0.0, spoon=None):
    G = glass(level, col, n, t, wedge=LW if wedge else None, scale=1.0, bubbles=bub, tall=True); d = ImageDraw.Draw(G)
    if sugar > 0:
        rr = random.Random(5)
        for _ in range(int(160 * sugar)):
            x = rr.uniform(120, 340); y = 640 - rr.uniform(0, 40) * sugar; d.rectangle((x, y, x + 6, y + 6), fill=SUG)
    if spoon is not None:
        x = 230 + 90 * math.cos(spoon); d.line((x, 620, x + 60, 30), fill=(210, 214, 220), width=12)
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def sugar_spoon(full=1.0):
    L = Image.new("RGBA", (360, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((120, 60, 350, 50), fill=(210, 214, 220), width=16); d.ellipse((10, 20, 150, 100), fill=(210, 214, 220))
    if full > 0:
        rr = random.Random(2)
        for _ in range(int(70 * full)):
            x = rr.uniform(30, 130); y = rr.uniform(26, 70); d.rectangle((x, y, x + 7, y + 7), fill=SUG)
    return L


def bubble(img, cx, cy, lines, lt, size=74):
    k = ease(lt / .35)
    if k <= 0: return
    f = B(size); dd = ImageDraw.Draw(img); w = max(dd.textlength(s, font=f) for s in lines) + 80; h = len(lines) * (size + 12) + 60
    L = Image.new("RGBA", (int(w) + 20, int(h) + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w, h), 40, fill=CREAM); d.polygon([(w * .3, h - 2), (w * .22, h + 70), (w * .45, h - 2)], fill=CREAM)
    for i, s in enumerate(lines): d.text((w / 2 - d.textlength(s, font=f) / 2, 30 + i * (size + 12)), s, font=f, fill=INK)
    L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))))
    paste_c(img, L, cx, cy)


def person(col, t, s=1.0, q=False):
    L = Image.new("RGBA", (220, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((60, 20, 160, 120), fill=(232, 190, 150)); d.rounded_rectangle((40, 130, 180, 330), 50, fill=col)
    d.rectangle((50, 20, 170, 50), fill=(40, 34, 30)); d.rectangle((30, 46, 190, 58), fill=(40, 34, 30))
    if q: d.text((150, -10), "?", font=B(110), fill=ACC)
    return L.resize((int(220 * s), int(340 * s)), Image.LANCZOS)


SP = sugar_spoon(); FL = floaters(78, 24, .55, .95)
SC = load_sc([(0, 3.53), (3.53, 7.88), (7.88, 10.05), (10.05, 11.72), (11.72, 27.48), (27.48, 35.02)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [LW, down(__import__('bold').art_wheel(*LEMON, r=60, seg=8, seed=2))]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, MIX, 4, t, 1.45, True, True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(CB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(LEM, -10 - 6 * math.sin(t * 3)), PX + 370, 1320 + bob)
        title(img, "CİNE LİMON,", size=190); hook_box(img, 340, "ŞEKER VE SODA KAT!", t, size=148)
        if t > 1.6: pop(img, 1790, "ADI: TOM COLLINS", B(110), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. LİMON SUYU VE ŞEKER,", "ERİYENE KADAR KARIŞTIR.", ACC, -1, 140)
        lv = .12 * ease(lt / 1.6); sg = ease((lt - 1.6) / .5) * (1 - ease((lt - 2.6) / 1.4))
        paste_c(img, tall(lv, LEMJ, 0, t, 1.6, sugar=sg, spoon=t * 9 if lt > 2.4 else None), PX, 1330 + bob * .3)
        if lt < 1.6: squeeze_scene(img, lt, PX, 680, LEMON, paste_c, target_y=1500)
        elif lt < 2.4:
            u = ease((lt - 1.6) / .3); paste_c(img, rot(sugar_spoon(1 - ease((lt - 1.9) / .3)), -20 - 40 * u), PX + 40, 900)
        if lt > .3: label(img, PX, 1780, "LİMON SUYU" if lt < 1.6 else ("ŞEKER" if lt < 2.4 else "ŞEKER ERİSİN"), 76)
    elif sc == 2:
        steps(img, lt, "2. CİNİ EKLE,", "BUZLA DOLDUR.", ACC, 1, 200)
        lv = .12 + .22 * ease(lt / .9); n = 0 if lt < 1.1 else min(5, int((lt - 1.1) / .15) + 1)
        paste_c(img, tall(lv, MIX, n, t, 1.6), PX, 1330 + bob * .3)
        if lt < 1.1: bottle_pour(img, CB, (PX + 20, 860), lt, t_in=0, t_tilt=.1, t_back=.8, t_out=1.0, stream=((PX, 1060), GIN))
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE", "SOĞUK SODA.", ACC, -1, 200)
        paste_c(img, tall(.34 + .44 * ease(lt / 1.2), MIX, 5, t, 1.6, lt > 1.3, True), PX, 1330 + bob * .3)
        bottle_pour(img, SB, (PX + 20, 860), lt, t_in=0, t_tilt=.1, t_back=1.0, t_out=1.25, stream=((PX, 1060), (230, 240, 244)))
    elif sc == 4:
        if lt < 2.78:
            slide(img, 170, "BARMEN NOTU:", B(150), CREAM, lt, 0, -1); pop(img, 425, "ŞEKERİ BUZDAN ÖNCE ERİT!", B(124), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.15, LEMJ, 0, t, 1.4, spoon=t * 9), 2 * math.sin(t * 2)), PX, 1250 + bob)
            if lt > 1.2: check(ImageDraw.Draw(img), PX + 300, 1150, 70)
            return punch(img, lt)
        if lt < 4.85:
            slide(img, 170, "SOĞUKTA ŞEKER ERİMEZ,", B(124), CREAM, lt, 2.78, -1); pop(img, 425, "DİBE ÇÖKER", B(170), ACC, lt, 3.1, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.78, MIX, 5, t, 1.4, sugar=1.0), 2 * math.sin(t * 2)), PX, 1250 + bob)
            if lt > 3.6: xmark(ImageDraw.Draw(img), PX, 1250, 120 * ease((lt - 3.6) / .25))
            return punch(img, lt - 2.78)
        if lt < 6.57:
            slide(img, 170, "ADININ HİKÂYESİ", B(160), CREAM, lt, 4.85, -1); pop(img, 425, "BİR ŞAKADAN GELİYOR", B(140), ACC, lt, 5.1, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.8, MIX, 4, t, 1.3, True, True), 3 * math.sin(t * 3)), PX, 1250 + bob)
            return punch(img, lt - 4.85)
        if lt < 11.66:
            slide(img, 170, "NEW YORK, 1874", B(170), CREAM, lt, 6.57, -1)
            paste_c(img, person((60, 110, 160), t, 1.4), PX - 230, 1350 + bob); paste_c(img, person((170, 60, 50), t, 1.4, lt > 9.5), PX + 230, 1350 - bob)
            bubble(img, PX - 60, 820, ["TOM COLLINS SENİ", "BARDA KÖTÜLÜYOR!"], lt - 7.2, 80)
            return punch(img, lt - 6.57)
        if lt < 13.8:
            slide(img, 170, "İNSANLAR BARLARI", B(160), CREAM, lt, 11.66, -1); pop(img, 425, "DOLAŞIP ONU ARADI", B(150), ACC, lt, 11.9, rot=-2, pulse=.02)
            x = PX - 400 + ((lt - 11.66) * 420) % 800
            paste_c(img, person((170, 60, 50), t, 1.3, True), x, 1300 + 20 * abs(math.sin(t * 8)))
            d = ImageDraw.Draw(img)
            for k in range(3): d.text((PX - 380 + k * 330, 900 + 30 * math.sin(t * 3 + k)), "?", font=B(150), fill=ACC)
            return punch(img, lt - 11.66)
        slide(img, 170, "BİR BARMEN DE", B(170), CREAM, lt, 13.8, -1); pop(img, 425, "BU ADLA İÇKİ YAPTI", B(150), ACC, lt, 14.1, rot=-2, pulse=.02)
        paste_c(img, rot(tall(.8, MIX, 4, t, 1.3, True, True), 3 * math.sin(t * 3)), PX, 1250 + bob)
        if lt > 14.6: label(img, PX, 1700, "TOM COLLINS", 90)
        return punch(img, lt - 13.8)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, tall(.8, MIX, 3, t, .4, True))
    return punch(img, lt)


go(frame, SC, "reel78_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5), ("plop", 1, .5, .4, .4), ("kapak", 1, 1.7, .5, .4),
   ("dokme", 2, .1, .8, .6)] + [("buz", 2, 1.1 + k * .15, .22, .5) for k in range(5)] +
   [("kopuk_dokme", 3, .1, 1.2, .6), ("plop", 4, 3.6, .5, .45), ("pop", 4, 7.2, .3, .5), ("kadeh", 4, 14.3, .3, .4), ("serefe", 4, 14.8, .8, .45)])
