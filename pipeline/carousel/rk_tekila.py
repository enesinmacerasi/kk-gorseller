"""SIRALAMA #49 (TARİF, 23 Aralık 12:30): TEKİLALI KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK, marka YOK.
Hesap önceki SIRALAMA kayıtlarıyla aynı (posted.json rankings): Tequila Sunrise IBA 45 tekila + 90 portakal + 15 grenadin, buzlu bardak x1.10
-> 18/165 = %10,9 (#42) · Paloma IBA 50 tekila + 5 lime + 100 greyfurt gazozu x1.10 -> 20/170,5 = %11,7 (#43) · Margarita IBA 50/20/15 x1.27
-> %25,9 (#28) · Sek tekila %38-40 (karekod.org/blog/tekila-alkol-oranlari, #47). Kanca: 25,9/10,9 = 2,4 -> '2 katından sert'.
22 Aralık 15:30 Reels 57 (Tequila Sunrise) ile bağlantılı."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk7 import art_margarita, art_paloma
from ts import art_ts
from rk_shot import art_shot
OUT = "/home/claude/kk-gorseller/tekilalilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_ts(False), art_paloma(), art_margarita(), art_shot((240, 226, 170), garnish=((96, 160, 40), (190, 226, 110), (220, 240, 160)))]
names = ["TEQUILA SUNRISE", "PALOMA", "MARGARITA", "SEK TEKİLA"]
TXT = ("Tequila Sunrise ve Paloma'da tekila bol portakal suyu ya da greyfurt gazozuyla seyrelir. "
       "Margarita'da ise tekilaya portakal likörü eklenir, yanında sadece biraz lime var. Sek tekila şişedeki hâliyle.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 40)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (340 + j * 56) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%11", "%12", "%26", "%38+"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("TEKİLALI KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "hepsinde tekila var: bardakta ne kadar alkol var?",
               "MARGARITA, TEQUILA SUNRISE'IN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=49, extra_w=60)
    M = 44.0
    rows = [(1, g[0], "TEQUILA SUNRISE", "YAKLAŞIK %11 ALKOL", 10.9 / M, "Tekila ve portakal suyu, en son grenadin; buzlu uzun bardakta. Portakal suyu tekilayı seyreltir."),
            (2, g[1], "PALOMA", "YAKLAŞIK %12 ALKOL", 11.7 / M, "Tekila, taze lime, bir tutam tuz; üstüne greyfurt gazozu. Meksika'nın gözdesi."),
            (3, g[2], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila, portakal likörü ve taze lime; buzla çalkalanır. İki sert içki bir arada."),
            (4, g[3], "SEK TEKİLA", "YAKLAŞIK %38-40 ALKOL", 39.0 / M, "Shot bardağında, şişedeki hâliyle. Çeşidine göre yaklaşık %38-40.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
