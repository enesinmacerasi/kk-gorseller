"""Reels 52 (21 Aralık 15:30, e-kitaplar %20): 'ROM KOLAYA LİME SIK! ADI CUBA LIBRE OLUR.'
Kaynak: en.wikipedia.org/wiki/Rum_and_Coke (lime geleneksel; 'rum and Coke'tan ayıran lime; köken kesin değil, Ağustos 1900 Havana,
Amerikalı askerler), diffordsguide.com/cocktails/recipe/495/cuba-libre (Captain Russell, 'Por Cuba libre!' kadeh kaldırma; Baker 1939:
sıkılan lime kabuğu bardağa, yağı bardağa geçsin). Köken kesin değil -> 'rivayete göre'. Ölçü YOK. Ses r52 (atempo 1.063)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice
from reel_party import cut_scene, squeeze_scene, half, LIME
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel52.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (120, 22, 30); DISC = (156, 38, 44); ACC = (255, 210, 80)
COLA = (74, 30, 18); RUM = (236, 220, 190); CLEAR = (226, 236, 240)
ROM = down(art_bottle(RUM, glass=(220, 210, 180), label="ROM", cap=(40, 40, 44), h=440))
KOLA = down(art_bottle(COLA, glass=(90, 50, 34), label="KOLA", cap=(214, 34, 44), h=460))
SHELL = half(LIME, 80).resize((150, 150)); FL = floaters(52, 14, .4, .7)
SC = load_sc([(0, 3.16), (3.16, 5.75), (5.75, 9.64), (9.64, 12.27), (12.27, 26.55), (26.55, 34.37)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, col=COLA, shell=False):
    G = glass(level, col, n, t, scale=1.0, tall=True); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0)); L.alpha_composite(G, (40, 100))
    if shell: L.alpha_composite(rot(SHELL, 160 + 6 * math.sin(t * 2)), (190, int(500 + 6 * math.sin(t * 3))))
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def flag(t, w=520):
    """dalgalanan Küba bayrağı: 5 şerit, kırmızı üçgen, beyaz yıldız"""
    h = int(w * .5); F = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(F)
    for i in range(5): d.rectangle((0, i * h / 5, w, (i + 1) * h / 5), fill=(0, 42, 143) if i % 2 == 0 else (255, 255, 255))
    d.polygon([(0, 0), (w * .43, h / 2), (0, h)], fill=(207, 20, 43)); cx, cy, r = w * .15, h / 2, h * .17
    d.polygon([(cx + r * (1 if k % 2 == 0 else .4) * math.cos(-math.pi / 2 + k * math.pi / 5), cy + r * (1 if k % 2 == 0 else .4) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)], fill=(255, 255, 255))
    W = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    for x in range(0, w, 4): W.alpha_composite(F.crop((x, 0, x + 4, h)), (x, int(30 + 18 * math.sin(x / 70 - t * 5) * x / w)))
    P = Image.new("RGBA", (w + 30, h + 420), (0, 0, 0, 0)); ImageDraw.Draw(P).rectangle((0, 10, 16, h + 420), fill=(120, 80, 50)); P.alpha_composite(W, (16, 0))
    return P


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [SHELL]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(tall(.8, 5, t, 1.35, shell=True), 2 * math.sin(t * 2.5)), PX, 1220 + bob)
        paste_c(img, rot(ROM, 14 + 6 * math.sin(t * 3)), PX - 370, 1150 - bob); paste_c(img, rot(KOLA, -14 - 6 * math.sin(t * 3)), PX + 370, 1150 + bob)
        title(img, "ROM KOLAYA"); hook_box(img, 350, "LIME SIK!", t, size=230)
        slide(img, 1715, "ADI CUBA LIBRE OLUR.", B(140), INK, t, .6, 1, box=ACC); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. UZUN BARDAĞI AĞZINA", "KADAR BUZLA DOLDUR.", ACC, -1, 170)
        n = min(6, int(lt / .32)); paste_c(img, tall(0, n, t, 1.45), PX, 1260 + bob * .3)
        if n < 6: u = (lt % .32) / .32; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 620 + 560 * u * u, 62, lt * 7)
    elif sc == 2:
        steps(img, lt, "2. LIME'I KES, SUYUNU SIK,", "KABUĞUNU DA AT.", ACC, 1, 190)
        if lt < 1.1: cut_scene(img, lt, PX, 1180, LIME, paste_c, t_cut=.35)
        else:
            paste_c(img, tall(.12 * ease((lt - 1.4) / 1.2), 6, t, 1.45, (200, 226, 120), shell=lt > 3.05), PX, 1300 + bob * .3)
            if lt < 2.75: squeeze_scene(img, lt - 1.1, PX + 10, 650, LIME, paste_c, target_y=1250)
            elif lt < 3.05: u = (lt - 2.75) / .3; paste_c(img, rot(SHELL, 180 + 300 * u), PX - 20, 700 + 500 * u * u, shadow=False)
            if lt > 2.6: pop(img, 1800, "KABUK DA BARDAĞA", B(90), INK, lt, 2.6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ROMU DÖK, ÜSTÜNE", "BUZ GİBİ KOLA EKLE.", ACC, -1, 180)
        u = ease((lt - 1.1) / 1.3); c = tuple(int(a + (b - a) * min(1, u * 1.5)) for a, b in zip(RUM, COLA))
        paste_c(img, tall(.12 + .2 * ease((lt - .2) / .7) + .48 * u, 6, t, 1.45, c, shell=True), PX, 1300 + bob * .3)
        if lt < 1.1: bottle_pour(img, ROM, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=.8, t_out=1.0, stream=((PX - 10, 1100), CLEAR))
        else: bottle_pour(img, KOLA, (PX + 10, 800), lt - 1.0, t_in=0, t_tilt=.15, t_back=1.3, t_out=1.55, stream=((PX - 10, 1060), COLA))
    elif sc == 4:
        if lt < 4.0:
            slide(img, 170, "KABUKTAKİ YAĞ", B(160), CREAM, lt, 0, -1); pop(img, 425, "FERAH BİR KOKU VERİR!", B(130), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(tall(.8, 6, t, 1.5, shell=True), 3 * math.sin(t * 3)), PX, 1250 + bob); d = ImageDraw.Draw(img)
            for i in range(5):  # koku dalgaları
                p = (lt * .7 + i / 5) % 1; x = PX - 160 + i * 80 + 30 * math.sin(t * 3 + i); y = 820 - 260 * p
                d.arc((x - 40, y - 30, x + 40, y + 30), 200, 340, fill=(220, 240, 160, int(255 * (1 - p))), width=10)
            return punch(img, lt)
        slide(img, 170, "HAVANA, 1900", B(170), CREAM, lt, 4.0, -1); pop(img, 425, "¡POR CUBA LIBRE!" if lt > 9.6 else "RİVAYETE GÖRE...", B(140), ACC, lt, 4.2 if lt < 9.6 else 9.6, rot=-2, pulse=.02)
        paste_c(img, flag(t, 560), PX - 140, 900 + 8 * math.sin(t * 2), shadow=False)
        k = ease((lt - 9.6) / .4)  # kadehler kalkar, tokuşur
        for s, x0 in ((-1, PX - 300), (1, PX + 300)):
            paste_c(img, rot(tall(.8, 4, t + s, .62, shell=True), s * -18 * k), x0 - s * 150 * k, 1040 - 100 * k)
        panel(img, lt, 1340, 1740, BG, 5.0)
        fade_lines(img, 1385, ["Bir Amerikalı yüzbaşı romunu", "kola ve lime ile istemiş.", "Kadehler kalkmış: Özgür Küba için!", "İspanyolcası: Cuba Libre."], lt, 5.2, step=2.4, size=58, gap=86)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, tall(.8, 6, t, .36, shell=True))
    return punch(img, lt)


go(frame, SC, "reel52_frames", OUT, ONLY, [("buz", 0, .2, .4, .5), ("kapak", 0, .6, .3, .4)] + [("buz", 1, .1 + k * .32, .25, .5) for k in range(6)]
   + [("pop", 2, .45, .2, .5), ("plop", 2, 3.0, .25, .55), ("dokme", 3, .2, .8, .6), ("kopuk_dokme", 3, 1.15, 1.3, .6), ("kadeh", 4, .4, .3, .4), ("serefe", 4, 9.8, .8, .55)])
