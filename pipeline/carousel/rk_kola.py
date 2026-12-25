"""SIRALAMA #52 (TARİF, 26 Aralık 12:30): KOLALI İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu bardak x1.10, çalkalanan x1.27): Kalimotxo %6,1 (#50: eşit ölçü şarap %13,5 + kola) ·
Cuba Libre %10,1 (#39: IBA 50 rom + 120 kola + 10 lime x1.10) · Viski kola %10,7 (#37: 50 viski + 120 kola x1.10; 1:2 %12,1, 1:3 %9,1) ·
Long Island Iced Tea: diffordsguide.com/cocktails/recipe/1190 '11.44% alc./vol.' (2 fl oz kola); masterclass.com how-to-make-a-long-island-
iced-tea-cocktail 4 x 1/2 oz içki + 1/4 oz portakal likörü + 1/4 oz limon + 'splash of cola' (~1 oz), çalkalama x1.27 -> %20,2 => ~%11-20
(kolanın miktarına göre). Kanca: viski kola 10,7 / Kalimotxo 6,1 = 1,75 -> 'neredeyse 2 katı'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/kolali-ickiler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

COLA = (70, 26, 18)
g = [art_tall((96, 24, 30), "lemon"), art_tall(COLA, "lime"), art_tall((88, 40, 20), "lemon"), art_tall((120, 56, 30), "lemon")]
names = ["KALIMOTXO", "CUBA LIBRE", "VİSKİ KOLA", "LONG ISLAND"]
TXT = ("Kalimotxo'da kolaya şarap katılır, şarap zaten hafiftir. Cuba Libre ile viski kolada bardağın çoğu kola; içkiyi artırdıkça "
       "sertleşir. Long Island'da beş ayrı içki var, kola sadece üstüne eklenir; ne kadar az kola, o kadar sert.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%6", "%10", "%11", "%11-20"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("KOLALI İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "VİSKİ KOLA, KALIMOTXO'NUN NEREDEYSE 2 KATI SERT.", g, names, OUT + "01.jpg", series=52, extra_w=60)
    M = 22.0
    rows = [(1, g[0], "KALIMOTXO", "YAKLAŞIK %6 ALKOL", 6.1 / M, "Kırmızı şarap ve kola, yarı yarıya. Şarap zaten hafif."),
            (2, g[1], "CUBA LIBRE", "YAKLAŞIK %10 ALKOL", 10.1 / M, "Rom, kola, lime. Bardağın çoğu kola, üstüne buz."),
            (3, g[2], "VİSKİ KOLA", "YAKLAŞIK %11 ALKOL", 10.7 / M, "Viski ve kola. Viskiyi artırdıkça hızla sertleşir."),
            (4, g[3], "LONG ISLAND ICED TEA", "YAKLAŞIK %11-20 ALKOL", 15.5 / M, "Beş ayrı içki, üstüne biraz kola. Kola azaldıkça sertleşir.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
