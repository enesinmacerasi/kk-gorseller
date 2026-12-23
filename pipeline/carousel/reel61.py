"""Reels 61 (23 Aralık 18:30, e-kitaplar %20, barmen notu): 'AMARETTO SOUR'A BİRAZ BURBON EKLE! FAZLA TATLI OLMAZ.'
Kaynak: jeffreymorgenthaler.com/i-make-the-best-amaretto-sour-in-the-world (amaretto, cask-proof burbon, limon suyu, biraz yoğun şeker
şurubu, yumurta akı; önce buzsuz çalkala, sonra buzla; taze buzlu kısa bardağa süz; amaretto 'isn't strong enough on its own'),
punchdrink.com/recipes/jeffrey-morgenthalers-amaretto-sour ('overproof bourbon for backbone', yumurta akı doku), diffordsguide.com
cocktails/recipe/3263 ('a slug of bourbon giving backbone', limon dengeleyici). Ölçü YOK, marka YOK. Ses r61."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass, ice
from reel_party import squeeze_scene, LEMON
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel61.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (66, 34, 20); DISC = (98, 54, 30); ACC = (250, 200, 100); AS = (236, 170, 80); FOAM = (250, 244, 226)
AMA = down(art_bottle((200, 110, 40), glass=(190, 120, 60), label="AMARETTO", cap=(120, 40, 30), h=430))
BUR = down(art_bottle((180, 96, 30), glass=(200, 150, 90), label="BURBON", cap=(40, 30, 24), h=430))
SYR = down(art_bottle((246, 240, 226), glass=(230, 232, 236), label="ŞURUP", cap=(200, 60, 70), h=340))
WHEEL = down(art_wheel(*LEMON, r=90, seg=10, seed=4))
FL = floaters(61, 40, .7, 1.1)


def almond(s=1.0):
    L = Image.new("RGBA", (120, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(60, 4), (100, 60), (110, 120), (60, 176), (10, 120), (20, 60)], fill=(196, 130, 70))
    d.line((60, 20, 60, 160), fill=(170, 104, 50), width=6)
    return L.resize((int(120 * s), int(180 * s)), Image.LANCZOS)


AL = almond(.8)


def tin(level=0.0, col=AS, foam=0.0, n_ice=0, t=0.0, s=1.0, lid=False):
    """açık shaker kabı (metal), içi önden yarı saydam görünür"""
    L = Image.new("RGBA", (360, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(30, 60), (330, 60), (290, 540), (70, 540)], fill=(190, 198, 210))
    if level > .01:
        y = 530 - 440 * level; d.polygon([(30 + (y - 60) * 40 / 480 + 14, y), (330 - (y - 60) * 40 / 480 - 14, y), (280, 526), (80, 526)], fill=col + (200,))
        if foam > .01: d.rectangle((34 + (y - 60) * 40 / 480 + 14, y - 50 * foam, 326 - (y - 60) * 40 / 480 - 14, y), fill=FOAM + (230,))
    rr = random.Random(5)
    for i in range(n_ice): ice(d, 110 + (i % 3) * 70, 470 - (i // 3) * 80 + 3 * math.sin(t * 7 + i), 40, rr.uniform(-.5, .5), 200)
    d.line([(30, 60), (70, 540), (290, 540), (330, 60)], fill=(236, 240, 246), width=10); d.line((30, 60, 330, 60), fill=(236, 240, 246), width=12)
    d.line((70, 110, 100, 500), fill=(255, 255, 255, 140), width=12)
    if lid: d.polygon([(40, 60), (320, 60), (290, -40 + 40), (70, 20)], fill=(170, 176, 190)); d.polygon([(60, 20), (300, 20), (330, 60), (30, 60)], fill=(160, 166, 180))
    return L.resize((int(360 * s), int(560 * s)), Image.LANCZOS)


def rocks(level, foam, t, s=1.3, wheel=False):
    g = glass(level, AS, 3, t, wedge=WHEEL if wheel else None, scale=s)
    if foam > .01 and level > .1:
        d = ImageDraw.Draw(g); y = (530 - 30 - 370 * level) * s / 1.0 * (1 / 1)  # glass içindeki yüzey (ölçekli)
        k = s; yl = (530 - 30 - (530 - 110 - 50) * level) * k
        d.rounded_rectangle((80 * k, yl - 46 * k * foam, 380 * k, yl + 6 * k), 20 * k, fill=FOAM)
    return g


def egg_drop(img, lt, x, y0, y1):
    d = ImageDraw.Draw(img)
    if lt < .35:
        d.ellipse((x - 70, y0 - 90, x + 70, y0 + 90), fill=(248, 240, 226)); d.line((x - 70, y0, x + 70, y0 + 10), fill=(200, 190, 170), width=6)
    else:
        u = ease((lt - .35) / .5)
        d.pieslice((x - 150, y0 - 90, x - 10, y0 + 90), 180, 360, fill=(248, 240, 226)); d.pieslice((x + 10, y0 - 90, x + 150, y0 + 90), 180, 360, fill=(248, 240, 226))
        yy = y0 + (y1 - y0) * u; d.ellipse((x - 40, yy - 30, x + 40, yy + 40), fill=(250, 250, 240, 230))


SC = load_sc([(0, 3.57), (3.57, 8.9), (8.9, 11.64), (11.64, 15.79), (15.79, 27.03), (27.03, 35.02)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [AL]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(AMA, -8 + 5 * math.sin(t * 3)), PX - 330, 1180 + bob); paste_c(img, rot(BUR, 8 - 5 * math.sin(t * 3)), PX + 330, 1180 - bob)
        paste_c(img, rocks(.75, 1, t, 1.25, True), PX, 1320 + bob * .5)
        title(img, "AMARETTO SOUR'A", size=170); hook_box(img, 340, "BİRAZ BURBON EKLE!", t, size=150)
        if t > 1.8: pop(img, 1790, "FAZLA TATLI OLMAZ.", B(110), INK, t, 1.8, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. AMARETTO, LİMON, ŞURUP", "VE YUMURTA AKI.", ACC, -1, 170)
        lv = .2 * ease((lt - .3) / 1) + .1 * ease((lt - 2.2) / .8) + .05 * ease((lt - 3.4) / .6) + .06 * ease((lt - 4.5) / .5)
        paste_c(img, tin(lv, AS, 0, 0, t, 1.35), PX - 60, 1330)
        if lt < 1.6: bottle_pour(img, AMA, (PX + 80, 860), lt, t_in=0, t_tilt=.2, t_back=1.2, t_out=1.5, stream=((PX - 70, 1050), (200, 110, 40)))
        elif lt < 3.3: squeeze_scene(img, lt - 1.6, PX - 60, 780, LEMON, paste_c, target_y=1050)
        elif lt < 4.3: bottle_pour(img, SYR, (PX + 80, 880), lt - 3.3, t_in=0, t_tilt=.15, t_back=.7, t_out=.9, stream=((PX - 70, 1060), (246, 240, 226)))
        else: egg_drop(img, lt - 4.3, PX - 60, 820, 1080)
    elif sc == 2:
        steps(img, lt, "2. BARMEN NOTU:", "BİRAZ BURBON EKLE.", ACC, 1, 160)
        paste_c(img, tin(.41 + .1 * ease((lt - .4) / 1.2), AS, 0, 0, t, 1.35), PX - 60, 1330)
        bottle_pour(img, BUR, (PX + 80, 860), lt, t_in=0, t_tilt=.2, t_back=1.4, t_out=1.8, stream=((PX - 70, 1050), (180, 96, 30)))
        if lt > 1.6: pop(img, 1800, "TATLILIĞI DENGELER", B(96), INK, lt, 1.6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ÖNCE BUZSUZ, SONRA BUZLA", "ÇALKALA, SÜZ.", ACC, -1, 200)
        if lt < 3.0:
            n = 0 if lt < 1.4 else min(6, int((lt - 1.4) / .1)); shake = lt < 1.4 or lt > 2.1
            a = 24 * math.sin(lt * 26) if shake else 0
            paste_c(img, rot(tin(.51, AS, .6 if lt > .6 else 0, n, t * 3, 1.25, lid=shake), a), PX + 30 * math.sin(lt * 26) * shake, 1260)
            if 1.4 < lt < 2.1 and n < 6: ice(ImageDraw.Draw(img), PX + 30 * math.sin(n * 2), 700 + 400 * (((lt - 1.4) % .1) / .1) ** 2, 50, lt * 6)
            pop(img, 1800, "BUZSUZ" if lt < 1.4 else "BUZLA", B(110), INK, lt, 0 if lt < 1.4 else 1.4, box=CREAM)
        else:
            u = ease((lt - 3.0) / .9); paste_c(img, rocks(.8 * u, u, t, 1.35, lt > 3.8), PX - 40, 1330)
            paste_c(img, rot(tin(.51 * (1 - u), AS, .4, 3, t, .95), 125), PX + 260, 820)
            ImageDraw.Draw(img).line([(PX + 150, 880), (PX - 30, 1120)], fill=AS, width=16)
    elif sc == 4:
        if lt < 5.6:
            slide(img, 170, "NEDEN?", B(170), CREAM, lt, 0, -1); pop(img, 425, "AMARETTO TATLI VE HAFİF", B(120), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, rot(AMA, 4 * math.sin(t * 3)), PX - 200, 1150 + bob); paste_c(img, WHEEL.resize((260, 260)).rotate(t * 20, resample=Image.BICUBIC), PX + 230, 1080 - bob)
            label(img, PX + 230, 1260, "LİMON", 60)
            panel(img, lt, 1560, 1840, BG, 2.0)
            fade_lines(img, 1600, ["Limonun karşısında", "tek başına zayıf kalır."], lt, 2.2, step=1.2, size=66, gap=100)
            return punch(img, lt)
        if lt < 8.5:
            slide(img, 170, "BURBON", B(150), CREAM, lt, 5.6, -1); pop(img, 425, "GÖVDE KATAR", B(140), ACC, lt, 5.9, rot=-2, pulse=.02)
            paste_c(img, rot(AMA, -6), PX - 200, 1200 + bob); paste_c(img, rot(BUR, 6), PX + 200, 1200 - bob)
            pop(img, 1200, "+", B(220), CREAM, lt, 6.0)
            if lt > 6.6: pop(img, 1780, "TATLILIK DENGELENİR", B(100), INK, lt, 6.6, box=ACC)
            return punch(img, lt)
        slide(img, 170, "YUMURTA AKI", B(140), CREAM, lt, 8.5, -1); pop(img, 425, "YUMUŞAK KÖPÜK", B(130), ACC, lt, 8.8, rot=-2, pulse=.02)
        paste_c(img, rocks(.8, 1, t, 1.6, True), PX, 1250 + bob)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, rocks(.75, 1, t, .4))
    return punch(img, lt)


go(frame, SC, "reel61_frames", OUT, ONLY, [("pop", 0, 1.8, .3, .5), ("dokme", 1, .4, 1.0, .45), ("plop", 1, 2.0, .2, .4), ("dokme", 1, 3.5, .5, .4), ("plop", 1, 4.8, .2, .5),
   ("dokme", 2, .4, 1.2, .5), ("_calkalama_kaynak", 3, 0, 1.4, .45), ("buz", 3, 1.4, .7, .5), ("_calkalama_kaynak", 3, 2.1, .9, .45), ("dokme", 3, 3.0, .9, .45),
   ("kadeh", 4, .5, .3, .4), ("pop", 4, 6.0, .2, .4), ("kadeh", 4, 8.8, .3, .4)])
