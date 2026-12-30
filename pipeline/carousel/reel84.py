"""Reels 84 (30 Aralık 18:30, e-kitaplar %20, barmen notu): 'RAKIYA ÖNCE BUZ ATMA! ÖNCE SOĞUK SU KOY.'
Kaynak: karekod.org/blog/raki-icme-kurallari (Aydın Boysan: 'önce rakı, sonra su, daha sonra da (konmasa daha iyi olur ama) buz';
'sırayı bozarsanız, anason kadehin üzerine çıkar'; 'en uygunu rakıya soğuk su koymaktır'), indigodergisi.com/2015/12/raki-sisesinde-balik-olsam...
('Rakı da suyu da soğutulmuş olmalıdır. Önce rakı, sonra su konur. İsteniyorsa sonradan buz konur.' 'Önce buz konursa anasonun kokusu kaçar,
rengi güzel beyaz olarak dağılmaz'). Ölçü YOK, marka YOK. Ses r84 (tek parça)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, jug, ice
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel84.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (16, 26, 42); DISC = (30, 50, 78); ACC = (255, 204, 80)
RAKI = (214, 232, 242, 110); MILK = (246, 244, 236, 255); WATER = (150, 200, 236)
RB = down(art_bottle((226, 238, 244), glass=(214, 230, 238), label="RAKI", cap=(40, 40, 46), h=470))


def mixc(u): return tuple(int(RAKI[i] + (MILK[i] - RAKI[i]) * u) for i in range(4))


def kadeh(level, col, n, t, scale=1.5, film=0.0):
    """uzun, ince rakı kadehi (tall glass yatayda daraltılır); film: üstte toplanan anason tabakası"""
    G = glass(level, col, n, t, scale=1.0, tall=True)
    if film > 0 and level > .05:
        d = ImageDraw.Draw(G); y = 670 - 30 - 540 * level
        d.rectangle((98, y - 6, 362, y + 30 * film), fill=(250, 246, 214, int(240 * film)))
        for k in range(6): d.ellipse((110 + k * 42, y - 2, 140 + k * 42, y + 16), fill=(255, 250, 220, int(255 * film)))
    G = G.resize((int(G.width * .72), G.height), Image.LANCZOS)
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def anise(s=1.0):
    L = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(8):
        a = k * math.pi / 4; c, s_ = math.cos(a), math.sin(a)
        d.polygon([(110 + 18 * -s_, 110 + 18 * c), (110 + 100 * c, 110 + 100 * s_), (110 + 18 * s_, 110 - 18 * c)], fill=(120, 60, 30))
        d.ellipse((110 + 62 * c - 10, 110 + 62 * s_ - 10, 110 + 62 * c + 10, 110 + 62 * s_ + 10), fill=(200, 150, 80))
    d.ellipse((92, 92, 128, 128), fill=(90, 44, 20))
    return L.resize((int(220 * s), int(220 * s)), Image.LANCZOS)


def cube(s=1.0):
    L = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); ice(ImageDraw.Draw(L), 70, 70, 56, .3, 230)
    return L.resize((int(140 * s), int(140 * s)), Image.LANCZOS)


AN = anise(.5); CU = cube(.8); FL = floaters(84, 34, .6, 1.0)
SC = load_sc([(0, 3.65), (3.65, 5.53), (5.53, 8.77), (8.77, 11.03), (11.03, 24.03), (24.03, 32.88)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [AN, CU]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(kadeh(.75, MILK, 0, t, 1.45), 2 * math.sin(t * 2.5)), PX, 1260 + bob)
        paste_c(img, rot(RB, 12 + 5 * math.sin(t * 3)), PX - 360, 1180 - bob)
        paste_c(img, rot(jug(.7, WATER, 0, t, .9, 1.0), -6 * math.sin(t * 3)), PX + 360, 1300 + bob)
        title(img, "RAKIYA ÖNCE", size=200); hook_box(img, 340, "BUZ ATMA!", t, size=220)
        if lt > 1.6:
            paste_c(img, rot(cube(1.3), t * 40), PX - 380, 1800); xmark(ImageDraw.Draw(img), PX - 380, 1800, 90 * ease((lt - 1.6) / .25))
            pop(img, 1800, "ÖNCE SOĞUK SU", B(110), INK, lt, 1.9, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SOĞUK RAKIYI", "UZUN KADEHE DÖK.", ACC, -1, 180)
        lv = .3 * ease((lt - .3) / 1.0)
        paste_c(img, kadeh(lv, RAKI, 0, t, 1.65), PX, 1330 + bob * .3)
        bottle_pour(img, RB, (PX + 20, 840), lt, t_in=0, t_tilt=.12, t_back=1.2, t_out=1.5, stream=((PX, 1060), (226, 238, 246)))
        if lt > .4: label(img, PX, 1790, "RAKI", 80)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE SOĞUK SU,", "RAKI BEYAZLAŞIR.", ACC, 1, 180); u = ease((lt - .3) / 1.8)
        paste_c(img, kadeh(.3 + .45 * u, mixc(u), 0, t, 1.65), PX, 1330 + bob * .3)
        if lt < 2.4: bottle_pour(img, jug(.7, WATER, 0, t, .8, 1.0), (PX + 40, 820), lt, t_in=0, t_tilt=.15, t_back=1.9, t_out=2.3, ang_max=100, stream=((PX, 1060), WATER))
        if lt > .4: label(img, PX, 1790, "SOĞUK SU", 80)
        if lt > 2.2: check(ImageDraw.Draw(img), PX + 300, 1200, 70)
    elif sc == 3:
        steps(img, lt, "3. BUZ İSTİYORSAN", "EN SON AT.", ACC, -1, 210)
        n = min(3, int(max(0, lt - .3) / .3)); paste_c(img, kadeh(.75, MILK, n, t, 1.65), PX, 1330 + bob * .3)
        if lt < 1.3:
            for k in range(3):
                y = 620 + ((lt - .3 * k) * 900 % 600) if lt > .3 * k else -500
                if y < 1150: paste_c(img, rot(cube(1.0), t * 90 + k * 30), PX + (k - 1) * 40, y)
        if lt > .4: label(img, PX, 1790, "BUZ EN SON", 80)
    elif sc == 4:
        if lt < 1.31:
            pop(img, 330, "BARMEN NOTU", B(200), INK, lt, 0, box=ACC, rot=-2)
            paste_c(img, rot(kadeh(.75, MILK, 2, t, 1.4), 3 * math.sin(t * 3)), PX, 1300 + bob)
            return punch(img, lt)
        if lt < 4.31:
            slide(img, 170, "BUZ ÖNCE GİRERSE", B(150), CREAM, lt, 1.31, -1); pop(img, 425, "ANASON KOKUSU KAÇAR", B(130), ACC, lt, 2.2, rot=-2, pulse=.02)
            paste_c(img, rot(kadeh(.25, RAKI, 3, t, 1.3), 2 * math.sin(t * 3)), PX, 1350 + bob)
            for k in range(4):
                ph = ((lt - 2.0) * .5 + k / 4) % 1
                if lt > 2.0: paste_c(img, rot(anise(.5 + .2 * ph), t * 60 + k * 40), PX - 200 + k * 130 + 60 * math.sin(t * 2 + k), 1000 - ph * 400)
            return punch(img, lt - 1.31)
        if lt < 6.27:
            slide(img, 170, "BEYAZ RENGİ", B(170), CREAM, lt, 4.31, -1); pop(img, 425, "GÜZEL DAĞILMAZ", B(170), ACC, lt, 4.5, rot=-2, pulse=.02)
            paste_c(img, rot(kadeh(.75, (232, 236, 236, 190), 4, t, 1.1), 3 * math.sin(t * 3)), PX - 220, 1300 + bob)
            paste_c(img, rot(kadeh(.75, MILK, 0, t, 1.1), -3 * math.sin(t * 3)), PX + 220, 1300 - bob)
            if lt > 5.0: xmark(ImageDraw.Draw(img), PX - 220, 1780, 60); check(ImageDraw.Draw(img), PX + 220, 1780, 60)
            return punch(img, lt - 4.31)
        if lt < 8.7:
            slide(img, 170, "ANASON KADEHİN", B(160), CREAM, lt, 6.27, -1); pop(img, 425, "ÜSTÜNDE TOPLANIR", B(160), ACC, lt, 6.6, rot=-2, pulse=.02)
            paste_c(img, rot(kadeh(.75, (236, 238, 236, 220), 4, t, 1.5, film=ease((lt - 6.6) / .8)), 2 * math.sin(t * 3)), PX, 1300 + bob)
            if lt > 7.4: label(img, PX, 1790, "ÜSTTE TABAKA", 80)
            return punch(img, lt - 6.27)
        if lt < 10.84:
            slide(img, 170, "RAKIYI DA SUYU DA", B(140), CREAM, lt, 8.7, -1); pop(img, 425, "ÖNCEDEN SOĞUT", B(170), ACC, lt, 9.3, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img); d.rounded_rectangle((PX - 330, 760, PX + 330, 1720), 50, fill=(220, 230, 236)); d.rounded_rectangle((PX - 300, 800, PX + 300, 1680), 40, fill=(70, 110, 150))
            d.line((PX - 300, 1100, PX + 300, 1100), fill=(220, 230, 236), width=16)
            paste_c(img, rot(RB, 2 * math.sin(t * 3)), PX - 140, 1400); paste_c(img, rot(jug(.8, WATER, 0, t, .6, 1.0), -2 * math.sin(t * 3)), PX + 150, 1450)
            rr = random.Random(int(t * 4))
            for _ in range(8):
                x = rr.uniform(PX - 280, PX + 280); y = rr.uniform(820, 1080); d.text((x, y), "*", font=B(60), fill=(240, 248, 255))
            return punch(img, lt - 8.7)
        slide(img, 170, "O ZAMAN BUZA", B(160), CREAM, lt, 10.84, -1); pop(img, 425, "GEREK BİLE KALMAZ", B(140), ACC, lt, 11.2, rot=-2, pulse=.02)
        paste_c(img, rot(kadeh(.75, MILK, 0, t, 1.4), 3 * math.sin(t * 3)), PX - 120, 1300 + bob)
        paste_c(img, rot(cube(1.4), t * 40), PX + 280, 1350); xmark(ImageDraw.Draw(img), PX + 280, 1350, 100 * ease((lt - 11.6) / .25))
        return punch(img, lt - 10.84)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, kadeh(.75, MILK, 0, t, .4))
    return punch(img, lt)


go(frame, SC, "reel84_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("buz", 0, 1.6, .3, .4), ("pop", 0, 1.9, .3, .5),
   ("dokme", 1, .2, 1.0, .6), ("dokme", 2, .2, 1.8, .6), ("buz", 3, .3, .25, .5), ("buz", 3, .6, .25, .5), ("buz", 3, .9, .25, .5),
   ("pop", 4, .1, .3, .5), ("buz", 4, 1.5, .3, .4), ("plop", 4, 8.9, .4, .4), ("buz", 4, 11.6, .3, .4), ("kadeh", 4, 12.2, .3, .4)])
