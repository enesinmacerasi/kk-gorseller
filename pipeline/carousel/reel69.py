"""Reels 69 (25 Aralık 18:30, e-kitaplar %20, barmen notu): 'BEYAZ ŞARABA BUZ ATMA! DONMUŞ ÜZÜM AT.'
(Enes, 25 Aralık: 'tutan içeriklerin konseptine dön': herkesin evde içtiği içki + mutfakta olan tek ucuz malzeme. 'Çalkala/karıştır' Reels'i (67) bu yüzden çıkarıldı.)
Kaynak: decanter.com/learn/advice/put-ice-cubes-in-wine-318618 (buz eriyip sulandırır; Peter Richards MW: dondurucuya birkaç üzüm, 'chill the wine
without diluting it'), tastingtable.com/1758711/frozen-grapes-chill-wine-tip (iyice kurula, tepside aralıklı, birkaç saat ya da bir gece dondur;
kırmızı şaraba kırmızı üzüm; şarap bitince üzümleri ye), vinepair.com/articles/ice-in-wine-guide-experts (buz renk, koku, doku ve tadı sulandırır;
donmuş meyve, en doğalı üzüm). Ölçü YOK, marka YOK. Ses r69 (atempo 1.03)."""
from reel_base import *
from bold import art_bottle
from reel_party import freezer, wglass
from reel_ham import grapes
from reel_glass import ice
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel69.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (30, 62, 46); DISC = (48, 88, 66); ACC = (255, 214, 100); WW = (238, 222, 140); RW_ = (150, 24, 44)
GREEN = ((150, 200, 80), (210, 240, 150)); FROST = ((190, 220, 170), (240, 252, 236))
WB = down(art_bottle(WW, glass=(80, 120, 70), label="BEYAZ ŞARAP", cap=(200, 170, 90), h=470))
GR = grapes(0, .5, *GREEN); FL = floaters(69, 16, .45, .8)
SC = load_sc([(0, 2.92), (2.92, 5.16), (5.16, 8.79), (8.79, 12.24), (12.24, 26.32), (26.32, 35.21)])


def grape(d, x, y, r, frozen=False, col=GREEN):
    c, h = col
    if frozen: c = tuple(min(255, int(v * .8 + 255 * .2)) for v in c)
    d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline=(240, 248, 255) if frozen else (90, 130, 60), width=5 if frozen else 3)
    d.ellipse((x - r * .55, y - r * .6, x - r * .1, y - r * .2), fill=(255, 255, 255) if frozen else h)


