"""Reels 57 (22 Aralık 15:30, e-kitaplar %20): 'TEQUILA SUNRISE'DA GRENADİNİ EN SON DÖK!' Dibe çöker, gün doğumu olur.
Kaynak: tastingtable.com/1642279/why-grenadine-sinks-cocktails (grenadin şekerli, özgül ağırlığı ~1,18 > su; en son, yavaşça dökülür),
chowhound.com/1958808/never-stir-tequila-sunrise (buzlu bardak, tekila, portakal suyu, en son grenadin; karıştırılmaz),
en.wikipedia.org/wiki/Tequila_sunrise (1970'lerin başı, Sausalito/Kaliforniya Trident; 1972 Rolling Stones turnesi). Ölçü YOK, marka YOK. Ses r57 (atempo 1.12)."""
from reel_base import *
import numpy as np
from bold import art_bottle
from reel_glass import glass, ice
from reel_bar import xmark
from reel_party import half
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel57.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (120, 40, 30); DISC = (170, 70, 40); ACC = (255, 200, 70)
OJ = (250, 160, 40); RED = (200, 24, 50); CLEAR = (236, 228, 196)
ORANGE = ((246, 140, 30), (255, 200, 120), (255, 226, 170))
TEQ = down(art_bottle((240, 226, 170), glass=(220, 214, 170), label="TEKİLA", cap=(120, 70, 40), h=420))
OJB = down(art_bottle(OJ, glass=(250, 190, 110), label="PORTAKAL SUYU", cap=(240, 120, 30), h=420))
GRN = down(art_bottle(RED, glass=(170, 40, 60), label="GRENADİN", cap=(60, 20, 20), h=380))
OH = half(ORANGE, 80).resize((130, 130)); FL = floaters(57, 14, .4, .7)
SC = load_sc([(0, 5.17), (5.17, 7.71), (7.71, 9.65), (9.65, 13.06), (13.06, 16.12), (16.12, 27.14), (27.14, 34.66)])


