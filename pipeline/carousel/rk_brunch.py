"""SIRALAMA #58 (TARİF, 1 Ocak 12:30): BRUNCH İÇKİLERİ: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu x1.10):
Red Eye: bira %5 + domates suyu; domates suyu bardağın yarısı -> %2,5, dörtte biri -> %3,75 => ~%2,5-4 (en.wikipedia.org/wiki/Tomato_beer;
mashed.com/2283806/why-tomato-juice-belongs-in-beer; #85) ·
Mimosa ~%6 (#29/#41/#42/#55) · Bellini ~%8 (#29) ·
Bloody Mary: iba-world.com/iba-cocktail/bloody-mary 45 ml votka + 90 domates + 15 limon + worcestershire, acı sos, kereviz tuzu, karabiber,
buzla karıştırılır -> 18/(153x1,10) = %10,7; falstaff.com/en/recipes/cocktails/original-bloody-mary 30+60+10 -> %10,7 => ~%11.
Kanca: 10,7 / 3,75 = 2,9; 10,7 / 2,5 = 4,3 -> 'BLOODY MARY, RED EYE'IN 3-4 KATI SERT.'"""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_bira import beer
from kk3 import art_flute
from kk6 import art_bm
OUT = "/home/claude/kk-gorseller/brunch-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5
LEMON_W = ((246, 214, 40), (255, 240, 150), (255, 248, 196))

g = [beer((206, 70, 40), LEMON_W), art_flute((248, 168, 60), twist=False), art_flute((250, 196, 150), twist=False), art_bm()]
names = ["RED EYE", "MIMOSA", "BELLINI", "BLOODY MARY"]
TXT = ("Red Eye'da bira domates suyuyla seyrelir. Mimosa ve Bellini'de köpüklünün yanına portakal suyu ya da şeftali püresi gelir. "
       "Bloody Mary'de ise votkanın üstüne domates suyu ve limon eklenir; votka %40 olduğu için listenin en sertidir.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%2,5-4", "%6", "%8", "%11"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    import kk_formats as KF; _cut = KF.cutout
    KF.cutout = lambda img, g_, x, y, w, h: _cut(img, g_, x, y, w, min(h, 480))  # kapakta uzun flütler etikete değmesin
    rank_cover("BRUNCH İÇKİLERİ:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "BLOODY MARY, RED EYE'IN 3-4 KATI SERT.", g, names, OUT + "01.jpg", series=58, extra_w=60)
    KF.cutout = _cut
    M = 16.0
    rows = [(1, g[0], "RED EYE", "YAKLAŞIK %2,5-4 ALKOL", 3.2 / M, "Önce domates suyu, üstüne bira; bir tutam tuz, biraz limon."),
            (2, g[1], "MIMOSA", "YAKLAŞIK %6 ALKOL", 6.0 / M, "Şampanya ve portakal suyu, buzsuz."),
            (3, g[2], "BELLINI", "YAKLAŞIK %8 ALKOL", 8.0 / M, "Prosecco ve beyaz şeftali püresi."),
            (4, g[3], "BLOODY MARY", "YAKLAŞIK %11 ALKOL", 10.7 / M, "Votka, domates suyu, limon, worcestershire sosu, acı sos, kereviz tuzu, karabiber.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
