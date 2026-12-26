"""SIRALAMA #53 (TARİF, 27 Aralık 12:30): BİRALI İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu bardak x1.10): Radler: %5 lager + gazoz yarı yarıya, buzsuz -> %2,5 (en.wikipedia.org/wiki/Shandy;
#51) · Chelada: 330 bira %5 + 20 lime, buzlu x1.10 -> %4,3 (#42) · Bira (lager/pilsen) ~%5 · Boilermaker: diffordsguide.com/cocktails/recipe/282
(1 pint pilsen + 1 fl oz burbon) '5.85% alc./vol.'; en.wikipedia.org/wiki/Boilermaker_(beer_cocktail) İskoç 'half and a half' (yarım pint
bira + 36 ml viski): (284x5 + 36x40)/320 = %8,9 => ~%6-9 (viskinin miktarına göre). Kanca: 5,85/2,5 = 2,3 -> '2 katından sert'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/biralilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

BEER = (232, 164, 40); RADL = (240, 206, 110); FOAM = (252, 246, 232)


def beer(liquid, garnish=None, shot=False):
    """uzun bardak, köpüklü bira; garnish: lime/lemon dilimi; shot: önünde küçük viski bardağı"""
    s = S; L_ = Image.new("RGBA", (int(620 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    d.rectangle((x0 + 12 * s, top + 110 * s, x1 - 12 * s, bot - 30 * s), fill=liquid)
    rr = random.Random(5)
    for _ in range(28):
        x, y = rr.uniform(140, 420) * s, rr.uniform(300, 820) * s; r = rr.uniform(5, 11) * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(min(255, c + 50) for c in liquid))
    for k in range(7):
        cx = (130 + k * 50) * s; d.ellipse((cx - 50 * s, top + 40 * s, cx + 50 * s, top + 150 * s), fill=FOAM)
    d.rectangle((x0 + 10 * s, top + 70 * s, x1 - 10 * s, top + 120 * s), fill=FOAM)
    if garnish:
        from bold import art_wheel
        w = art_wheel(*garnish, r=95, seg=8, seed=3); w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
        L_.alpha_composite(w.rotate(-20, expand=True), (int(330 * s), int(70 * s))); d = ImageDraw.Draw(L_)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 160 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    if shot:
        a0, a1, t0, b0 = 380 * s, 590 * s, 600 * s, 880 * s
        d.polygon([(a0 + 12 * s, t0 + 70 * s), (a1 - 12 * s, t0 + 70 * s), (a1 - 28 * s, b0 - 40 * s), (a0 + 28 * s, b0 - 40 * s)], fill=(206, 128, 44))
        d.rectangle((a0 + 26 * s, b0 - 44 * s, a1 - 26 * s, b0), fill=(240, 228, 210))
        d.line([(a0, t0), (a0 + 26 * s, b0), (a1 - 26 * s, b0), (a1, t0)], fill=CREAM, width=int(10 * s))
        d.ellipse((a0, t0 - 16 * s, a1, t0 + 16 * s), outline=CREAM, width=int(8 * s))
    return L_


LIME = ((70, 110, 35), (150, 196, 70), (205, 228, 140)); LEMON = ((236, 200, 30), (252, 232, 120), (255, 246, 190))
g = [beer(RADL, LEMON), beer((226, 170, 60), LIME), beer(BEER), beer((214, 140, 36), shot=True)]
names = ["RADLER", "CHELADA", "BİRA", "BOILERMAKER"]
TXT = ("Radler'de biranın yarısı gazoz, alkol de yarıya iner. Chelada'da biraya sadece lime ve tuz eklenir, bira gibi kalır. "
       "Boilermaker'da biranın yanına viski gelir; viski arttıkça hızla sertleşir.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%2,5", "%4", "%5", "%6-9"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("BİRALI İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "BOILERMAKER, RADLER'İN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=53, extra_w=60)
    M = 10.0
    rows = [(1, g[0], "RADLER", "YAKLAŞIK %2,5 ALKOL", 2.5 / M, "Bira ve gazoz, yarı yarıya. Almanların bisikletçi içkisi."),
            (2, g[1], "CHELADA", "YAKLAŞIK %4 ALKOL", 4.3 / M, "Bira, lime suyu, bardak kenarında tuz. Meksika usulü."),
            (3, g[2], "BİRA", "YAKLAŞIK %5 ALKOL", 5.0 / M, "Lager ya da pilsen. Çoğu şişe bira bu civarda."),
            (4, g[3], "BOILERMAKER", "YAKLAŞIK %6-9 ALKOL", 7.5 / M, "Bira ve yanında viski. Viski arttıkça sertleşir.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
