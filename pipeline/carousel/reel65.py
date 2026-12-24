"""Reels 65 (24 Aralık 21:00, Kalabalığa Kokteyl): 'POLONYALILAR BİRAYA AHUDUDU ŞURUBU KATAR!' ('X ülkesi Y katar' kalıbı; piwo z sokiem)
Kaynak: coffeeandvanilla.com (?p=31779) Polish beer with raspberry syrup (soğuk bira bardağa, üstüne ahududu şurubu 'to taste', karıştırıcıyla
servis; yazın Polonya'da 'all pubs, beer gardens'; vişne şurubu da olur), tinnedtomatoes.com/2024/07/polish-raspberry-beer.html (önce bira, sonra
şurup, tadına göre), inyourpocket.com/krakow/hot-beer-3-polish-drinks-for-keeping-warm_71469f (kışın sıcak bira: ısıtılmış bira, ahududu
şurubu, karanfil, tarçın). Ölçü YOK, marka YOK. Ses r65 (atempo 1.037)."""
from reel_base import *
from bold import art_bottle
from reel_party import pint, BEER
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel65.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (110, 20, 40); DISC = (146, 34, 56); ACC = (255, 214, 90); RASP = (200, 30, 70); PINK = (236, 120, 110)
BB = down(art_bottle(BEER, glass=(150, 100, 40), label="BİRA", cap=(214, 180, 60), h=440))
SB = down(art_bottle(RASP, glass=(220, 190, 200), label="AHUDUDU ŞURUBU", cap=(200, 30, 70), h=420))
VB = down(art_bottle((140, 20, 40), glass=(200, 170, 180), label="VİŞNE ŞURUBU", cap=(120, 20, 30), h=420))


