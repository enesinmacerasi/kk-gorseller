"""SIRALAMA #57 (TARİF, 31 Aralık 12:30): GAZOZLU İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu bardak x1.10; şarap %13-13,5, viski %40):
Radler: %5 lager + gazoz yarı yarıya -> %2,5 (#53; en.wikipedia.org/wiki/Shandy) ·
Tinto de Verano: en.wikipedia.org/wiki/Tinto_de_verano '1 part of table red wine and 1 part soda', buzlu; saveur.com/article/recipes/tinto-de-verano
3/4 su bardağı kırmızı şarap + 3/4 limonlu gazoz, yarısı buzlu bardak -> 13-13,5 x 0,5 / 1,10 = %5,9-6,1 => ~%6 ·
Paloma ~%12 (#43: %11,7; #49) ·
Viski zencefilli gazoz: acouplecooks.com/whiskey-ginger 2 oz viski + 3-4 oz zencefilli gazoz, buzlu -> 80/(5x1,1)=%14,5, 80/(6x1,1)=%12,1;
sugarandcharm.com/whiskey-and-ginger-ale 1,5 oz + 4 oz + 1 oz lime, buzlu -> 60/(6,5x1,1)=%8,4; whiskyadvocate.com/whiskey-ginger-cocktail-recipe
1,5 oz, buzlu highball, üstü zencefilli gazoz (~4 oz) -> %9,9 => ~%10-15 (gazozun miktarına göre; orta değer ~%12,5).
Kanca: 10-15 / 2,5 = 4-6 -> 'VİSKİ ZENCEFİL, RADLER'İN 4-6 KATI SERT.'"""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_votka import art_tall
from rk_bira import beer
from kk4 import art_wineglass
from kk7 import art_paloma
OUT = "/home/claude/kk-gorseller/gazozlular-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5
LEMON_W = ((246, 214, 40), (255, 240, 150), (255, 248, 196))

g = [beer((240, 206, 110), LEMON_W), art_wineglass((120, 26, 40), orange=True, ice=True), art_paloma(), art_tall((214, 150, 70), "lime")]
names = ["RADLER", "TINTO DE VERANO", "PALOMA", "VİSKİ ZENCEFİL"]
TXT = ("Radler'de bira gazozla yarı yarıya seyrelir. Tinto de Verano'da kırmızı şarap gazozla yarıya iner. Paloma ve viski zencefilde "
       "ise sert içkinin üstüne gazoz eklenir; gazoz azaldıkça sertleşir. Yani bardağın ne kadarı gazoz, o kadar hafif.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%2,5", "%6", "%12", "%10-15"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("GAZOZLU İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "VİSKİ ZENCEFİL, RADLER'İN 4-6 KATI SERT.", g, names, OUT + "01.jpg", series=57, extra_w=60)
    M = 16.0
    rows = [(1, g[0], "RADLER", "YAKLAŞIK %2,5 ALKOL", 2.5 / M, "Bira ve limonlu gazoz, yarı yarıya."),
            (2, g[1], "TINTO DE VERANO", "YAKLAŞIK %6 ALKOL", 6.0 / M, "Kırmızı şarap ve limonlu gazoz, bol buzla."),
            (3, g[2], "PALOMA", "YAKLAŞIK %12 ALKOL", 11.7 / M, "Tekila, lime, bir tutam tuz, üstüne greyfurtlu gazoz."),
            (4, g[3], "VİSKİ ZENCEFİL", "YAKLAŞIK %10-15 ALKOL", 12.5 / M, "Viski, buz, üstüne zencefilli gazoz. Gazoz azaldıkça sertleşir.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
