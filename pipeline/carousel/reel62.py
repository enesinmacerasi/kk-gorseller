"""Reels 62 (23 Aralık 21:00, Kalabalığa Kokteyl): 'ŞİLİLİLER ŞARABA DONDURMA KATAR! ADI TERREMOTO, YANİ DEPREM.' (ülke + şarap kalıbı)
Kaynak: en.wikipedia.org/wiki/Terremoto_(drink) (beyaz pipeño ya da beyaz şarap + ananaslı dondurma + grenadin; 1985 Şili depreminden
sonra çıktığı anlatılır, köken kesin değil; ikinci yarım bardağın adı Réplica = artçı), punchdrink.com/articles/chile-terremoto-fernet-cocktail
(pipeño, ananaslı dondurma, grenadin; sürahiyle, bardakla ya da küçük Réplica olarak servis; La Piojera: içenleri 'deprem gibi sarstığı'
için; Fiestas Patrias'ta kalabalık). Ölçü YOK, marka YOK. Ses r62."""
from reel_base import *
from bold import art_bottle
from kk3 import art_pineapple
from reel_glass import glass, jug
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel62.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (24, 52, 86); DISC = (40, 76, 120); ACC = (255, 214, 90); WW = (246, 226, 150); ICE_C = (255, 236, 140); GREN = (200, 20, 50)
PIN = down(art_pineapple()); PINs = PIN.resize((int(PIN.width * .45), int(PIN.height * .45)), Image.LANCZOS)
WB = down(art_bottle(WW, glass=(150, 170, 90), label="BEYAZ ŞARAP", cap=(230, 210, 150), h=480))
GB = down(art_bottle(GREN, glass=(220, 200, 210), label="GRENADİN", cap=(200, 30, 50), h=360))
FL = floaters(62, 30, .4, .75)


