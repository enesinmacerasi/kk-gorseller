"""SIRALAMA #54 (TARİF, 28 Aralık 12:30): SODALI İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; buzlu bardak x1.10): Spritzer: beyaz şarap %12; vinepair.com/wine-blog/the-guide-to-making-the-perfect-
wine-spritzer (çoğu tarif eşit, yazarlar 2/3 şarap) + masterclass.com/articles/wine-spritzer-recipe (buzlu; daha hafif için eşit) -> eşit %5,5,
2/3 şarap %7,3 => ~%5-7 (diffordsguide.com/cocktails/recipe/1862 buzsuz %10,24) · Viski soda (Japon usulü highball): tastingtable.com/1572155
1 1/2 oz viski + 4 1/2 oz soda -> %9,1; punchdrink.com/recipes/bar-goto-highball 1 1/4 + 4 oz -> %8,7 => ~%9 (thewhiskyexchange.com 50 ml +
~100 ml -> %12,1, daha az soda) · Votka soda: diffordsguide.com/cocktails/recipe/4280 2 fl oz + 5 fl oz '9% alc./vol.', bu yöntemle %10,4;
insanelygoodrecipes.com/vodka-soda-recipe 2 oz + 4-6 oz -> %9,1-12,1 => ~%10 · Tom Collins %10,9 (#31/#35: IBA 45/30/15 + 60 soda x1.10).
Kanca: 10,9 / 5,5-7,3 = 1,5-2,0 -> '2 katına kadar sert'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/sodalilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_tall((242, 230, 160), "lemon"), art_tall((226, 176, 96), "lemon"), art_tall((214, 230, 236), "lime"), art_tall((246, 238, 196), "lemon")]
names = ["SPRITZER", "VİSKİ SODA", "VOTKA SODA", "TOM COLLINS"]
TXT = ("Spritzer'da şarabın yanına bol soda gelir, şarap zaten hafiftir. Viski soda ve votka sodada bardağın çoğu soda; "
       "soda azaldıkça sertleşir. Tom Collins'te cin, limon ve şekerle gelir, soda sadece üstüne eklenir.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%5-7", "%9", "%10", "%11"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("SODALI İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "TOM COLLINS, SPRITZER'IN 2 KATINA KADAR SERT.", g, names, OUT + "01.jpg", series=54, extra_w=60)
    M = 14.0
    rows = [(1, g[0], "SPRITZER", "YAKLAŞIK %5-7 ALKOL", 6.3 / M, "Beyaz şarap ve soda, buzlu kadehte. Soda arttıkça hafifler."),
            (2, g[1], "VİSKİ SODA", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Japon usulü: bol buz, viski, üstüne bol soda."),
            (3, g[2], "VOTKA SODA", "YAKLAŞIK %10 ALKOL", 10.4 / M, "Votka, soda, biraz limon. Votkayı artırdıkça sertleşir."),
            (4, g[3], "TOM COLLINS", "YAKLAŞIK %11 ALKOL", 10.9 / M, "Cin, limon suyu, şeker şurubu, üstüne soda.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
