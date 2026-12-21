"""Reels 55 (21 Aralık 15:30, e-kitaplar %20; Cuba Libre yerine, Enes beğenmedi): 'SICAK ÇİKOLATAYA KREMA LİKÖRÜ EKLE!' (v2, 21 Aralık: Enes, marka adı yasak; Baileys -> krema likörü)
Kaynak: baileys.com/en-us/recipes/baileys-hot-chocolate (sıcak çikolatayı kupaya dök, sonra Baileys ekle; krema, marshmallow),
baileys.com how-to-make-the-perfect-hot-chocolate-with-baileys (sütü ısıt, kakao/çikolatayı çırp, kupaya dök, Baileys ekle, karıştır),
acouplecooks.com/baileys-hot-chocolate (kaynatma; Baileys en son). Ölçü YOK. Ses r55b."""
from reel_base import *
from bold import art_bottle
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel55.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (58, 34, 26); DISC = (86, 52, 38); ACC = (255, 206, 120)
MILK = (246, 240, 226); CHOC = (110, 62, 36); BAI = (214, 180, 140)
BOT = down(art_bottle(BAI, glass=(60, 40, 30), label="KREMA LİKÖRÜ", cap=(30, 24, 20), h=460))
SC = load_sc([(0, 4), (4, 6), (6, 9.3), (9.3, 13.4), (13.4, 15.8), (15.8, 26.5), (26.5, 34.4)])