def scoop(s=1.0, melt=0.0):
    L = Image.new("RGBA", (300, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((20, 10, 280, 220), fill=ICE_C)
    for k in range(7): x = 40 + k * 36; d.ellipse((x - 26, 170 + 10 * (k % 2), x + 26, 228 + 18 * melt), fill=ICE_C)
    for k in range(9): x = 70 + (k * 53) % 170; y = 50 + (k * 37) % 110; d.ellipse((x - 7, y - 5, x + 7, y + 5), fill=(240, 190, 60))
    d.arc((60, 40, 200, 150), 200, 260, fill=(255, 250, 220), width=10)
    return L.resize((int(300 * s), int(240 * s)), Image.LANCZOS)


def terre(level, t, s=1.3, sc_in=1.0, gren=0.0, small=False):
    g = glass(level, WW, 0, t, scale=s, tall=not small)
    if sc_in > .01:
        sp = scoop(.95 * s * (.7 if small else 1))
        y = g.height - (230 if small else 330) * s * (1 - .55 * min(1, level / .7)) - sp.height * .5
        g.alpha_composite(sp, (int(g.width / 2 - sp.width / 2), int(y)))
    if gren > .01:
        lay = Image.new("RGBA", g.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(4):
            x0 = g.width / 2 + (k - 1.5) * 55 * s; y0 = g.height * (.42 if small else .36)
            pts = [(x0 + 18 * s * math.sin(j / 4 + k + t * 2), y0 + j * 12 * s * gren) for j in range(20)]
            d.line(pts, fill=GREN + (190,), width=int(9 * s))
        g.alpha_composite(lay)
    return g


def shake(img, amt, t):
    if amt <= 0: return img
    dx = int(amt * math.sin(t * 60)); dy = int(amt * .6 * math.cos(t * 47))
    out = Image.new("RGBA", img.size, BG + (255,)); out.alpha_composite(img, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return out


SC = load_sc([(0, 4.77), (4.77, 7.03), (7.03, 9.68), (9.68, 11.57), (11.57, 26.61), (26.61, 35.02)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [PINs]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(WB, -10 + 5 * math.sin(t * 3)), PX - 330, 1200 + bob)
        paste_c(img, rot(terre(.75, t, 1.35, 1, .6), 3 * math.sin(t * 9) if t > 2.2 else 0), PX + 80, 1260 - bob * .5)
        title(img, "ŞİLİLİLER ŞARABA", size=160); hook_box(img, 340, "DONDURMA KATAR!", t, size=170)
        if t > 2.2: pop(img, 1790, "ADI TERREMOTO: DEPREM", B(100), INK, t, 2.2, box=ACC)
        return punch(shake(img, 14 if t > 2.2 else 0, t), lt)
    if sc == 1:
        steps(img, lt, "1. BÜYÜK BARDAĞA", "ANANASLI DONDURMA.", ACC, -1, 170); u = ease((lt - .2) / .7)
        paste_c(img, terre(0, t, 1.35, 0), PX, 1300)
        sp = scoop(1.3); paste_c(img, sp, PX, 700 + (1580 - 700) * u * u)
        paste_c(img, rot(PINs, 10 * math.sin(t * 3)), PX + 360, 900 + bob)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE BUZ GİBİ", "BEYAZ ŞARAP.", ACC, 1, 210); u = ease((lt - .3) / 1.8)
        paste_c(img, terre(.75 * u, t, 1.35, 1), PX - 40, 1300 + bob * .3)
        bottle_pour(img, WB, (PX + 120, 820), lt, t_in=0, t_tilt=.2, t_back=2.1, t_out=2.4, stream=((PX - 40, 1020), WW))
    elif sc == 3:
        steps(img, lt, "3. EN SON BİRAZ", "GRENADİN GEZDİR.", ACC, -1, 190)
        paste_c(img, terre(.75, t, 1.35, 1, ease((lt - .4) / 1.2)), PX - 40, 1300 + bob * .3)
        bottle_pour(img, GB, (PX + 100, 860), lt, t_in=0, t_tilt=.15, t_back=1.3, t_out=1.6, stream=((PX - 40, 1050), GREN))
    elif sc == 4:
        if lt < 3.8:
            slide(img, 170, "ŞİLİ, 1985", B(170), CREAM, lt, 0, -1); pop(img, 425, "DEPREMDEN SONRA ÇIKTI", B(120), ACC, lt, .5, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img)
            for k in range(3):  # sismograf
                y = 900 + k * 200; pts = [(x, y + (60 * math.sin(x / 25 + t * 8 + k) * (1 if 300 < x < 800 else .15))) for x in range(60, 1020, 10)]
                d.line(pts, fill=ACC if k == 1 else CREAM, width=8)
            fade_lines(img, 1640, ["Öyle anlatılır."], lt, 1.6, size=62)
            return punch(img, lt)
        if lt < 6.8:
            slide(img, 170, "İÇENLERİ", B(170), CREAM, lt, 3.8, -1); pop(img, 425, "DEPREM GİBİ SARSAR", B(130), ACC, lt, 4.1, rot=-2, pulse=.02)
            paste_c(img, rot(terre(.75, t, 1.4, 1, .6), 6 * math.sin(t * 14)), PX, 1250)
            return punch(shake(img, 18, t), lt)
        if lt < 10.8:
            slide(img, 170, "İKİNCİSİ KÜÇÜK BARDAKTA:", B(110), CREAM, lt, 6.8, -1); pop(img, 425, "RÉPLICA = ARTÇI", B(150), ACC, lt, 7.1, rot=-2, pulse=.02)
            paste_c(img, terre(.75, t, 1.2, 1, .6), PX - 210, 1250 + bob); paste_c(img, rot(terre(.75, t, .95, 1, .6, small=True), 3 * math.sin(t * 10)), PX + 250, 1330 - bob)
            label(img, PX - 210, 1640, "TERREMOTO", 60); label(img, PX + 250, 1640, "RÉPLICA", 60)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA:", B(160), CREAM, lt, 10.8, -1); pop(img, 425, "ŞARABI SÜRAHİDE SOĞUT", B(120), ACC, lt, 11.1, rot=-2, pulse=.02)
        paste_c(img, jug(.75, WW, 3, t, 1.0, frost=.8), PX - 250, 1060 + bob)
        for k in range(4):
            x = 170 + k * 250; u = ease((lt - 12.0 - k * .4) / .4)
            paste_c(img, terre(0, t, .62, u), x, 1450 + 5 * math.sin(t * 3 + k))
        if lt > 12.3: pop(img, 1800, "DONDURMA MİSAFİR GELİNCE", B(86), INK, lt, 12.3, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, terre(.7, t, .42, 1, .6))
    return punch(img, lt)


go(frame, SC, "reel62_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("fokur", 0, 2.2, 1.2, .35), ("plop", 1, .9, .3, .6), ("dokme", 2, .4, 1.8, .55), ("dokme", 3, .3, .9, .4),
   ("fokur", 4, 0.3, 2.5, .35), ("fokur", 4, 3.9, 2.5, .45), ("kadeh", 4, 7.1, .3, .4), ("serefe", 4, 13.5, .8, .5)], "muzik_yilbasi")
