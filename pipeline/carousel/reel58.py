"""Reels 58 (22 Aralık 18:30, e-kitaplar %20, barmen notu): 'AÇIK KALAN ŞARABI ATMA! BUZDOLABINDA GÜNLERCE DAYANIR.'
Kaynak: winefolly.com/tutorial/storing-open-red-wine (her dökümden sonra mantarı tak; dik sakla; oksijen şarabı sirkeye çevirir,
soğuk oksidasyonu yavaşlatır, kırmızıya da buzdolabı; ~3-5 gün), decanter.com/learn/advice/putting-wine-fridge-ask-decanter-296127
(beyaz/roze 2-3 gün buzdolabında, köpüklü ~2-3 gün köpüklü kapağıyla; kırmızı 3-5 gün; dolgun kırmızıyı içmeden ılınmaya bırak).
Ölçü YOK, marka YOK. Ses r58."""
from reel_base import *
from bold import art_bottle
from reel_bar import xmark, check
from reel_party import wglass
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel58.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (70, 20, 40); DISC = (104, 36, 60); ACC = (255, 196, 120); WINE = (150, 20, 50); ICEB = (196, 222, 236)
RB = down(art_bottle(WINE, glass=(40, 60, 40), label="KIRMIZI", cap=(120, 30, 40), h=520))
RBs = down(art_bottle(WINE, glass=(40, 60, 40), label="KIRMIZI", cap=(120, 30, 40), h=300))
WBs = down(art_bottle((240, 222, 140), glass=(150, 170, 90), label="BEYAZ", cap=(230, 210, 150), h=300))
FL = floaters(58, 12, .35, .6)


def grape(r=60):
    L = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, (x, y) in enumerate([(1, 1), (2, 1), (3, 1), (1.5, 2), (2.5, 2), (2, 3)]):
        d.ellipse((x * r - r * .55, y * r - r * .55, x * r + r * .55, y * r + r * .55), fill=(120, 40, 90) if i % 2 else (150, 60, 110))
    d.line((2 * r, 0, 2 * r, r * .5), fill=(90, 120, 50), width=8)
    return L


GR = grape(40)


