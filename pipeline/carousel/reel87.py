"""Reels 87 (31 Aralık 18:30, e-kitaplar %20, barmen notu): 'YILBAŞINDA ŞAMPANYAYA CİN, LİMON VE ŞEKER KAT! ADI FRENCH 75.'
Klasik tarif eksiksiz (Enes 30 Aralık): cin, taze limon suyu, şeker şurubu, şampanya; buzla çalkala, flüt kadehe süz, üstü şampanya,
limon kabuğu. Kaynak: vinepair.com/cocktail-recipe/french-75 (cin + limon + şurup buzla çalkalanır, flüte süzülür, şampanya eklenir,
limon kabuğu; 'Under no circumstances should you put ice in your glass'), abc.virginia.gov/products/recipes/classic/french75 (aynı yapılış,
limon kabuğu), diffordsguide.com/encyclopedia/1267/cocktails/french-75-cocktail-history (adı 1. Dünya Savaşı Fransız 75 mm sahra topu;
1927 tarifi limon suyu, şeker, cin, şampanya; 'Hits with remarkable precision'). Ölçü YOK, marka YOK. Ses r87 (atempo 1.10)."""
from reel_base import *
from bold import art_bottle
from reel_bar import flute, jar, bubbly, peel
from reel_party import squeeze_scene, LEMON, half
from reel_glass import ice
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel87.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (20, 26, 44); DISC = (34, 44, 74); ACC = (240, 206, 110)
GIN = (232, 240, 244); MIX = (240, 230, 170); CH = (244, 222, 140); SYR = (246, 240, 226)
CB = down(art_bottle(GIN, glass=(200, 226, 230), label="CİN", cap=(40, 90, 130), h=450))
SB = down(art_bottle(SYR, glass=(220, 220, 210), label="ŞEKER ŞURUBU", cap=(200, 60, 60), h=380))
BUB = bubbly(0, 0, .4, .55); BUBc = bubbly(1, 1, 1, .55)
LS = half(LEMON, 40); FL = floaters(87, 24, .55, .95)
SC = load_sc([(0, 5.47), (5.47, 8.85), (8.85, 10.58), (10.58, 14.09), (14.09, 27.03), (27.03, 34.84)])


def lpeel(scale=1.0):
    L = Image.new("RGBA", (300, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 20, 290, 100), 40, fill=(236, 196, 30)); d.rounded_rectangle((26, 34, 274, 86), 30, fill=(252, 226, 90))
    rr = random.Random(2)
    for _ in range(30):
        x, y = rr.uniform(30, 270), rr.uniform(36, 84); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(220, 180, 20))
    return L.resize((int(300 * scale), int(120 * scale)), Image.LANCZOS)


