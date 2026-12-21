"""Reels 56 (21 Aralık 18:30, e-kitaplar %20, barmen notu; viski iri buz yerine, Enes beğenmedi): 'SHAKER'IN YOKSA KAVANOZ KULLAN!'
Örnek içki Margarita (tekila, portakal likörü, taze lime). Kaynak: cointreau.com how-make-margarita-without-tools (kapağı sıkı kavanoz,
birkaç saniye sert çalkala), vinepair.com cocktail-shaker-household-alternatives (buz + malzeme, kapağı sık, sert çalkala; ince kapak
süzgeç olur), tastingtable.com/884553 (shaker 'blend and chill liquids quickly'). Ölçü YOK. Ses r56. 'Evde Kokteyl' rehberine bağlanır."""
from reel_base import *
from bold import art_bottle
from reel_bar import jar, coupe
from reel_glass import ice
from reel_party import squeeze_scene, LIME
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel56.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (20, 64, 52); DISC = (32, 90, 72); ACC = (200, 236, 90); MG = (226, 236, 176)
TEQ = down(art_bottle((240, 226, 170), glass=(220, 214, 170), label="TEKİLA", cap=(120, 70, 40), h=420))
TS = down(art_bottle((246, 170, 60), glass=(236, 150, 60), label="PORTAKAL LİKÖRÜ", cap=(60, 40, 30), h=420))
SC = load_sc([(0, 4.3), (4.3, 5.9), (5.9, 10.6), (10.6, 14.2), (14.2, 17.7), (17.7, 26.2), (26.2, 34.6)])


def shaker():
    L = Image.new("RGBA", (220, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(30, 160), (190, 160), (170, 410), (50, 410)], fill=(200, 206, 216)); d.polygon([(50, 70), (170, 70), (190, 160), (30, 160)], fill=(180, 186, 198)); d.rounded_rectangle((80, 10, 140, 76), 16, fill=(160, 166, 178))
    return L