def cork(s=1.0):
    L = Image.new("RGBA", (90, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rounded_rectangle((8, 0, 82, 150), 14, fill=(206, 160, 100))
    for k in range(6): d.ellipse((20 + k * 9 % 50, 20 + k * 21, 28 + k * 9 % 50, 28 + k * 21), fill=(170, 120, 70))
    return L.resize((int(90 * s), int(150 * s)), Image.LANCZOS)


def bin_(s=1.0):
    L = Image.new("RGBA", (300, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(30, 70), (270, 70), (240, 350), (60, 350)], fill=(120, 126, 140)); d.rounded_rectangle((10, 40, 290, 80), 12, fill=(150, 156, 170)); d.rounded_rectangle((120, 10, 180, 46), 10, fill=(150, 156, 170))
    for x in (100, 150, 200): d.line((x, 110, x - (x - 150) * .2, 320), fill=(96, 100, 114), width=10)
    return L.resize((int(300 * s), int(360 * s)), Image.LANCZOS)


def fridge(t, door=0.0, bottles=(), s=1.0):
    """dik buzdolabı; door 0 kapalı, 1 açık (kapak sola açılır), içte dik şişeler"""
    L = Image.new("RGBA", (560, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((60, 20, 540, 880), 40, fill=(226, 232, 238)); d.rounded_rectangle((90, 50, 510, 850), 24, fill=(150, 196, 220))
    for y in (200, 520): d.rectangle((90, y, 510, y + 14), fill=(236, 244, 250))
    for i, b in enumerate(bottles): L.alpha_composite(b, (int(200 + i * 150 - b.width / 2), int(845 - b.height)))
    d = ImageDraw.Draw(L); rr = random.Random(int(t * 3))
    for _ in range(10):
        x, y = rr.uniform(100, 500), rr.uniform(360, 840); r = rr.uniform(5, 9)
        for a in range(3): an = a * math.pi / 3; d.line((x - r * math.cos(an), y - r * math.sin(an), x + r * math.cos(an), y + r * math.sin(an)), fill=(255, 255, 255), width=3)
    if door < .99:  # kapak: genişliği açıldıkça daralır
        w = 480 * (1 - door); d.rounded_rectangle((60, 20, 60 + max(20, w), 880), 40, fill=(240, 244, 248), outline=(200, 206, 214), width=6)
        if w > 120: d.rounded_rectangle((60 + w - 70, 300, 60 + w - 46, 520), 10, fill=(170, 176, 188))
    return L.resize((int(560 * s), int(900 * s)), Image.LANCZOS)


SC = load_sc([(0, 3.7), (3.7, 6.0), (6.0, 9.06), (9.06, 12.69), (12.69, 24.25), (24.25, 32.31)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GR]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(bin_(1.0), 4 * math.sin(t * 4)), PX + 250, 1350 + bob); paste_c(img, rot(RB, -30 + 10 * math.sin(t * 3)), PX - 170, 1180 + bob)
        d = ImageDraw.Draw(img)
        if t > .7: xmark(d, PX + 250, 1350, 170 * ease((t - .7) / .25))
        title(img, "AÇIK KALAN ŞARABI", size=170); hook_box(img, 340, "ATMA!", t, size=230)
        if t > 1.8: pop(img, 1760, "BUZDOLABINDA GÜNLERCE DAYANIR.", B(96), INK, t, 1.8, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. MANTARINI YA DA KAPAĞINI", "SIKICA KAPAT.", ACC, -1, 220)
        paste_c(img, rot(RB, 5 * math.sin(t * 3)), PX, 1250 + bob * 1.5); k = ease((lt - .3) / .8)
        paste_c(img, rot(cork(1.3), 12 * (1 - k) + (4 * math.sin(lt * 30) if .8 < lt < 1.3 else 0)), PX, 700 + 160 * k)
        if lt > 1.3: check(ImageDraw.Draw(img), PX + 260, 900, 80)
    elif sc == 2:
        steps(img, lt, "2. KIRMIZI DA OLSA", "BUZDOLABINA KOY.", ACC, 1, 210)
        door = ease(lt / .4) - ease((lt - 2.6) / .35); inside = (RBs, WBs) if lt > 1.2 else (WBs,)
        paste_c(img, rot(fridge(t, door, inside, 1.15), 2.5 * math.sin(t * 3)), PX, 1220 + bob * 1.5)
        if lt < 1.3: k = ease(lt / 1.1); paste_c(img, rot(RBs, 20 * (1 - k)), PX + 380 - 260 * k, 1100 - 260 * k)
        if lt > 1.4: pop(img, 1780, "ŞİŞE DİK DURSUN", B(100), INK, lt, 1.4, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. İÇMEDEN BİRAZ ÖNCE", "ÇIKAR, ILINSIN.", ACC, -1, 220)
        u = ease((lt - 1.0) / 1.8); paste_c(img, rot(wglass(.55 * u, t, 1.3, col=WINE), 3 * math.sin(t * 3)), PX - 120, 1330 + bob)
        bottle_pour(img, RB, (PX + 80, 860), lt - .6, t_in=0, t_tilt=.2, t_back=2.2, t_out=2.6, stream=((PX - 100, 1120), WINE))
        d = ImageDraw.Draw(img); x0 = PX + 330; d.rounded_rectangle((x0 - 26, 950, x0 + 26, 1450), 26, fill=CREAM); d.ellipse((x0 - 50, 1420, x0 + 50, 1520), fill=(214, 34, 44))
        h = 120 + 200 * ease(lt / 3.0); d.rounded_rectangle((x0 - 12, 1440 - h, x0 + 12, 1450), 12, fill=(214, 34, 44))
    elif sc == 4:
        if lt < 5.4:
            slide(img, 170, "NEDEN?", B(170), CREAM, lt, 0, -1); pop(img, 425, "OKSİJEN SİRKEYE ÇEVİRİR", B(120), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(RB, 5 * math.sin(t * 3)), PX, 1150 + bob * 1.5); d = ImageDraw.Draw(img)
            for k in range(7):  # O2 kabarcıkları şişe ağzına süzülür
                u = ((lt * .5 + k / 7) % 1); x = PX + (1 - u) * (420 if k % 2 else -420) + 30 * math.sin(t * 3 + k); y = 700 + (1 - u) * 600
                r = 46; d.ellipse((x - r, y - r, x + r, y + r), fill=(170, 210, 236)); f = B(48); d.text((x - d.textlength("O2", font=f) / 2, y - 26), "O2", font=f, fill=INK)
            if lt > 2.6: pop(img, 1640, "SOĞUK BUNU YAVAŞLATIR", B(104), INK, lt, 2.6, box=ICEB)
            return punch(img, lt)
        slide(img, 170, "NE KADAR DAYANIR?", B(150), CREAM, lt, 5.4, -1)
        paste_c(img, rot(fridge(t, 1.0, (RBs, WBs), .95), 2.5 * math.sin(t * 3)), PX, 1060 + bob * 1.5)
        panel(img, lt, 1560, 1860, BG, 6.0)
        if lt > 6.3: pop(img, 1620, "KIRMIZI: 3-5 GÜN", B(110), ACC, lt, 6.3)
        if lt > 7.6: pop(img, 1760, "BEYAZ VE KÖPÜKLÜ: 2-3 GÜN", B(96), CREAM, lt, 7.6)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, wglass(.55, t, .42, col=WINE))
    return punch(img, lt)


go(frame, SC, "reel58_frames", OUT, ONLY, [("pop", 0, .7, .2, .5), ("pop", 0, 1.8, .3, .5), ("plop", 1, 1.0, .2, .6), ("kapak", 2, .1, .4, .5), ("kapak", 2, 2.3, .4, .5),
   ("dokme", 3, .9, 1.6, .55), ("kadeh", 4, .5, .3, .4), ("pop", 4, 2.6, .2, .4), ("kadeh", 4, 6.3, .3, .4), ("pop", 4, 7.6, .2, .4)])
