"""Reels 82 (29 Aralık 21:00, Kalabalığa Kokteyl): 'POLONYALILAR BİRAYA BAL KATIP ISITIR!'
Kaynak: theculturetrip.com/europe/poland/articles/what-exactly-is-grzane-piwo-polands-hot-beer (grzane piwo / grzaniec: ısıtılıp sıcak
servis edilen bira; bal, portakal, karanfil, tarçın, zencefil; özellikle kışın), polonist.com/polish-mulled-beer-grzaniec (portakal sıkılır,
baharat ve bal; kısık ateş, 'do not bring it to boil'; soğuk aylarda, Noel pazarlarında). Ölçü YOK, marka YOK. Ses r82 (atempo 1.03)."""
from reel_base import *
from bold import art_bottle, art_wheel
import reel_pot as RP
from reel_pot import pot, mug, hotglass
from reel_party import squeeze_scene, half, whole, pint
from reel_bar import xmark, check
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel82.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (40, 24, 14); DISC = (76, 44, 20); ACC = (255, 196, 70)
BEERC = (214, 136, 36); RP.WINE = BEERC; RP.WINE_L = (236, 170, 70)
ORANGE = ((240, 130, 30), (252, 170, 60), (255, 206, 120))
HON = (236, 166, 30)
BB = down(art_bottle(BEERC, glass=(120, 70, 30), label="BİRA", cap=(200, 170, 60), h=450))
ORW = down(art_wheel(*ORANGE, r=70, seg=10, seed=3))


def honey(s=1.0, dip=0.0):
    L = Image.new("RGBA", (300, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 120, 260, 370), 50, fill=HON); d.rounded_rectangle((60, 80, 240, 130), 16, fill=(200, 120, 40))
    d.rounded_rectangle((70, 210, 230, 290), 14, fill=(250, 236, 200)); f = B(64); w = d.textlength("BAL", font=f); d.text((150 - w / 2, 216), "BAL", font=f, fill=(120, 70, 20))
    d.line((70, 150, 76, 340), fill=(255, 230, 150, 180), width=12)
    return L.resize((int(300 * s), int(380 * s)), Image.LANCZOS)


def tencere(t, lv=1.0, c=4, flame=False, s=.9):
    P = pot(lv, t, steam=lv > .02, flame=flame, contents=c)
    return P.resize((int(P.width * s), int(P.height * s)), Image.LANCZOS)


def boil(img, cx, cy, t, n=10):
    d = ImageDraw.Draw(img); rr = random.Random(int(t * 15))
    for _ in range(n):
        x = cx + rr.uniform(-200, 200); y = cy + rr.uniform(-30, 20); r = rr.uniform(10, 26)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 230, 170), width=5)