def wine(level, t, n=0, frozen=True, scale=1.6, col=WW, gcol=GREEN, n_ice=0, melt=0.0):
    G = wglass(level, t, 1.0, col=col); d = ImageDraw.Draw(G); y0 = 380 - 310 * level + 40
    for i in range(n): grape(d, 140 + (i % 3) * 60, min(330, y0 + (i // 3) * 50 + 6 * math.sin(t * 3 + i)), 26, frozen, gcol)
    for i in range(n_ice): ice(d, 140 + i * 60, y0 + 6 * math.sin(t * 4 + i), 44 * (1 - .6 * melt), i, 255)
    return G.resize((int(G.width * scale), int(G.height * scale)), Image.LANCZOS)


def tray(t, n, frozen, scale=1.0):
    L = Image.new("RGBA", (760, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 120, 750, 290), 24, fill=(200, 204, 214)); d.rounded_rectangle((30, 136, 730, 274), 16, fill=(246, 242, 232))
    for i in range(n): grape(d, 80 + (i % 8) * 86, 175 + (i // 8) * 60, 26, frozen)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GR]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, wine(.6, t, 0, n_ice=3, melt=.5 + .5 * math.sin(t * 2), scale=1.15), PX - 250, 1200 + bob)
        paste_c(img, wine(.6, t, 5, scale=1.15), PX + 250, 1200 - bob)
        d = ImageDraw.Draw(img); xmark(d, PX - 250, 1580, 60); check(d, PX + 250, 1580, 60)
        title(img, "BEYAZ ŞARABA", size=170); hook_box(img, 340, "BUZ ATMA!", t, size=210)
        if t > 1.4: pop(img, 1800, "DONMUŞ ÜZÜM AT", B(110), INK, t, 1.4, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ÜZÜMLERİ YIKA,", "İYİCE KURULA.", ACC, -1, 200)
        paste_c(img, rot(grapes(t, 1.3, *GREEN), 6 * math.sin(t * 3)), PX, 1150 + bob); d = ImageDraw.Draw(img)
        for k in range(10):
            y = 760 + ((lt * 700 + k * 90) % 700); x = PX - 200 + k * 44; d.ellipse((x - 8, y - 12, x + 8, y + 12), fill=(150, 210, 250))
        if lt > 1.2: pop(img, 1800, "SU KALMASIN", B(110), INK, lt, 1.2, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. TEPSİYE ARALIKLI DİZ,", "DONDURUCUDA BEKLET.", ACC, 1, 160)
        if lt < 1.7:
            paste_c(img, tray(t, min(16, int(lt * 12)), False, 1.25), PX, 1200)
        else:
            paste_c(img, freezer(t, 1.35), PX, 1200); k = ease((lt - 1.7) / .6)
            paste_c(img, tray(t, 16, lt > 2.5, .7), PX, 900 + 300 * k)
            if lt > 2.4: pop(img, 1800, "BİRKAÇ SAAT", B(120), INK, lt, 2.4, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. KADEHE DONMUŞ ÜZÜM AT,", "ÜSTÜNE ŞARABI DOLDUR.", ACC, -1, 150)
        n = min(5, int(lt / .3) + 1); u = ease((lt - 1.5) / 1.6)
        paste_c(img, wine(.6 * u, t, n), PX, 1330)
        if lt > 1.4: bottle_pour(img, WB, (PX + 20, 830), lt - 1.4, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.9, stream=((PX, 1130), WW))
    elif sc == 4:
        if lt < 3.94:
            slide(img, 170, "BUZ ERİDİKÇE", B(170), CREAM, lt, 0, -1); pop(img, 425, "ŞARABI SULANDIRIR", B(150), (255, 140, 110), lt, .3, rot=-2, pulse=.02)
            m = ease(lt / 3.5); paste_c(img, wine(.6 + .12 * m, t, 0, col=lerp_c(WW, (236, 236, 210), m), n_ice=3, melt=m), PX, 1200 + bob)
            if lt > 1.8: pop(img, 1760, "TADINI VE KOKUSUNU KAPATIR", B(80), INK, lt, 1.8, box=CREAM)
            return punch(img, lt)
        if lt < 7.04:
            slide(img, 170, "DONMUŞ ÜZÜM", B(170), CREAM, lt, 3.94, -1); pop(img, 425, "SOĞUTUR, SULANDIRMAZ", B(130), ACC, lt, 4.2, rot=-2, pulse=.02)
            paste_c(img, wine(.6, t, 5), PX, 1200 + bob); d = ImageDraw.Draw(img); check(d, PX + 290, 960, 70)
            return punch(img, lt)
        if lt < 10.1:
            slide(img, 170, "KIRMIZI ŞARAPTA DA OLUR", B(130), CREAM, lt, 7.04, -1); pop(img, 425, "KIRMIZI ÜZÜM AT", B(150), ACC, lt, 7.3, rot=-2, pulse=.02)
            RG = ((120, 40, 90), (180, 110, 160)); paste_c(img, wine(.6, t, 5, col=RW_, gcol=RG), PX - 60, 1200 + bob)
            paste_c(img, rot(grapes(t, .8), 8 * math.sin(t * 3)), PX + 320, 1050 - bob)
            return punch(img, lt)
        slide(img, 170, "ŞARAP BİTİNCE", B(170), CREAM, lt, 10.1, -1); pop(img, 425, "ÜZÜMLERİ DE YE", B(150), ACC, lt, 10.4, rot=-2, pulse=.02)
        paste_c(img, wine(0, t, 5), PX, 1200 + bob); d = ImageDraw.Draw(img)
        k = ease((lt - 11.0) / .6); grape(d, PX + 260, 1100 - 200 * k, 40, True)
        if lt > 11.6: pop(img, 1760, "BUZ GİBİ TATLI BİR ATIŞTIRMALIK", B(76), INK, lt, 11.6, box=CREAM)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, wine(.6, t, 3, scale=.45))
    return punch(img, lt)


def lerp_c(a, b, u): return tuple(int(x + (y - x) * max(0, min(1, u))) for x, y in zip(a, b))


go(frame, SC, "reel69_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.4, .3, .5), ("dokme", 1, .1, 1.5, .3), ("kapak", 2, 1.8, .3, .5),
   ("buz", 3, .05, .25, .45), ("buz", 3, .35, .25, .45), ("buz", 3, .65, .25, .45), ("dokme", 3, 1.5, 1.5, .5), ("buz", 4, .3, .25, .4),
   ("kadeh", 4, 4.2, .3, .4), ("kadeh", 4, 7.3, .3, .4), ("pop", 4, 11.0, .3, .5)], "muzik_kis")
