"""SIRALAMA #55 (TARİF, 29 Aralık 12:30): YILBAŞI SOFRASI İÇKİLERİ: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Ölçü YOK, marka YOK.
Değerler önceki SIRALAMA hesaplarından (aynı yöntem, buzun suyu dahil): Mimosa ~%6 (#29/#41/#42: köpüklü şarap + portakal suyu, buzsuz),
Sıcak şarap ~%8-12 (#51: winesofgermany.com yasal %7-14,5, su katılmaz; cyalcohol.com hazır %8,5-12), Kırmızı şarap ~%12-15 (#50:
themanual.com ort. %13,5, winespectator.com sofra şarabı 12-14), Sulu rakı ~%14-20 (#45: rakı %45, karekod.org; bardağın 1/3'ü ya da
1/2'si rakı, gerisi su ve buz). Kanca: 14-20 / 6 = 2,3-3,3 -> 'Mimosa'nın 2 katından sert'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk3 import art_flute
from kk4 import art_wineglass
from rk_bilinen import art_raki
from rk_sicak import mug
OUT = "/home/claude/kk-gorseller/yilbasi-sofrasi-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_flute((248, 168, 60), twist=False), mug((140, 20, 40), False), art_wineglass((140, 20, 44), orange=False, ice=False), art_raki()]
names = ["MIMOSA", "SICAK ŞARAP", "KIRMIZI ŞARAP", "SULU RAKI"]
TXT = ("Mimosa'da köpüklü şarabın yanına portakal suyu gelir, kadeh hafifler. Sıcak şaraba su katılmaz ama meyve ve baharatla yapılır. "
       "Kırmızı şarap olduğu gibi içilir. Rakı tek başına şarabın 3 katı serttir; su ve buzla bile listenin en sertidir.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%6", "%8-12", "%12-15", "%14-20"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    import kk_formats as _KF
    _cut = _KF.cutout
    _KF.cutout = lambda img, g_, x, y, w, h, *a, **k: _cut(img, g_, x, y, w, min(h, 470), *a, **k)   # kapakta uzun bardaklar kancaya değmesin
    rank_cover("YILBAŞI SOFRASI:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "SULU RAKI, MIMOSA'NIN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=55, extra_w=60)
    M = 20.0
    rows = [(1, g[0], "MIMOSA", "YAKLAŞIK %6 ALKOL", 6 / M, "Köpüklü şarap ve portakal suyu. Gece uzunsa hafiften başla."),
            (2, g[1], "SICAK ŞARAP", "YAKLAŞIK %8-12 ALKOL", 10 / M, "Şarap, meyve ve baharatla ısıtılır. Suyu yok, şarabın alkolü kalır."),
            (3, g[2], "KIRMIZI ŞARAP", "YAKLAŞIK %12-15 ALKOL", 13.5 / M, "Sofranın klasiği. Suyu, buzu yok; olduğu gibi içilir."),
            (4, g[3], "SULU RAKI", "YAKLAŞIK %14-20 ALKOL", 17 / M, "Su ve buzla bile şaraptan sert. Suyu azaldıkça sertleşir.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    _KF.cutout = _cut
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
