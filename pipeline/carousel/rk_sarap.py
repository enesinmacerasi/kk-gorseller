"""SIRALAMA #50 (TARİF, 24 Aralık 12:30): ŞARAPLI İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi): Kalimotxo eşit ölçü kırmızı şarap + kola (saveur.com/article/recipes/kalimotxo 'Equal parts';
winetraveler.com kalimotxo-recipe '50/50 ... over ice'), şarap %13,5 -> %6,75, buzlu bardak x1.10 -> %6,1 · Beyaz şarap ~%11-13 (themanual.com
what-is-alcohol-content-red-and-white-wine; masterclass.com 'red wines tend to have more alcohol than white wines') · Kırmızı şarap ~%12-15,
ort. %13,5 (themanual.com; winespectator.com dry table wine 12-14) · Porto ~%20 (winespectator.com/articles/wine-tip-dr-vinnys-port-primer-44198
'around 20 percent'; masterclass.com fortified 15,5-25). Kanca: 20/6,1 = 3,3 -> '3 katından sert'.
23 Aralık 21:00 Reels 62 (Terremoto, şarap) ve 15:30 Reels 60 (kırmızı şarap) ile bağlantılı."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
import inspect, kk4
_src = inspect.getsource(kk4.art_wineglass).replace("def art_wineglass(", "def art_wine(")
_i = _src.index("    for _ in range(70):"); _j = _src.index("    d.ellipse(bowl, outline")
exec(_src[:_i] + _src[_j:], kk4.__dict__); art_wine = kk4.art_wine
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/sarapli-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_tall((90, 22, 34), garnish="lemon"), art_wine((240, 222, 140), orange=False, ice=False),
     art_wine((140, 18, 44), orange=False, ice=False), art_wine((110, 30, 30), k=.75, orange=False, ice=False)]
names = ["KALIMOTXO", "BEYAZ ŞARAP", "KIRMIZI ŞARAP", "PORTO"]
TXT = ("Kalimotxo'da bardağın yarısı kola, üstüne buz. Üzümde şeker ne kadar çoksa mayalanınca o kadar alkol çıkar; "
       "beyaz şarap genelde kırmızıdan biraz hafiftir. Porto'ya mayalanırken üzüm brendisi katılır; hem tatlı hem sert kalır.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%6", "%12", "%13,5", "%20"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("ŞARAPLI İÇKİLER:", "EN HAFİFTEN EN SERTE", "hepsinde şarap var: bardakta ne kadar alkol var?",
               "PORTO, KALIMOTXO'NUN 3 KATINDAN SERT.", g, names, OUT + "01.jpg", series=50, extra_w=60)
    M = 22.0
    rows = [(1, g[0], "KALIMOTXO", "YAKLAŞIK %6 ALKOL", 6.1 / M, "Kırmızı şarap ve kola, buzlu uzun bardakta. Bardağın yarısı kola olunca alkol yarıya iner."),
            (2, g[1], "BEYAZ ŞARAP", "YAKLAŞIK %11-13 ALKOL", 12.0 / M, "Sofra şarabı. Beyazlar genelde kırmızılardan biraz hafiftir."),
            (3, g[2], "KIRMIZI ŞARAP", "YAKLAŞIK %12-15 ALKOL", 13.5 / M, "Sofra şarabı, ortalama %13,5 civarı. Gövdeli kırmızılar daha da yukarı çıkar."),
            (4, g[3], "PORTO", "YAKLAŞIK %20 ALKOL", 20.0 / M, "Portekiz'in tatlı şarabı. Mayalanırken üzüm brendisi katılır, küçük kadehte içilir.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
