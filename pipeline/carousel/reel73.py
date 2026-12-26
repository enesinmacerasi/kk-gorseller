"""Reels 73 (26 Aralık 21:00, Kalabalığa Kokteyl): 'UKRAYNALILAR VOTKAYA ACI BİBER ATAR!' ('X ülkesi Y katar' kalıbı; Y = evde olan acı biber)
Kaynak: en.wikipedia.org/wiki/Horilka ('horilka z pertsem ... bottled with hot chilli peppers'; 'whole fruits of red peppers ... put into the
bottle'; pertsivka; 'medova z pertsem' = biber + bal), insidehook.com/food/pepper-infused-vodka-recipe (bütün acı biber, kabuğu çizilir,
oda sıcaklığında en az 3 gün, 'taste it daily', biber süzülür, 'chill well before serving'), petersfoodadventures.com/pepper-vodka (biberi
yıka, boyuna çizik; oda sıcaklığında 7-10 gün; 'Serve chilled'). Ölçü YOK, marka YOK. Ses r73 (atempo 1.1)."""
from reel_base import *
from bold import art_bottle
from reel_party import freezer
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel73.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (24, 40, 78); DISC = (36, 60, 110); ACC = (255, 214, 0); RED = (214, 40, 36)
VOD = (232, 240, 246); TINT = (244, 214, 170)
VB = down(art_bottle(VOD, glass=(214, 228, 238), label="VOTKA", cap=(30, 90, 170), h=660))