def mug(level=0.0, col=CHOC, t=0.0, scale=1.0, top=0, swirl=0.0):
    """kupa; top: 0 yok, 1 krema, 2 marşmelov"""
    L = Image.new("RGBA", (520, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((330, 190, 470, 380), 60, outline=(200, 60, 60), width=34)
    d.rounded_rectangle((60, 130, 380, 490), 46, fill=(214, 60, 60)); d.ellipse((60, 100, 380, 160), fill=(170, 40, 44))
    if level > .01:
        d.ellipse((76, 108, 364, 152), fill=col)
        if swirl > 0:
            for k in range(3): d.arc((120 + k * 30, 112 + k * 6, 320 - k * 30, 148 - k * 6), int(t * 300 + k * 90) % 360, int(t * 300 + k * 90 + 200) % 360, fill=BAI, width=6)
    if top == 1:
        for i, (x, y, r) in enumerate(((150, 112, 52), (220, 96, 62), (290, 112, 52), (220, 70, 42))): d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=(255, 250, 240))
    if top == 2:
        for i, (x, y) in enumerate(((140, 118), (210, 104), (280, 120), (175, 92), (250, 90))): d.rounded_rectangle((x - 30, y - 22, x + 30, y + 22), 12, fill=(255, 246, 250), outline=(236, 214, 220), width=3)
    d.rectangle((90, 200, 110, 420), fill=(236, 110, 104))
    if level > .3:
        for k in range(3):
            ph = (t * .8 + k * .33) % 1; S_ = Image.new("RGBA", L.size, (0, 0, 0, 0)); ImageDraw.Draw(S_).line([(150 + k * 70 + 16 * math.sin(ph * 8 + j * .6 + k), 80 - ph * 70 - j * 7) for j in range(9)], fill=(255, 245, 240, int(170 * (1 - ph))), width=10, joint="curve"); L.alpha_composite(S_)
    return L.resize((int(520 * scale), int(520 * scale)), Image.LANCZOS)


def pan(level, col, t, flame=True, whisk=0.0):
    L = Image.new("RGBA", (820, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if flame:
        for k, fx in enumerate((300, 410, 520)):
            hh = 60 + 12 * math.sin(t * 14 + k); d.polygon([(fx - 24, 600), (fx, 600 - hh), (fx + 24, 600)], fill=(60, 120, 250)); d.polygon([(fx - 11, 600), (fx, 600 - hh * .55), (fx + 11, 600)], fill=(160, 210, 255))
    d.rounded_rectangle((640, 250, 810, 290), 18, fill=(50, 40, 36)); d.rounded_rectangle((120, 240, 660, 520), 40, fill=(160, 162, 172)); d.ellipse((120, 200, 660, 280), fill=(120, 122, 132))
    if level > .02: d.ellipse((136, 210, 644, 270), fill=col)
    if whisk > 0:
        a = math.sin(t * 16) * 50; W = Image.new("RGBA", (200, 520), (0, 0, 0, 0)); wd = ImageDraw.Draw(W)
        wd.rounded_rectangle((86, 0, 114, 200), 12, fill=(50, 40, 36))
        for k in range(4): wd.ellipse((100 - 18 - k * 14, 190, 100 + 18 + k * 14, 500), outline=(210, 214, 222), width=5)
        L.alpha_composite(W.rotate(10 * math.sin(t * 16), expand=True, resample=Image.BICUBIC), (int(300 + a), -150))
    return L


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, floaters(55, 0), []); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    rr = random.Random(55)
    for i in range(40):
        x = rr.uniform(0, RW); y = (rr.uniform(0, RH) + t * rr.uniform(60, 140)) % RH
        if y > 640: r = rr.uniform(3, 7); d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 226, 214))
    if sc == 0:
        paste_c(img, rot(mug(1, CHOC, t, 1.45, 1, 1), 2 * math.sin(t * 2.5)), PX + 60, 1180 + bob); paste_c(img, rot(BOT, 12 + 6 * math.sin(t * 3)), PX - 330, 1180 - bob)
        title(img, "SICAK ÇİKOLATAYA"); hook_box(img, 350, "BİRAZ KREMA LİKÖRÜ EKLE!", t, size=108); slide(img, 1720, "KIŞ AKŞAMINA TATLI BİR İÇKİ.", B(110), INK, t, .05, 1, box=ACC); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SÜTÜ TENCEREDE", "KISIK ATEŞTE ISIT.", ACC, -1, 180); paste_c(img, pan(ease(lt / .8), MILK, t), PX, 1180, shadow=False)
        if lt < .9: k = ease(lt / .5); ImageDraw.Draw(img).line([(PX + 20, 700), (PX, 1000)], fill=MILK, width=int(30 * (1 - ease((lt - .6) / .3))))
    elif sc == 2:
        steps(img, lt, "2. KAKAOYU EKLE,", "ERİYENE KADAR ÇIRP.", ACC, 1, 180); u = ease((lt - .6) / 2.2)
        paste_c(img, pan(1, tuple(int(a + (b - a) * u) for a, b in zip(MILK, CHOC)), t, whisk=1 if lt > .6 else 0), PX, 1180, shadow=False)
        if lt < .7:
            rr2 = random.Random(1); dd = ImageDraw.Draw(img)
            for _ in range(40): x = PX - 80 + rr2.uniform(0, 160); y = 700 + ((lt * 2 + rr2.random()) % 1) * 340; dd.ellipse((x - 6, y - 6, x + 6, y + 6), fill=CHOC)
    elif sc == 3:
        steps(img, lt, "3. KUPAYA DÖK,", "LİKÖR EN SON.", ACC, -1, 200); u = ease(lt / 1.2)
        paste_c(img, mug(u, CHOC, t, 1.5, 0, ease((lt - 2.2) / .5)), PX, 1250 + bob * .3)
        if lt < 1.2: ImageDraw.Draw(img).line([(PX + 40, 760), (PX - 20, 1050)], fill=CHOC, width=26)
        bottle_pour(img, BOT, (PX + 20, 800), lt - 1.4, t_in=0, t_tilt=.2, t_back=1.1, t_out=1.3, stream=((PX, 1010), BAI))
        if lt > 2.6: pop(img, 1770, "KAŞIKLA KARIŞTIR", B(90), INK, lt, 2.6, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. ÜSTÜNE KREMA YA DA", "MARŞMELOV.", ACC, 1, 200); top = 1 if lt < 1.2 else 2
        paste_c(img, mug(1, CHOC, t, 1.5, top, 1), PX, 1250 + bob * .3)
        k = (lt % 1.2) / 1.2
        if k < .4: paste_c(img, Image.new("RGBA", (90, 70), (255, 246, 250, 255)), PX + 40 * math.sin(lt * 4), 700 + 400 * (k / .4) ** 2, shadow=False)
    elif sc == 5:
        slide(img, 170, "NEDEN KREMA LİKÖRÜ?", B(160), CREAM, lt, 0, -1); pop(img, 425, "KREMALI, YUMUŞAK BİR TAT.", B(110), ACC, lt, .35, pulse=.02)
        paste_c(img, rot(BOT, -6 + 4 * math.sin(t * 3)), PX - 240, 880 + bob); paste_c(img, mug(1, CHOC, t, 1.0, 1, 1), PX + 200, 920 - bob)
        label(img, PX - 240, 1150, "KREMA + VİSKİ"); label(img, PX + 200, 1150, "SICAK ÇİKOLATA"); panel(img, lt, 1270, 1700, BG)
        fade_lines(img, 1310, ["Krema liköründe krema ve viski var.", "Çikolatayla kremalı bir tat çıkar.", "Tarifi de hep böyle:", "önce çikolata, sonra likör."], lt, 1.6, step=2.0, size=56, gap=86)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, mug(1, CHOC, t, .34, 1))
    return punch(img, lt)


go(frame, SC, "reel55_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("dokme", 1, .1, .8, .5), ("fokur", 1, .9, 1.2, .4), ("pop", 2, .3, .2, .4), ("dokme", 3, .1, 1.1, .6), ("dokme", 3, 1.7, .8, .5), ("kadeh", 3, 2.6, .3, .4), ("plop", 4, 1.3, .3, .5), ("serefe", 5, 1.0, .8, .4)], "muzik_kis")