def berry(s=1.0):
    L = Image.new("RGBA", (120, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(12): x = 30 + (k % 4) * 20; y = 40 + (k // 4) * 24; d.ellipse((x - 14, y - 14 + (k % 2) * 4, x + 14, y + 14), fill=(214, 40, 80))
    for k in range(12): x = 30 + (k % 4) * 20; y = 40 + (k // 4) * 24; d.ellipse((x - 4, y - 6, x + 2, y), fill=(255, 140, 160))
    d.polygon([(60, 30), (40, 8), (60, 20), (80, 8)], fill=(80, 150, 60))
    return L.resize((int(120 * s), int(140 * s)), Image.LANCZOS)


BER = berry(.8); FL = floaters(65, 18, .45, .8)
SC = load_sc([(0, 3.16), (3.16, 5.85), (5.85, 7.94), (7.94, 10.4), (10.4, 25.6), (25.6, 34.74)])


def mix(level, foam, t, scale=1.2, col=PINK, syr=0.0):
    """reel_party.pint renk değişimli; syr: dipte şurup katmanı"""
    import reel_party as rp
    old = rp.BEER; rp.BEER = col; G = pint(level, foam, t, 1.0); rp.BEER = old
    if syr > .01:
        d = ImageDraw.Draw(G); w, h = G.size; d.rectangle((int(w * .26), int(h * (.9 - .14 * syr)), int(w * .74), int(h * .9)), fill=RASP + (210,))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def lerp(a, b, u): return tuple(int(x + (y - x) * max(0, min(1, u))) for x, y in zip(a, b))


def pot(t, s=1.0, items=0.0):
    L = Image.new("RGBA", (520, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(3):  # buhar
        x = 170 + k * 90; d.line([(x + 16 * math.sin(j / 3 + t * 5 + k), 150 - j * 10) for j in range(14)], fill=(255, 255, 255, 170), width=9)
    d.rounded_rectangle((60, 170, 460, 390), 40, fill=(150, 156, 170)); d.rectangle((40, 160, 480, 190), fill=(186, 192, 206))
    d.rectangle((0, 200, 60, 226), fill=(60, 60, 70)); d.rectangle((460, 200, 520, 226), fill=(60, 60, 70))
    d.ellipse((80, 150, 440, 200), fill=lerp(BEER, PINK, items))
    if items > .3:
        for k in range(5): x = 140 + k * 60; d.line((x, 170, x + 24, 160), fill=(100, 60, 30), width=8); d.ellipse((x + 20, 152, x + 34, 166), fill=(80, 40, 20))
    if items > .6: d.rounded_rectangle((300, 150, 420, 172), 8, fill=(170, 100, 50))
    for k in range(4): d.polygon([(150 + k * 70, 420), (170 + k * 70, 380 - 20 * abs(math.sin(t * 9 + k))), (190 + k * 70, 420)], fill=(255, 150, 40))
    return L.resize((int(520 * s), int(420 * s)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [BER]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(mix(.84, 1, t, 1.45), 2 * math.sin(t * 2.5)), PX, 1220 + bob)
        paste_c(img, rot(BB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(SB, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + bob)
        title(img, "POLONYALILAR BİRAYA", size=150); hook_box(img, 340, "AHUDUDU ŞURUBU!", t, size=170)
        if t > 1.6: pop(img, 1790, "ADI: PIWO Z SOKIEM", B(100), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SOĞUK BİRAYI", "UZUN BARDAĞA DÖK.", ACC, -1, 170); u = ease((lt - .2) / 2.0)
        paste_c(img, mix(.8 * u, u, t, 1.6, BEER), PX, 1280)
        bottle_pour(img, BB, (PX + 20, 800), lt, t_in=0, t_tilt=.15, t_back=2.1, t_out=2.5, stream=((PX, 1040), BEER))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE BİRAZ", "AHUDUDU ŞURUBU.", ACC, 1, 190); u = ease((lt - .3) / 1.4)
        paste_c(img, mix(.82, 1, t, 1.6, lerp(BEER, (238, 140, 90), u * .5), syr=u), PX, 1280)
        bottle_pour(img, SB, (PX + 20, 820), lt, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.9, stream=((PX, 1060), RASP))
    elif sc == 3:
        steps(img, lt, "3. BİR KEZ KARIŞTIR,", "HEMEN SERVİS ET.", ACC, -1, 180); u = ease((lt - .3) / 1.2)
        paste_c(img, mix(.84, 1, t, 1.6, lerp((238, 140, 90), PINK, u), syr=1 - u), PX, 1280)
        if lt < 1.8:
            a = lt * 7; x = PX + 70 * math.sin(a); d = ImageDraw.Draw(img); d.line((x, 760, x - 20, 1500), fill=CREAM, width=16); d.ellipse((x - 40, 720, x + 20, 790), fill=CREAM)
        elif lt > 1.9: pop(img, 1790, "ŞEREFE!", B(110), INK, lt, 1.9, box=ACC)
    elif sc == 4:
        if lt < 2.5:
            slide(img, 170, "POLONYA'DA YAZIN", B(150), CREAM, lt, 0, -1); pop(img, 425, "NEREDEYSE HER BARDA", B(130), ACC, lt, .3, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img); r = 140 + 10 * math.sin(t * 3); d.ellipse((PX - r, 820 - r, PX + r, 820 + r), fill=(255, 200, 60))
            for k in range(12): a = k * math.pi / 6 + t; d.line((PX + (r + 30) * math.cos(a), 820 + (r + 30) * math.sin(a), PX + (r + 80) * math.cos(a), 820 + (r + 80) * math.sin(a)), fill=(255, 200, 60), width=12)
            for i in range(4): k = ease((lt - .4 - i * .25) / .4); paste_c(img, mix(.84, 1, t + i, .8), 180 + i * 240, 1400 + 500 * (1 - k) + 6 * math.sin(t * 4 + i))
            return punch(img, lt)
        if lt < 8.5:
            slide(img, 170, "KIŞIN SICAK HÂLİ", B(160), CREAM, lt, 2.5, -1); pop(img, 425, "BİRA ISITILIR", B(150), ACC, lt, 2.8, rot=-2, pulse=.02)
            paste_c(img, pot(t, 1.5, ease((lt - 4.0) / 2.6)), PX, 1150 + bob * .4)
            for i, w in enumerate(("AHUDUDU ŞURUBU", "KARANFİL", "TARÇIN")):
                if lt > 4.0 + i * 1.0: label(img, PX, 1530 + i * 110, w, 70)
            return punch(img, lt)
        if lt < 10.9:
            slide(img, 170, "AHUDUDU YOKSA", B(160), CREAM, lt, 8.5, -1); pop(img, 425, "VİŞNE ŞURUBU DA OLUR", B(120), ACC, lt, 8.7, rot=-2, pulse=.02)
            paste_c(img, rot(VB, 8 * math.sin(t * 3)), PX - 230, 1150 + bob); paste_c(img, rot(mix(.84, 1, t, 1.1, (200, 70, 80)), -3 * math.sin(t * 3)), PX + 230, 1200 - bob)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA", B(160), CREAM, lt, 10.9, -1); pop(img, 425, "ŞURUBU MASAYA KOY", B(130), ACC, lt, 11.1, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1360, RW - 40, 1420), 20, fill=(120, 76, 40))
        paste_c(img, rot(SB, 4 * math.sin(t * 2)), PX, 880 + bob)
        cols = [BEER, (240, 150, 90), PINK, (226, 100, 100), (246, 180, 110)]
        for i in range(5):
            k = ease((lt - 11.4 - i * .3) / .4); paste_c(img, mix(.84, 1, t + i, .55, cols[i]), 130 + i * 205, 1250 + 40 * (1 - k) + 4 * math.sin(t * 5 + i))
        if lt > 12.6: pop(img, 1720, "HERKES TADINA GÖRE EKLESİN", B(80), INK, lt, 12.6, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, mix(.84, 1, t, .42))
    return punch(img, lt)


go(frame, SC, "reel65_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5), ("kopuk_dokme", 1, .3, 2.0, .65), ("dokme", 2, .4, 1.3, .5),
   ("kapak", 3, .1, .3, .4), ("serefe", 3, 1.9, .8, .5), ("kadeh", 4, .3, .3, .4), ("fokur", 4, 2.8, 3.0, .45), ("plop", 4, 4.0, .3, .5), ("plop", 4, 5.0, .3, .5),
   ("kadeh", 4, 12.0, .4, .4)], "muzik_yilbasi")
