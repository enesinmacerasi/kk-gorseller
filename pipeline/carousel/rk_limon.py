"""SIRALAMA #60 (TARİF, 3 Ocak 2027 12:30): LİMONLU İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA kayıtları, IBA; çalkalanan +%27 su, buzlu bardak +%10; cin/burbon/konyak/triple sec %40, köpüklü %12):
Tom Collins: IBA 45 cin + 30 limon + 15 şurup + 60 soda, x1.10 -> 18/165 = %10,9 (#31/#35) ·
French 75: IBA 30 cin + 15 limon + 15 şurup x1.27 + 60 köpüklü -> 19,2/136,2 = %14,1 (#29/#35) ·
Whiskey Sour: IBA 45 burbon + 25 limon + 20 şurup, x1.27 -> 18/114,3 = %15,7 (#31) ·
Sidecar: IBA 50 konyak + 20 triple sec + 20 limon, x1.27 -> 28/114,3 = %24,5 (#31).
Kanca: 24,5 / 10,9 = 2,25 -> 'SIDECAR, TOM COLLINS'İN 2 KATINDAN SERT.'"""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk3 import art_flute
from kk4 import art_collins
from kk5 import art_sour
from sc_art import art_sidecar
OUT = "/home/claude/kk-gorseller/limonlular-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_collins(), art_flute((240, 222, 150)), art_sour(), art_sidecar()]
names = ["TOM COLLINS", "FRENCH 75", "WHISKEY SOUR", "SIDECAR"]
TXT = ("Dördünde de taze limon var; farkı yanına gelen yapıyor. Tom Collins'te cin bol sodayla uzar, French 75'te köpüklü "
       "şarap hafifletir. Whiskey Sour'da sadece limon ve şurup var. Sidecar'da konyağa bir de portakal likörü girer; en serti o.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%11", "%14", "%16", "%24"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    import kk_formats as KF
    _cut = KF.cutout; KF.cutout = lambda img, gl, x, y, w, h: _cut(img, gl, x, y, w, min(h, 480))
    rank_cover("LİMONLU İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "SIDECAR, TOM COLLINS'İN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=60, extra_w=60)
    KF.cutout = _cut
    M = 28.0
    rows = [(1, g[0], "TOM COLLINS", "YAKLAŞIK %11 ALKOL", 10.9 / M, "Cin, taze limon suyu, şeker şurubu, soda."),
            (2, g[1], "FRENCH 75", "YAKLAŞIK %14 ALKOL", 14.1 / M, "Cin, taze limon suyu, şeker şurubu, köpüklü şarap."),
            (3, g[2], "WHISKEY SOUR", "YAKLAŞIK %16 ALKOL", 15.7 / M, "Burbon, taze limon suyu, şeker şurubu."),
            (4, g[3], "SIDECAR", "YAKLAŞIK %24 ALKOL", 24.5 / M, "Konyak, portakal likörü, taze limon suyu.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
