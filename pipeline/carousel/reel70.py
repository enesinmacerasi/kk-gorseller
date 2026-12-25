"""Reels 70 (25 Aralık 21:00, Kalabalığa Kokteyl): 'ALMANLAR BİRAYA KOLA KATAR!' ('X ülkesi Y katar' kalıbı; Enes 25 Aralık: tutan konsepte dön,
evde herkeste olan iki şey. Kir Reels'i (68) frenk üzümü likörü Türkiye'de zor bulunduğu için çıkarıldı.)
Kaynak: thetakeout.com/1642841/germany-beer-mix-coke-combo (Almanlar 1950'lerden beri bira ile kolayı karıştırır; şişede hazır karışım gençler
arasında popüler; adları Diesel, Krefelder vb.), chowhound.com/1831036/coca-cola-soda-beer-drink-combo (Kolabier; Almanya'da yaygın, şişede hazırı
satılır, Belçika gibi komşu ülkelerde de), matadornetwork.com/nights/the-lowdown-on-german-beer-mixes (musluktan bira + kola). Ölçü YOK, marka YOK
('Diesel' adı giyim markasıyla çakıştığı için kullanılmadı). Ses r70."""
from reel_base import *
from bold import art_bottle
from reel_party import pint, BEER
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel70.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (40, 30, 24); DISC = (66, 48, 34); ACC = (255, 206, 90); COLA = (70, 30, 18); MIX = (140, 74, 30); RED = (214, 34, 44)
BB = down(art_bottle(BEER, glass=(150, 100, 40), label="BİRA", cap=(214, 180, 60), h=440))
KB = down(art_bottle(MIX, glass=(150, 100, 60), label="KOLA BİRA", cap=RED, h=360))
CB = down(art_bottle(COLA, glass=(90, 50, 40), label="KOLA", cap=RED, h=440))


