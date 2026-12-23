"""Reels 60 (23 Aralık 15:30, e-kitaplar %20): 'KIRMIZI ŞARABI AÇIP ŞİŞEDE BEKLETME! ÖYLE NEFES ALMAZ.'
Kaynak: winespectator.com/articles/is-merely-opening-a-bottle-sufficient-for-decanting-5128 (açık şişede havaya değen yüzey 'smaller than
the face of a quarter', 'Breathing? Yes, but just barely'; bir iki kadeh dök ya da karafa al, kadehte çevir; genç kırmızılar),
decanter.com/learn/advice/let-wine-breathe-ask-decanter-363531 (şişe boynunda çok az şarap havaya değer; genç, gövdeli kırmızılar en çok
fayda görür; ilk 10-30 dakikada aroma değişir; geniş kadehte çevir; hassas şaraplarda dikkat), mentalfloss.com should-you-let-red-wine-breathe
(mantarı çekip bekletmenin anlamı yok; tanenli şarap karafta yumuşar). Ölçü YOK, marka YOK. Ses r60."""
from reel_base import *
from bold import art_bottle
from reel_bar import xmark, check
from reel_party import wglass
from reel_glass import jug
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel60.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (60, 16, 34); DISC = (96, 30, 54); ACC = (255, 190, 120); WINE = (150, 20, 50); GOLD = (232, 190, 90)
RB = down(art_bottle(WINE, glass=(40, 60, 40), label="KIRMIZI", cap=(120, 30, 40), h=520))
FL = floaters(60, 40, .55, .9)


def grape(r=40):
    L = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, (x, y) in enumerate([(1, 1), (2, 1), (3, 1), (1.5, 2), (2.5, 2), (2, 3)]):
        d.ellipse((x * r - r * .55, y * r - r * .55, x * r + r * .55, y * r + r * .55), fill=(120, 40, 90) if i % 2 else (150, 60, 110))
    d.line((2 * r, 0, 2 * r, r * .5), fill=(90, 120, 50), width=8)
    return L


GR = grape()


def clock(d, cx, cy, r, u):
    """saat: yelkovan u (0..1) kadar döner, arkası dolan dilim"""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREAM, outline=GOLD, width=14)
    d.pieslice((cx - r + 20, cy - r + 20, cx + r - 20, cy + r - 20), -90, -90 + 180 * u, fill=(250, 210, 200))
    for k in range(12):
        a = k * math.pi / 6; d.line((cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a), cx + (r - 22) * math.cos(a), cy + (r - 22) * math.sin(a)), fill=INK, width=8)
    a = -math.pi / 2 + math.pi * u; d.line((cx, cy, cx + (r - 60) * math.cos(a), cy + (r - 60) * math.sin(a)), fill=INK, width=12)
    d.line((cx, cy, cx, cy - r * .45), fill=INK, width=16); d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(214, 34, 44))


def swirl(d, cx, cy, lt, col=CREAM):
    for k in range(3):
        a0 = (lt * 400 + k * 120) % 360; d.arc((cx - 230, cy - 90, cx + 230, cy + 90), a0, a0 + 70, fill=col, width=10)