def star(d, cx, cy, r, col):
    pts = [(cx + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), cy - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.polygon(pts, fill=col)


def cannon(img, cx, cy, t, fire=0.0):
    L = Image.new("RGBA", (900, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L); rec = -40 * math.exp(-6 * fire) * (fire > 0)
    bar = [(200 + rec, 230), (820 + rec, 150), (840 + rec, 210), (220 + rec, 320)]
    d.polygon(bar, fill=(90, 100, 80)); d.ellipse((150 + rec, 210, 290 + rec, 350), fill=(70, 80, 64))
    d.polygon([(260, 300), (80, 470), (120, 480), (320, 320)], fill=(110, 80, 50))
    for wx in (300,):
        d.ellipse((wx - 130, 250, wx + 130, 510), fill=(120, 86, 50)); d.ellipse((wx - 100, 280, wx + 100, 480), fill=(0, 0, 0, 0))
        for k in range(8):
            a = k * math.pi / 4 + t; d.line((wx, 380, wx + 120 * math.cos(a), 380 + 120 * math.sin(a)), fill=(120, 86, 50), width=14)
        d.ellipse((wx - 26, 354, wx + 26, 406), fill=(80, 60, 40))
    d.text((470, 330), "75", font=B(110), fill=CREAM)
    if fire > 0:
        r = 60 + 260 * min(1, fire * 3); a = int(255 * max(0, 1 - fire * 1.4))
        d.ellipse((840 - r * .3, 180 - r * .5, 840 + r * .7, 180 + r * .5), fill=(255, 220, 120, a))
    paste_c(img, L, cx, cy)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [LS]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    for k in range(6):
        star(d, (k * 197 + 60) % RW, 560 + (k * 131) % 1200, 14 + 6 * math.sin(t * 4 + k), (255, 230, 150))
    if sc == 0:
        paste_c(img, rot(flute(.85, t, 1.9, MIX), 2 * math.sin(t * 2.5)), PX, 1260 + bob)
        paste_c(img, rot(CB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(BUBc, -12 - 6 * math.sin(t * 3)), PX + 370, 1200 + bob)
        title(img, "ŞAMPANYAYA", size=180); hook_box(img, 340, "CİN, LİMON VE ŞEKER KAT!", t, size=118)
        if lt > 3.6: pop(img, 1790, "ADI: FRENCH 75", B(120), INK, lt, 3.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. CİN, TAZE LİMON, ŞEKER", "ŞURUBU. BUZLA ÇALKALA!", ACC, -1, 140)
        if lt < 2.2:
            lv = .18 * ease((lt - .1) / .6) + .08 * ease((lt - .9) / .5) + .08 * ease((lt - 1.6) / .5)
            paste_c(img, jar(lv, MIX, 6 if lt > 1.9 else 0, False, t, 1.8), PX, 1300 + bob * .3)
            bottle_pour(img, CB, (PX + 20, 880), lt, t_in=0, t_tilt=.08, t_back=.6, t_out=.8, stream=((PX, 1060), GIN))
            if .8 < lt < 1.6: squeeze_scene(img, (lt - .8) * 2, PX, 700, LEMON, paste_c, target_y=1060)
            if lt > 1.5: bottle_pour(img, SB, (PX + 20, 880), lt - 1.5, t_in=0, t_tilt=.06, t_back=.5, t_out=.7, stream=((PX, 1060), SYR))
            nm = "CİN" if lt < .8 else ("LİMON" if lt < 1.5 else "ŞEKER ŞURUBU"); label(img, PX, 1720, nm, 80)
        else:
            a = 28 * math.sin((lt - 2.2) * 18); paste_c(img, rot(jar(.34, MIX, 6, True, t, 1.8, lidcol=(60, 80, 140)), a), PX + 60 * math.sin((lt - 2.2) * 18), 1250 - 50 * abs(math.sin((lt - 2.2) * 18)))
            pop(img, 1760, "BUZLA ÇALKALA", B(100), INK, lt, 2.25, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. İNCE UZUN", "KADEHE SÜZ.", ACC, 1, 210); u = ease((lt - .3) / 1.2)
        paste_c(img, flute(.4 * u, t, 1.9, MIX), PX - 120, 1340)
        a = 120 * ease(lt / .3); paste_c(img, rot(jar(.34 * (1 - u), MIX, 6, True, t, 1.3, lidcol=(60, 80, 140)), a), PX + 220, 860)
        if .3 < lt: ImageDraw.Draw(img).line([(PX + 30, 940), (PX - 80, 1020), (PX - 118, 1080)], fill=MIX, width=16, joint="curve")
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜ SOĞUK ŞAMPANYA,", "LİMON KABUĞUNU SIK.", ACC, -1, 150)
        if lt < 2.0:
            u = ease((lt - .2) / 1.6); paste_c(img, flute(.4 + .45 * u, t, 1.9, MIX, foam=.6 * math.sin(math.pi * min(1, u))), PX - 80, 1340)
            bottle_pour(img, BUB, (PX + 60, 800), lt, t_in=0, t_tilt=.15, t_back=1.7, t_out=1.95, stream=((PX - 80, 1000), CH))
            label(img, PX, 1790, "ŞAMPANYA", 80)
        else:
            paste_c(img, flute(.85, t, 1.9, MIX), PX - 80, 1340)
            k = ease((lt - 2.0) / .6); paste_c(img, rot(lpeel(1.2), 20 + 160 * k), PX - 60, 820)
            if lt > 2.4:
                rr = random.Random(int(lt * 10)); d = ImageDraw.Draw(img)
                for _ in range(10): x = PX - 60 + rr.uniform(-90, 90); y = 900 + rr.uniform(0, 140); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 236, 120))
            label(img, PX, 1790, "LİMON KABUĞU", 80)
    elif sc == 4:
        if lt < 3.53:
            slide(img, 170, "BARMEN NOTU:", B(150), CREAM, lt, 0, -1); pop(img, 425, "KADEHE BUZ KOYMA", B(150), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(flute(.85, t, 1.6, MIX), 3 * math.sin(t * 3)), PX, 1250 + bob)
            for k in range(3): ice(ImageDraw.Draw(img), PX - 280 + 280 * k, 1000 + 30 * math.sin(t * 3 + k), 60, t + k)
            if lt > 1.2: xmark(ImageDraw.Draw(img), PX, 1030, 130 * ease((lt - 1.2) / .25))
            if lt > 1.8: label(img, PX, 1720, "ŞAMPANYA SULANIR", 76)
            return punch(img, lt)
        if lt < 7.18:
            slide(img, 170, "LİMONU TAZE SIK,", B(160), CREAM, lt, 3.53, -1); pop(img, 425, "HAZIR LİMON SOSU OLMAZ", B(120), ACC, lt, 4.0, rot=-2, pulse=.02)
            squeeze_scene(img, ((lt - 3.53) % 1.8) * 1.1, PX - 200, 1000, LEMON, paste_c, target_y=1300)
            if lt > 4.2: check(ImageDraw.Draw(img), PX - 200, 1500, 80)
            d = ImageDraw.Draw(img); d.rounded_rectangle((PX + 140, 950, PX + 340, 1400), 40, fill=(250, 236, 130)); d.rounded_rectangle((PX + 200, 880, PX + 280, 960), 16, fill=(60, 140, 60))
            if lt > 4.8: xmark(ImageDraw.Draw(img), PX + 240, 1180, 110 * ease((lt - 4.8) / .25))
            return punch(img, lt - 3.53)
        if lt < 11.46:
            slide(img, 170, "1. DÜNYA SAVAŞI:", B(160), CREAM, lt, 7.18, -1); pop(img, 425, "FRANSIZLARIN 75'LİK TOPU", B(112), ACC, lt, 7.9, rot=-2, pulse=.02)
            cannon(img, PX - 40, 1200 + bob * .3, t * .3, max(0, lt - 10.2))
            if lt > 9.0: paste_c(img, rot(flute(.85, t, .9, MIX), 4 * math.sin(t * 3)), PX + 380, 1560 + bob)
            return punch(img, lt - 7.18)
        slide(img, 170, "ÇÜNKÜ", B(150), CREAM, lt, 11.46, -1); pop(img, 425, "TOP GİBİ VURUR!", B(170), ACC, lt, 11.6, rot=-3, pulse=.03)
        paste_c(img, rot(flute(.85, t, 1.6, MIX), 6 * math.sin(t * 9)), PX, 1250 + bob)
        return punch(img, lt - 11.46)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, flute(.85, t, .5, MIX))
    return punch(img, lt)


go(frame, SC, "reel87_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 3.6, .3, .5), ("dokme", 1, .1, .6, .6), ("dokme", 1, 1.5, .5, .5)] +
   [("buz", 1, 1.9 + k * .1, .2, .45) for k in range(3)] + [("calkalama", 1, 2.2, 1.2, .7), ("dokme", 2, .3, 1.2, .55), ("kopuk_dokme", 3, .2, 1.6, .65),
   ("plop", 4, 1.2, .4, .45), ("pop", 4, 10.2, .4, .7), ("kadeh", 4, 11.6, .3, .4), ("serefe", 4, 11.8, .8, .45)])