def flag(s=1.0):
    L = Image.new("RGBA", (180, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, c in enumerate(((20, 20, 20), (214, 34, 44), (255, 206, 0))): d.rectangle((0, i * 40, 180, i * 40 + 40), fill=c)
    return L.resize((int(180 * s), int(120 * s)), Image.LANCZOS)


FLG = flag(.6); FL = floaters(70, 14, .5, .8)
SC = load_sc([(0, 2.05), (2.05, 4.43), (4.43, 6.25), (6.25, 8.91), (8.91, 24.43), (24.43, 33.59)])


def lerp(a, b, u): return tuple(int(x + (y - x) * max(0, min(1, u))) for x, y in zip(a, b))


def mix(level, foam, t, scale=1.2, col=MIX, top=0.0):
    """reel_party.pint renk değişimli; top: üstte koyu kola katmanı"""
    import reel_party as rp
    old = rp.BEER; rp.BEER = col; G = pint(level, foam, t, 1.0); rp.BEER = old
    if top > .01:
        d = ImageDraw.Draw(G); w, h = G.size; y = h * .95 - (h * .86) * level
        d.rectangle((int(w * .2), int(y + 6), int(w * .8), int(y + 6 + 120 * top)), fill=COLA + (200,))
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [FLG]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(mix(.84, .8, t, 1.45), 2 * math.sin(t * 2.5)), PX, 1220 + bob)
        paste_c(img, rot(BB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(CB, -14 - 6 * math.sin(t * 3)), PX + 380, 1150 + bob)
        title(img, "ALMANLAR BİRAYA", size=170); hook_box(img, 340, "KOLA KATAR!", t, size=200)
        if t > 1.3: pop(img, 1790, "ADI: KOLABIER", B(110), INK, t, 1.3, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. UZUN BARDAĞA", "SOĞUK BİRA DÖK.", ACC, -1, 190); u = ease((lt - .2) / 1.8)
        paste_c(img, mix(.5 * u, u * .6, t, 1.6, BEER), PX, 1280)
        bottle_pour(img, BB, (PX + 20, 800), lt, t_in=0, t_tilt=.15, t_back=1.9, t_out=2.3, stream=((PX, 1040), BEER))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "SOĞUK KOLA EKLE.", ACC, 1, 190); u = ease((lt - .2) / 1.4)
        paste_c(img, mix(.5 + .34 * u, .6, t, 1.6, BEER, top=u), PX, 1280)
        bottle_pour(img, CB, (PX + 20, 800), lt, t_in=0, t_tilt=.15, t_back=1.5, t_out=1.8, stream=((PX, 1020), COLA))
    elif sc == 3:
        steps(img, lt, "3. HAFİFÇE KARIŞTIR,", "HEMEN SERVİS ET.", ACC, -1, 180); u = ease((lt - .2) / 1.2)
        paste_c(img, mix(.84, .7, t, 1.6, lerp(BEER, MIX, u), top=1 - u), PX, 1280)
        if lt < 1.6:
            a = lt * 7; x = PX + 70 * math.sin(a); d = ImageDraw.Draw(img); d.line((x, 760, x - 20, 1500), fill=CREAM, width=16); d.ellipse((x - 40, 720, x + 20, 790), fill=CREAM)
        else: pop(img, 1790, "ŞEREFE!", B(110), INK, lt, 1.6, box=ACC)
    elif sc == 4:
        if lt < 3.18:
            slide(img, 170, "ALMANYA'DA ADI", B(160), CREAM, lt, 0, -1); pop(img, 425, "KOLABIER: KOLA BİRA", B(130), ACC, lt, .3, rot=-2, pulse=.02)
            paste_c(img, rot(FLG.resize((540, 360)), 4 * math.sin(t * 2)), PX, 900 + bob); paste_c(img, mix(.84, .7, t, 1.1), PX, 1420)
            return punch(img, lt)
        if lt < 7.41:
            slide(img, 170, "1950'LERDEN BERİ", B(160), CREAM, lt, 3.18, -1); pop(img, 425, "İÇİLİR", B(170), ACC, lt, 3.5, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img); d.rounded_rectangle((60, 1430, RW - 60, 1490), 20, fill=(150, 110, 70))
            for i in range(4):
                k = ease((lt - 4.3 - i * .25) / .4)
                paste_c(img, KB, 220 + i * 210, 1250 + 60 * (1 - k) + 5 * math.sin(t * 4 + i))
            if lt > 5.0: pop(img, 1720, "MARKETTE ŞİŞEDE HAZIRI VAR", B(84), INK, lt, 5.0, box=CREAM)
            return punch(img, lt)
        if lt < 9.74:
            slide(img, 170, "BELÇİKA GİBİ", B(170), CREAM, lt, 7.41, -1); pop(img, 425, "KOMŞULARDA DA YAYGIN", B(120), ACC, lt, 7.7, rot=-2, pulse=.02)
            paste_c(img, rot(mix(.84, .7, t, 1.0), -6), PX - 200, 1200 + bob); paste_c(img, rot(mix(.84, .7, t + 1, 1.0), 6), PX + 200, 1200 - bob)
            if lt > 8.4: pop(img, 1720, "ŞEREFE! PROST!", B(100), INK, lt, 8.4, box=CREAM)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA", B(170), CREAM, lt, 9.74, -1); pop(img, 425, "BİRA VE KOLA MASADA", B(130), ACC, lt, 10.0, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1360, RW - 40, 1420), 20, fill=(120, 76, 40))
        paste_c(img, rot(BB, 4 * math.sin(t * 2)), PX - 150, 880 + bob); paste_c(img, rot(CB, -4 * math.sin(t * 2)), PX + 150, 880 - bob)
        cols = [BEER, (200, 120, 40), MIX, (110, 54, 24), (176, 100, 36)]
        for i in range(5):
            k = ease((lt - 10.3 - i * .3) / .4); paste_c(img, mix(.84, .7, t + i, .55, cols[i]), 130 + i * 205, 1250 + 40 * (1 - k) + 4 * math.sin(t * 5 + i))
        if lt > 11.6: pop(img, 1720, "HERKES TADINA GÖRE KARIŞTIRSIN", B(76), INK, lt, 11.6, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, mix(.84, .7, t, .42))
    return punch(img, lt)


go(frame, SC, "reel70_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.3, .3, .5), ("kopuk_dokme", 1, .3, 1.8, .65), ("dokme", 2, .3, 1.3, .5),
   ("kadeh", 3, .1, .3, .4), ("serefe", 3, 1.6, .8, .5), ("kadeh", 4, .3, .3, .4), ("plop", 4, 4.3, .3, .5), ("plop", 4, 4.8, .3, .5),
   ("serefe", 4, 8.4, .8, .4), ("kadeh", 4, 10.5, .4, .4)], "muzik_yilbasi")