def sunrise(level=.82, red=0.0, n=6, t=0.0, scale=1.45, col=OJ, sharp=0.0):
    """uzun bardak; red 0..1 grenadinin dipte kapladığı pay, sharp 0..1 geçiş bandının netleşmesi"""
    G = glass(level, col, n, t, scale=1.0, tall=True)
    if red > .01:
        a = np.array(G).astype(np.float32); H = a.shape[0]
        m = (np.abs(a[..., 0] - col[0]) < 3) & (np.abs(a[..., 1] - col[1]) < 3) & (np.abs(a[..., 2] - col[2]) < 3)
        bot, top = H - 58, H - 58 - (H - 30 - 110 - 50) * level
        y0 = bot - (bot - top) * .5 * red; band = 260 - 120 * sharp
        ys = np.arange(H, dtype=np.float32)[:, None]
        w = np.clip((ys - (y0 - band / 2)) / band, 0, 1) * np.ones((1, a.shape[1]), np.float32)
        for c in range(3): a[..., c] = np.where(m, a[..., c] * (1 - w) + RED[c] * w, a[..., c])
        G = Image.fromarray(a.astype(np.uint8), "RGBA")
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def sun(t, r=150):
    L = Image.new("RGBA", (r * 2 + 160, r * 2 + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 80
    for k in range(12):
        an = t * .6 + k * math.pi / 6; d.line((c + (r + 14) * math.cos(an), c + (r + 14) * math.sin(an), c + (r + 70) * math.cos(an), c + (r + 70) * math.sin(an)), fill=ACC, width=16)
    d.ellipse((c - r, c - r, c + r, c + r), fill=(255, 176, 50)); d.ellipse((c - r * .7, c - r * .7, c + r * .5, c + r * .5), fill=(255, 206, 90))
    return L


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [OH]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(sunrise(.82, .9, 6, t, 1.45, sharp=.3), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(TEQ, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(GRN, -14 - 6 * math.sin(t * 3)), PX + 380, 1160 + bob)
        title(img, "TEQUILA SUNRISE'DA", size=160); hook_box(img, 340, "GRENADİNİ EN SON DÖK!", t, size=128)
        if t > 2.2: pop(img, 1760, "DİBE ÇÖKER, GÜN DOĞUMU OLUR.", B(96), INK, t, 2.2, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "TEKİLAYI DÖK.", ACC, -1, 220)
        n = min(6, int(lt / .16)); paste_c(img, sunrise(.22 * ease((lt - 1.1) / .9), 0, n, t, 1.45, CLEAR), PX, 1280 + bob * .3)
        if n < 6: u = (lt % .16) / .16; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 620 + 560 * u * u, 62, lt * 7)
        if lt > .95: bottle_pour(img, TEQ, (PX + 10, 800), lt - .95, t_in=0, t_tilt=.15, t_back=1.1, t_out=1.4, stream=((PX - 10, 1100), CLEAR))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "PORTAKAL SUYU.", ACC, 1, 220); u = ease((lt - .15) / 1.3); c = tuple(int(a + (b - a) * u) for a, b in zip(CLEAR, OJ))
        paste_c(img, sunrise(.22 + .6 * u, 0, 6, t, 1.45, c), PX, 1280 + bob * .3)
        bottle_pour(img, OJB, (PX + 10, 800), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.75, stream=((PX - 10, 1060), OJ))
    elif sc == 3:
        steps(img, lt, "3. GRENADİNİ EN SON,", "YAVAŞÇA DÖK.", ACC, -1, 220); u = ease((lt - .5) / 2.6)
        paste_c(img, sunrise(.82, .9 * u, 6, t, 1.45, sharp=.0), PX, 1280 + bob * .3)
        bottle_pour(img, GRN, (PX + 150, 820), lt, t_in=0, t_tilt=.3, t_back=2.9, t_out=3.3, ang_max=110, stream=((PX + 120, 1500), RED), width=12)
        if lt > 1.0: label(img, PX - 300, 1650, "KENARINDAN", 70)
    elif sc == 4:
        steps(img, lt, "4. KARIŞTIRMA!", "KENDİ DİBE İNER.", ACC, 1, 210)
        paste_c(img, sunrise(.82, .9, 6, t, 1.45, sharp=ease(lt / 2.5)), PX, 1280 + bob * .3); d = ImageDraw.Draw(img)
        sx = PX + 300 + 30 * math.sin(t * 9); d.line((sx, 760, sx - 60, 1400), fill=(210, 214, 222), width=16); d.ellipse((sx - 82, 1380, sx - 30, 1430), fill=(210, 214, 222))
        if lt > .4: xmark(d, PX + 260, 1080, 120 * ease((lt - .4) / .25))
        for k in range(3):  # aşağı oklar
            y = 1500 + ((lt * 160 + k * 60) % 180); d.polygon([(PX - 330, y), (PX - 290, y), (PX - 310, y + 40)], fill=ACC)
    elif sc == 5:
        if lt < 5.6:
            slide(img, 170, "NEDEN DİBE ÇÖKER?", B(150), CREAM, lt, 0, -1); pop(img, 425, "ŞEKERLİ = SUDAN AĞIR", B(130), ACC, lt, .6, rot=-2, pulse=.02)
            paste_c(img, sunrise(.82, .9, 6, t, 1.1, sharp=1), PX - 230, 1040 + bob)
            paste_c(img, rot(GRN, 8 * math.sin(t * 2)), PX + 250, 1000 - bob); label(img, PX + 250, 1240, "ÇOK ŞEKERLİ", 60)
            panel(img, lt, 1340, 1720, BG, 1.4)
            fade_lines(img, 1380, ["Grenadin çok şekerli, sudan ağır.", "Dibe çöker, bardakta kırmızıdan", "turuncuya bir gün doğumu çizer."], lt, 1.6, step=1.3, size=60, gap=88)
            return punch(img, lt)
        slide(img, 170, "1970'LER, KALİFORNİYA", B(140), CREAM, lt, 5.6, -1)
        u = ease((lt - 5.6) / 1.6); paste_c(img, sun(t), PX, 1150 - 330 * u, shadow=False); d = ImageDraw.Draw(img)
        d.rectangle((0, 1180, RW, RH), fill=BG); d.rectangle((0, 1180, RW, 1196), fill=ACC)
        paste_c(img, sunrise(.82, .9, 6, t, .9, sharp=1), PX, 1330 + bob * .5)
        if lt > 7.3: pop(img, 425, "ROLLING STONES TURNESİNDE ÜNLENDİ", B(92), INK, lt, 7.3, box=ACC, pulse=.02)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, sunrise(.82, .9, 6, t, .42, sharp=1))
    return punch(img, lt)


go(frame, SC, "reel57_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 2.2, .3, .5)] + [("buz", 1, .05 + k * .16, .2, .5) for k in range(6)] + [("dokme", 1, 1.15, .9, .6),
   ("dokme", 2, .25, 1.3, .6), ("dokme", 3, .4, 2.4, .4), ("kadeh", 4, .3, .3, .4), ("pop", 4, .4, .2, .5), ("kadeh", 5, .6, .3, .4), ("serefe", 5, 7.3, .8, .5)])