def chili(s=1.0, cut=0.0):
    """kırmızı acı biber: yeşil sap, kıvrık uç; cut 0-1 boyuna çizik"""
    L = Image.new("RGBA", (420, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = [(60 + 330 * u, 70 + 30 * u * u - 34 * (1 - u) * math.sin(u * 3.1) ) for u in [i / 44 for i in range(45)]]
    for i, (x, y) in enumerate(pts):
        r = 34 * (1 - i / 48) + 4; d.ellipse((x - r, y - r, x + r, y + r), fill=RED)
    d.ellipse((60, 40, 90, 60), fill=(255, 130, 120))
    d.rounded_rectangle((14, 54, 66, 80), 10, fill=(70, 130, 50)); d.line((20, 66, 0, 40), fill=(70, 130, 50), width=10)
    if cut > 0:
        n = int(14 * cut); d.line(pts[4:4 + 2 * n], fill=(130, 16, 16), width=6)
    return L.resize((int(420 * s), int(140 * s)), Image.LANCZOS)


CH = chili(.5); FL = floaters(73, 16, .45, .8)
SC = load_sc([(0, 2.52), (2.52, 5.83), (5.83, 8.6), (8.6, 14.19), (14.19, 26.43), (26.43, 35.13)])


def pbottle(k=1.0, tint=0.0, cap=True, s=1.0):
    """votka şişesi, içinde acı biber (k görünürlük), tint 0-1 renk alma"""
    L = VB.copy()
    if tint > 0:
        a = L.split()[3]; w = Image.new("RGBA", L.size, TINT + (0,)); w.putalpha(a.point(lambda v: int(v * .35 * tint))); L.alpha_composite(w)
    if k > 0:
        c = chili(.42).rotate(80, expand=True, resample=Image.BICUBIC); c.putalpha(c.split()[3].point(lambda v: int(v * k)))
        L.alpha_composite(c, (int(L.width / 2 - c.width / 2), int(L.height * .5 - c.height / 2)))
    if not cap:
        d = ImageDraw.Draw(L); d.rectangle((L.width / 2 - 30, 0, L.width / 2 + 30, 40), fill=(0, 0, 0, 0))
    return L.resize((int(L.width * s), int(L.height * s)), Image.LANCZOS) if s != 1 else L


def shot(level, t, col=VOD, scale=1.0):
    L = Image.new("RGBA", (260, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0, x1, top, bot = 30, 230, 40, 370
    d.polygon([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        y = bot - 50 - 250 * level; w = 3 * math.sin(t * 7); k = (y - top) / (bot - top) * 30
        d.polygon([(x0 + k + 7, y + w), (x0 + 32, bot - 48), (x1 - 32, bot - 48), (x1 - k - 7, y - w)], fill=col)
    d.polygon([(x0 + 26, bot - 46), (x0 + 30, bot), (x1 - 30, bot), (x1 - 26, bot - 46)], fill=(240, 232, 216))
    d.line([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=CREAM, width=9); d.ellipse((x0, top - 13, x1, top + 13), outline=CREAM, width=7)
    return L.resize((int(260 * scale), int(400 * scale)), Image.LANCZOS)


def flag(s=1.0):
    L = Image.new("RGBA", (180, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((0, 0, 180, 60), fill=(0, 87, 183)); d.rectangle((0, 60, 180, 120), fill=(255, 215, 0))
    return L.resize((int(180 * s), int(120 * s)), Image.LANCZOS)


def honey(s=1.0):
    L = Image.new("RGBA", (260, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30, 70, 230, 290), 40, fill=(232, 160, 30)); d.rounded_rectangle((50, 40, 210, 80), 12, fill=(150, 90, 40))
    d.rounded_rectangle((70, 150, 190, 220), 14, fill=CREAM); d.text((86, 160), "BAL", font=B(50), fill=INK)
    return L.resize((int(260 * s), int(300 * s)), Image.LANCZOS)


FLG = flag(.5)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [CH, FLG]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(pbottle(1, .6), 3 * math.sin(t * 2.5)), PX, 1220 + bob)
        paste_c(img, rot(chili(.9), 20 + 8 * math.sin(t * 3)), PX - 300, 1500 - bob); paste_c(img, rot(FLG.resize((300, 200)), -8 + 4 * math.sin(t * 2)), PX + 340, 1000 + bob)
        title(img, "UKRAYNALILAR VOTKAYA", size=140); hook_box(img, 340, "ACI BİBER ATAR!", t, size=200)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ACI BİBERİ YIKA,", "BOYUNA ÇİZİK AT.", ACC, -1, 180)
        u = ease((lt - 1.2) / 1.4); paste_c(img, rot(chili(1.9, cut=u), -4 + 2 * math.sin(t * 2)), PX, 1150 + bob * .4)
        d = ImageDraw.Draw(img)
        if lt < 1.2:
            for k in range(8):
                x = PX - 300 + k * 80; y = 700 + ((lt * 600 + k * 90) % 300); d.ellipse((x - 8, y - 14, x + 8, y + 14), fill=(140, 200, 255))
        else:
            x = PX - 260 + 520 * u; d.polygon([(x, 1080), (x + 160, 1000), (x + 180, 1020), (x + 20, 1100)], fill=(210, 214, 220)); d.rectangle((x + 150, 980, x + 260, 1010), fill=(70, 50, 40))
    elif sc == 2:
        steps(img, lt, "2. ŞİŞEYE AT,", "KAPAĞINI KAPAT.", ACC, 1, 200)
        k = ease((lt - .3) / 1.0); paste_c(img, pbottle(k, 0, cap=lt > 1.6), PX, 1250 + bob * .3)
        if lt < 1.3:
            c = chili(.6).rotate(80, expand=True, resample=Image.BICUBIC); paste_c(img, c, PX, 650 + 450 * ease(lt / 1.3))
        if lt > 1.6: pop(img, 1790, "KAPAK SIKI", B(100), INK, lt, 1.6, box=ACC)
    elif sc == 3:
        if lt < 3.6:
            steps(img, lt, "3. BİRKAÇ GÜN BEKLET,", "HER GÜN TADINA BAK.", ACC, -1, 160)
            day = min(4, int(lt / .7) + 1); paste_c(img, pbottle(1, day / 4), PX + 160, 1250 + bob * .3)
            d = ImageDraw.Draw(img); d.rounded_rectangle((90, 900, 400, 1200), 24, fill=CREAM); d.rectangle((90, 900, 400, 970), fill=RED)
            ctext_ = f"{day}. GÜN"; f = B(80); d.text((245 - d.textlength(ctext_, font=f) / 2, 1030), ctext_, font=f, fill=INK)
            paste_c(img, shot(.3, t, TINT, .7), 245, 1450 + bob)
        else:
            steps(img, lt - 3.6, "ACILIK YETİNCE", "BİBERİ ÇIKAR.", ACC, 1, 200); k = 1 - ease((lt - 4.0) / 1.0)
            paste_c(img, pbottle(k, 1), PX, 1250 + bob * .3)
            if lt > 4.0: paste_c(img, rot(chili(.8), -60 + 40 * ease((lt - 4) / 1)), PX + 300 * ease((lt - 4) / 1), 800 - 200 * ease((lt - 4) / 1))
    elif sc == 4:
        if lt < 4.04:
            slide(img, 170, "UKRAYNA'DA VOTKA: HORİLKA", B(118), CREAM, lt, 0, -1); pop(img, 425, "BİBERLİSİ: PERTSİVKA", B(140), ACC, lt, 1.8, rot=-2, pulse=.02)
            paste_c(img, rot(FLG.resize((540, 360)), 4 * math.sin(t * 2)), PX - 170, 950 + bob); paste_c(img, rot(pbottle(1, 1, s=.8), 5 * math.sin(t * 2.4)), PX + 300, 1150 - bob)
            return punch(img, lt)
        if lt < 6.15:
            slide(img, 170, "BAZILARI İÇİNE", B(170), CREAM, lt, 4.04, -1); pop(img, 425, "BİRAZ BAL DA EKLER", B(140), ACC, lt, 4.3, rot=-2, pulse=.02)
            paste_c(img, rot(honey(1.5), -5 + 4 * math.sin(t * 2)), PX - 220, 1150 + bob); paste_c(img, rot(pbottle(1, 1), 5 * math.sin(t * 2.4)), PX + 230, 1150 - bob)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA ÖNCEDEN HAZIRLA,", B(108), CREAM, lt, 6.15, -1); pop(img, 425, "SOĞUK İKRAM ET", B(150), ACC, lt, 6.4, rot=-2, pulse=.02)
        if lt < 8.6:
            paste_c(img, freezer(t, 1.2, (pbottle(1, 1),), 1.0), PX, 1150 + bob * .4)
            return punch(img, lt)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1360, RW - 40, 1420), 20, fill=(70, 90, 140))
        paste_c(img, rot(pbottle(1, 1, s=.75), 4 * math.sin(t * 2)), PX, 940 + bob)
        for i in range(5):
            k = ease((lt - 8.8 - i * .3) / .4); paste_c(img, shot(.75 * k, t + i, TINT, .55), 130 + i * 205, 1290 + 40 * (1 - k) + 4 * math.sin(t * 5 + i))
        if lt > 10.6: pop(img, 1720, "KÜÇÜK KADEHLERDE", B(90), INK, lt, 10.6, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, shot(.75, t, TINT, .5))
    return punch(img, lt)


go(frame, SC, "reel73_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.3, .3, .5), ("dokme", 1, .1, 1.0, .35), ("plop", 2, 1.2, .3, .5),
   ("kapak", 2, 1.6, .3, .5), ("kadeh", 3, 2.2, .3, .4), ("kapak", 3, 3.9, .3, .4), ("kadeh", 4, .5, .3, .4), ("kapak", 4, 6.4, .3, .4),
   ("kadeh", 4, 9.0, .3, .4), ("serefe", 4, 10.6, .8, .5)], "muzik_yilbasi")