SC = load_sc([(0, 3.6), (3.6, 7.27), (7.27, 9.28), (9.28, 13.01), (13.01, 25.53), (25.53, 34.87)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [GR]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(RB, 6 * math.sin(t * 3)), PX - 200, 1220 + bob)
        paste_c(img, rot(wglass(.5, t, 1.1, col=WINE), -4 * math.sin(t * 3)), PX + 230, 1300 - bob)
        d = ImageDraw.Draw(img)
        if t > 1.2: xmark(d, PX - 200, 1220, 170 * ease((t - 1.2) / .25))
        title(img, "KIRMIZI ŞARABI AÇIP", size=150); hook_box(img, 340, "ŞİŞEDE BEKLETME!", t, size=160)
        if t > 1.9: pop(img, 1780, "ÖYLE NEFES ALMAZ.", B(110), INK, t, 1.9, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. GENÇ VE SERT KIRMIZIYI", "KARAFA DÖK.", ACC, -1, 220); u = ease((lt - .4) / 2.2)
        paste_c(img, rot(jug(.05 + .7 * u, WINE, 0, t, 1.35), 2 * math.sin(t * 3)), PX - 80, 1330 + bob * .3)
        bottle_pour(img, RB, (PX + 120, 820), lt - .2, t_in=0, t_tilt=.2, t_back=2.6, t_out=3.0, stream=((PX - 60, 1060), WINE))
        if lt > 1.4: pop(img, 1800, "AĞZI GENİŞ KAP OLSUN", B(90), INK, lt, 1.4, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. YARIM SAAT KADAR", "DİNLENDİR.", ACC, 1, 220)
        paste_c(img, rot(jug(.75, WINE, 0, t, 1.0), 2 * math.sin(t * 3)), PX + 250, 1300 + bob)
        clock(ImageDraw.Draw(img), PX - 200, 1180, 220, ease(lt / 1.8))
    elif sc == 3:
        steps(img, lt, "3. KARAF YOKSA", "GENİŞ KADEHTE ÇEVİR.", ACC, -1, 150)
        sw = lt > 1.6; a = 10 * math.sin(lt * 9) if sw else 0
        paste_c(img, rot(wglass(.45 * ease((lt - .2) / 1.2), t * (3 if sw else 1), 1.75, col=WINE), a), PX + (40 * math.sin(lt * 9) if sw else 0), 1300)
        if lt < 1.6: bottle_pour(img, RB, (PX + 120, 800), lt, t_in=0, t_tilt=.15, t_back=1.2, t_out=1.5, stream=((PX - 20, 1020), WINE))
        if sw: swirl(ImageDraw.Draw(img), PX, 1100, lt)
    elif sc == 4:
        if lt < 6.0:
            slide(img, 170, "NEDEN?", B(170), CREAM, lt, 0, -1); pop(img, 425, "ŞİŞENİN AĞZI DAR", B(140), ACC, lt, .5, rot=-2, pulse=.02)
            paste_c(img, RB.resize((int(RB.width * 1.3), int(RB.height * 1.3))), PX - 180, 1180 + bob)
            d = ImageDraw.Draw(img); cx, cy, r = PX + 260, 1000, 110 * ease((lt - 1.6) / .4)
            if r > 2:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD, outline=(190, 140, 50), width=10)
                d.line((PX - 180, 700, cx - r, cy), fill=CREAM, width=6)
            if lt > 1.8: label(img, cx, 1150, "BOZUK PARA KADAR", 60)
            panel(img, lt, 1560, 1840, BG, 3.0)
            fade_lines(img, 1600, ["Havaya değen yüzey çok küçük,", "şarap neredeyse hiç değişmez."], lt, 3.2, step=1.2, size=62, gap=96)
            return punch(img, lt)
        slide(img, 170, "KARAFTA GENİŞ YÜZEY", B(140), CREAM, lt, 6.0, -1); pop(img, 425, "SERTLİĞİ YUMUŞAR", B(150), ACC, lt, 6.4, rot=-2, pulse=.02)
        paste_c(img, rot(jug(.7, WINE, 0, t, 1.25), 2 * math.sin(t * 3)), PX, 1120 + bob)
        d = ImageDraw.Draw(img)
        for k in range(8):  # kokusu açılır: yükselen dalgalar
            u = (lt * .6 + k / 8) % 1; x = PX - 280 + k * 80; y = 900 - 300 * u
            d.arc((x - 30, y - 30, x + 30, y + 30), 200, 340, fill=ACC, width=8)
        panel(img, lt, 1560, 1840, BG, 7.4)
        fade_lines(img, 1600, ["Kokusu açılır. Hafif kırmızılarda", "buna pek gerek yok."], lt, 7.6, step=1.4, size=62, gap=96)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, wglass(.5, t, .42, col=WINE))
    return punch(img, lt)


go(frame, SC, "reel60_frames", OUT, ONLY, [("pop", 0, 1.2, .2, .5), ("pop", 0, 1.9, .3, .5), ("dokme", 1, .5, 2.2, .55), ("kadeh", 2, .2, .3, .4), ("pop", 2, 1.8, .2, .4),
   ("dokme", 3, .2, 1.2, .5), ("kadeh", 3, 1.7, .3, .35), ("pop", 4, 1.6, .2, .4), ("kadeh", 4, 6.4, .3, .4), ("serefe", 4, 10.5, .8, .45)])
