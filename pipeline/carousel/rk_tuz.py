"""SIRALAMA #59 (TARİF, 2 Ocak 2027 12:30): TUZLU İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu bardak x1.10, çalkalanan x1.27):
Chelada: 330 bira %5 + 20 lime, buzlu x1.10 -> %4,3 (#42/#53) · Paloma: IBA 50 tekila + 5 lime + tuz + 100 greyfurt gazozu x1.10 -> %11,7 (#43) ·
Salty Dog: en.wikipedia.org/wiki/Salty_dog_(cocktail) 2 oz votka/cin + 4 oz greyfurt suyu, buzlu, tuzlu kenar -> 0,8/(6x1,10) = %12,1;
diffordsguide.com/cocktails/recipe/1735/salty-dog '14% alc./vol.' => ~%12-14 ·
Margarita: IBA 50 tekila + 20 portakal likörü + 15 lime x1.27 -> %25,9 (#28).
Kanca: 25,9 / 4,3 = 6,0 -> 'MARGARITA, CHELADA'NIN 6 KATI SERT.'"""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_bira import beer
import kk7
from kk7 import art_paloma, art_margarita
OUT = "/home/claude/kk-gorseller/tuzlular-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5
LIME = ((70, 110, 35), (150, 196, 70), (205, 228, 140))

pal = art_paloma()
kk7.PALOMA = (250, 196, 150)  # Salty Dog: greyfurt suyu (gazozsuz, daha açık ve opak)
dog = art_paloma()
kk7.PALOMA = (244, 138, 130)
g = [beer((226, 170, 60), LIME), pal, dog, art_margarita()]
names = ["CHELADA", "PALOMA", "SALTY DOG", "MARGARITA"]
TXT = ("Chelada'da biraya sadece lime ve tuz eklenir. Paloma ve Salty Dog'da sert içkinin üstüne bol greyfurt gazozu ya da "
       "greyfurt suyu gelir. Margarita'da tekilaya sadece portakal likörü ve lime eklenir; bu yüzden listenin en serti.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%4", "%12", "%12-14", "%26"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("TUZLU İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "MARGARITA, CHELADA'NIN 6 KATI SERT.", g, names, OUT + "01.jpg", series=59, extra_w=60)
    M = 28.0
    rows = [(1, g[0], "CHELADA", "YAKLAŞIK %4 ALKOL", 4.3 / M, "Bira, lime suyu, bardağın kenarında tuz."),
            (2, g[1], "PALOMA", "YAKLAŞIK %12 ALKOL", 11.7 / M, "Tekila, lime, tuz, greyfurt gazozu."),
            (3, g[2], "SALTY DOG", "YAKLAŞIK %12-14 ALKOL", 13.0 / M, "Votka (aslı cin) ve greyfurt suyu, tuzlu kenarlı bardakta."),
            (4, g[3], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila, portakal likörü, lime suyu, tuzlu kenar.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