SH = shaker()


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, floaters(56, 12, .4, .7), [down(__import__('bold').art_wheel(*LIME, r=90, seg=10, seed=4))]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(SH, 8 * math.sin(t * 3)), PX - 300, 1150 - bob); d = ImageDraw.Draw(img)
        if t > .6: xmark(d, PX - 300, 1150, 150 * ease((t - .6) / .25))
        a = 16 * math.sin(t * 14) if t > 1.2 else 0; paste_c(img, rot(jar(.55, MG, 5, True, t, 1.7), a), PX + 190, 1160 + bob)
        if t > 1.4: check(ImageDraw.Draw(img), PX + 190, 1520, 90)
        title(img, "SHAKER'IN YOKSA"); hook_box(img, 350, "KAVANOZ KULLAN!", t, size=170); slide(img, 1720, "KAPAĞI SIKI KAPANSIN, YETER.", B(110), INK, t, .05, 1, box=ACC); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KAVANOZU", "BUZLA DOLDUR.", ACC, -1, 220); n = min(6, int(lt / .22))
        paste_c(img, jar(0, MG, n, False, t, 1.8), PX, 1240 + bob * .3)
        if n < 6: u = (lt % .22) / .22; ice(ImageDraw.Draw(img), PX + 30 * math.sin(n * 2), 640 + 500 * u * u, 56, lt * 7)
    elif sc == 2:
        steps(img, lt, "2. TEKİLA, PORTAKAL LİKÖRÜ,", "TAZE LIME SUYU.", ACC, 1, 190); lv = .18 * ease((lt - .2) / 1) + .14 * ease((lt - 1.7) / 1) + .12 * ease((lt - 3.2) / .9)
        paste_c(img, jar(lv, MG, 6, False, t, 1.8), PX, 1240 + bob * .3)
        bottle_pour(img, TEQ, (PX + 20, 820), lt, t_in=0, t_tilt=.15, t_back=1.0, t_out=1.2, stream=((PX, 1000), (240, 232, 200)))
        bottle_pour(img, TS, (PX + 20, 820), lt - 1.5, t_in=0, t_tilt=.15, t_back=1.0, t_out=1.2, stream=((PX, 1000), (246, 170, 60)))
        if lt > 3.0: squeeze_scene(img, lt - 3.0, PX, 640, LIME, paste_c, target_y=1000)
        for k, (nm, t0) in enumerate((("TEKİLA", .3), ("PORTAKAL LİKÖRÜ", 1.8), ("LIME", 3.2))):
            if lt > t0: label(img, PX, 1600 + 0 * k, nm, 80) if k == int(min(2, (lt - .3) // 1.5)) else None
    elif sc == 3:
        steps(img, lt, "3. KAPAĞI SIKICA KAPAT,", "SERT ÇALKALA.", ACC, -1, 210)
        if lt < .6: paste_c(img, jar(.44, MG, 6, False, t, 1.8), PX, 1240); k = ease(lt / .5); paste_c(img, Image.new("RGBA", (380, 80), (200, 60, 70, 255)), PX, 700 + 360 * k, shadow=False)
        else:
            a = 28 * math.sin((lt - .6) * 18); paste_c(img, rot(jar(.44, MG, 6, True, t, 1.8), a), PX + 60 * math.sin((lt - .6) * 18), 1200 - 50 * abs(math.sin((lt - .6) * 18)))
            if lt > 1.3: pop(img, 1780, "BİRKAÇ SANİYE, SERT", B(90), INK, lt, 1.3, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. KAPAĞI ARALA,", "BARDAĞA SÜZ.", ACC, 1, 220); u = ease((lt - .6) / 1.8)
        paste_c(img, coupe(.8 * u, MG, t, 1.5, lime=lt > 2.6), PX - 120, 1340, shadow=True)
        a = 120 * ease(lt / .5) - 120 * ease((lt - 2.5) / .4); paste_c(img, rot(jar(.44 * (1 - u), MG, 6, True, t, 1.3), a), PX + 220, 880)
        if .6 < lt < 2.4: ImageDraw.Draw(img).line([(PX + 30, 960), (PX - 70, 1050), (PX - 110, 1260)], fill=MG, width=20, joint="curve")
        if 1.0 < lt: pop(img, 1760, "BUZ KAVANOZDA KALIR", B(90), INK, lt, 1.0, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN ÇALKALIYORUZ?", B(140), CREAM, lt, 0, -1); pop(img, 425, "KARIŞTIRIR VE SOĞUTUR.", B(120), ACC, lt, .35, pulse=.02)
        paste_c(img, rot(jar(.44, MG, 6, True, t, 1.1), 16 * math.sin(t * 14)), PX - 240, 860 + bob); paste_c(img, coupe(.8, MG, t, 1.05, True, True), PX + 230, 900 - bob)
        label(img, PX - 240, 1150, "KAVANOZ"); label(img, PX + 230, 1150, "MARGARITA"); panel(img, lt, 1270, 1700, BG)
        fade_lines(img, 1310, ["Çalkalamak içkiyi karıştırır", "ve hızla soğutur.", "Kavanoz da shaker'ın işini görür.", "Tek şart: kapağı sızdırmasın."], lt, 1.4, step=1.7, size=58, gap=86)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, coupe(.8, MG, t, .42, True))
    return punch(img, lt)


go(frame, SC, "reel56_frames", OUT, ONLY, [("buz", 0, .2, .4, .5), ("pop", 0, .6, .2, .5), ("_calkalama_kaynak", 0, 1.2, 2.2, .4)] + [("buz", 1, .1 + k * .22, .2, .5) for k in range(6)]
   + [("dokme", 2, .3, .8, .6), ("dokme", 2, 1.8, .8, .6), ("dokme", 2, 3.3, .6, .4), ("kapak", 3, .4, .4, .6), ("_calkalama_kaynak", 3, .6, 2.8, .7), ("dokme_kavanoz", 4, .6, 1.8, .6), ("kadeh", 5, 1.0, .3, .4)])