HJ = honey(.35); FL = floaters(82, 24, .5, .9)
SC = load_sc([(0, 2.67), (2.67, 6.01), (6.01, 8.17), (8.17, 11.2), (11.2, 25.8), (25.8, 34.68)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [ORW, HJ]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(hotglass(.75, 0, t, 1.3, True, BEERC), 2 * math.sin(t * 2.5)), PX, 1260 + bob)
        paste_c(img, rot(BB, 14 + 6 * math.sin(t * 3)), PX - 390, 1150 - bob); paste_c(img, rot(honey(.8), -8 - 4 * math.sin(t * 3)), PX + 380, 1320 + bob)
        title(img, "POLONYALILAR BİRAYA", size=150); hook_box(img, 330, "BAL KATIP ISITIR!", t, size=180)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BİRAYI TENCEREYE DÖK,", "PORTAKAL SIK.", ACC, -1, 190)
        u = ease((lt - .2) / 1.4); paste_c(img, tencere(t, .02 + u, 0 if lt < 2.2 else 1), PX, 1380 + bob * .3)
        if lt < 1.8: bottle_pour(img, BB, (PX + 40, 800), lt, t_in=0, t_tilt=.12, t_back=1.4, t_out=1.7, stream=((PX + 20, 1100), BEERC))
        else: squeeze_scene(img, (lt - 1.8) * 1.3, PX, 640, ORANGE, paste_c, target_y=1100)
        if lt > .3: label(img, PX, 1800, "BİRA" if lt < 1.8 else "PORTAKAL", 80)
    elif sc == 2:
        steps(img, lt, "2. BAL, KARANFİL", "VE TARÇIN EKLE.", ACC, 1, 180)
        c = 1 if lt < .9 else (3 if lt > 1.5 else 2); paste_c(img, tencere(t, 1, c), PX, 1380 + bob * .3)
        if lt < .9:
            bottle_pour(img, honey(.6), (PX + 40, 820), lt * 1.6, t_in=0, t_tilt=.12, t_back=1.0, t_out=1.3, ang_max=120, stream=((PX + 20, 1100), HON), width=14)
        if lt > .1: label(img, PX, 1800, "BAL" if lt < .9 else ("TARÇIN" if lt < 1.5 else "KARANFİL"), 80)
    elif sc == 3:
        steps(img, lt, "3. KISIK ATEŞ,", "KAYNATMA!", ACC, -1, 210)
        if lt < 2.0: paste_c(img, tencere(t, 1, 3, True), PX, 1380 + bob * .3)
        else:
            paste_c(img, tencere(t, 1, 3, True, .6), PX - 230, 1300)
            paste_c(img, rot(hotglass(.7 * ease((lt - 2.0) / .8), 0, t, 1.0, True, BEERC), 3 * math.sin(t * 3)), PX + 230, 1350 + bob)
            label(img, PX, 1800, "KUPALARA SÜZ", 80)
    elif sc == 4:
        if lt < 3.61:
            slide(img, 170, "POLONYA'DA ADI:", B(160), CREAM, lt, 0, -1); pop(img, 425, "GRZANE PIWO", B(200), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(hotglass(.75, 0, t, 1.3, True, BEERC), 2 * math.sin(t * 2)), PX, 1250 + bob)
            if lt > 1.4: label(img, PX, 1750, "ISITILMIŞ BİRA", 80)
            return punch(img, lt)
        if lt < 4.77:
            slide(img, 170, "KIŞIN", B(150), CREAM, lt, 3.61, -1); pop(img, 425, "İÇİLİR", B(170), ACC, lt, 3.8, rot=-2, pulse=.02)
            paste_c(img, rot(hotglass(.75, 0, t, 1.3, True, BEERC), 2 * math.sin(t * 2)), PX, 1250 + bob)
            d = ImageDraw.Draw(img)
            for k in range(7):
                x = PX - 450 + k * 150; y = 760 + ((t * 260 + k * 190) % 1150); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(240, 246, 255))
            return punch(img, lt - 3.61)
        if lt < 8.66:
            slide(img, 170, "BAL BİRANIN ACISINI", B(140), CREAM, lt, 4.77, -1); pop(img, 425, "YUMUŞATIR", B(190), ACC, lt, 5.0, rot=-2, pulse=.02)
            paste_c(img, rot(honey(1.0), 6 * math.sin(t * 3)), PX - 220, 1250 + bob); paste_c(img, rot(hotglass(.75, 0, t, 1.0, True, BEERC), -3 * math.sin(t * 3)), PX + 220, 1260 - bob)
            if lt > 6.6: label(img, PX, 1760, "BAHARAT: SICACIK KOKU", 76)
            return punch(img, lt - 4.77)
        if lt < 10.64:
            slide(img, 170, "KAYNATIRSAN", B(150), CREAM, lt, 8.66, -1); pop(img, 425, "ALKOLÜ UÇAR", B(170), ACC, lt, 8.9, rot=-2, pulse=.02)
            paste_c(img, tencere(t, 1, 3, True), PX, 1350); boil(img, PX, 1335, t)
            if lt > 9.3: xmark(ImageDraw.Draw(img), PX, 1250, 130 * ease((lt - 9.3) / .25))
            return punch(img, lt - 8.66)
        slide(img, 170, "KALABALIKTA:", B(180), CREAM, lt, 10.64, -1); pop(img, 425, "BİR TENCERE YAP", B(170), ACC, lt, 10.9, rot=-2, pulse=.02)
        paste_c(img, tencere(t, 1, 3, False, .75), PX, 1150 + bob * .5)
        for k, x in enumerate((PX - 330, PX - 110, PX + 110, PX + 330)):
            if lt > 11.4 + k * .3: paste_c(img, rot(hotglass(.7, 0, t + k, .5, True, BEERC), 4 * math.sin(t * 3 + k)), x, 1620 + 10 * math.sin(t * 3 + k))
        if lt > 12.8: label(img, PX, 1830, "HERKES KUPASINI KENDİ DOLDURSUN", 60)
        return punch(img, lt - 10.64)
    else:
        cta_yilbasi(img, lt); parade(img, lt, t, hotglass(.75, 0, t, .45, True, BEERC))
    return punch(img, lt)


go(frame, SC, "reel82_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("kopuk_dokme", 1, .2, 1.5, .55), ("plop", 1, 2.2, .4, .4),
   ("plop", 2, .3, .4, .4), ("plop", 2, 1.0, .4, .4), ("plop", 2, 1.6, .4, .4), ("fokur", 3, .2, 1.8, .4), ("dokme", 3, 2.1, .8, .5),
   ("pop", 4, .4, .3, .5), ("fokur", 4, 8.7, 1.6, .4), ("kadeh", 4, 11.5, .3, .4), ("kadeh", 4, 12.1, .3, .4), ("serefe", 4, 12.8, .8, .45)])
