"""SIRALAMA #51 (TARİF, 25 Aralık 12:30): SICAK İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buz yok): Krema likörlü sıcak çikolata, krema likörü %17 (mashed.com/328925, #47):
saveur.com Irish-Hot-Chocolate 1 cup süt + 2 yk likör -> %1,9; bakingmischief.com 3/4 cup süt + 1 yk su + 2 oz likör -> %4,0;
jerseygirlcooks.com 1 cup süt + 2 oz likör -> %3,4 => ~%2-4 · Irish Coffee IBA 50 viski + 120 kahve + 50 krema -> %9,1 (#36) ·
Sıcak şarap: winesofgermany.com mulled wine 'at least 7% vol. and less than 14.5% vol.' (su eklenmez); cyalcohol.com hazır 8,5-12 -> ~%8-12 ·
Hot Toddy: cookieandkate.com 3/4 cup su + 1,5 oz viski + bal + limon -> %7,2; diffordsguide.com/987 1,5 oz viski + 2 oz kaynar su
(+limon, şuruplar; en az 14,2 g alkol) -> %14,8 => ~%7-15 (suyun miktarına göre). Kanca: sıcak şarap ~%10 / çikolata ~%3 = 3,2 -> '3 katı'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
import kk8
OUT = "/home/claude/kk-gorseller/sicak-ickiler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5


def mug(col, cream):
    old = kk8.COFFEE; kk8.COFFEE = col; L = kk8.art_irish(cream=cream); kk8.COFFEE = old; return L


g = [mug((110, 62, 36), True), mug(kk8.COFFEE, True), mug((140, 20, 40), False), mug((206, 140, 56), False)]
names = ["SICAK ÇİKOLATA", "IRISH COFFEE", "SICAK ŞARAP", "HOT TODDY"]
TXT = ("Krema likörü zaten hafiftir, kupanın çoğu da sıcak süt. Irish Coffee'de viski kahveyle, Hot Toddy'de sıcak suyla seyrelir; "
       "su azaldıkça sertleşir. Sıcak şaraba su katılmaz, şarabın kendi alkolü kalır.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%2-4", "%9", "%8-12", "%7-15"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("SICAK İÇKİLER:", "EN HAFİFTEN EN SERTE", "kışın içi ısıtanlar: kupada ne kadar alkol var?",
               "SICAK ŞARAP, KREMA LİKÖRLÜ SICAK ÇİKOLATANIN 3 KATI SERT.", g, names, OUT + "01.jpg", series=51, extra_w=60)
    M = 16.0
    rows = [(1, g[0], "SICAK ÇİKOLATA", "YAKLAŞIK %2-4 ALKOL", 3.0 / M, "Krema likörlü hâli. Likör zaten hafif, kupanın çoğu sıcak süt."),
            (2, g[1], "IRISH COFFEE", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Sıcak kahve, esmer şeker, viski; üstte krema. Viski kahveyle seyrelir."),
            (3, g[2], "SICAK ŞARAP", "YAKLAŞIK %8-12 ALKOL", 10.0 / M, "Baharatla ısıtılan şarap. Su katılmaz, şarabın kendi alkolü kalır."),
            (4, g[3], "HOT TODDY", "YAKLAŞIK %7-15 ALKOL", 11.0 / M, "Viski, bal, limon, sıcak su. Bol suyla hafif, az suyla şaraptan sert.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
