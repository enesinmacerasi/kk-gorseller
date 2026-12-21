"""SIRALAMA #48 (TARİF, 22 Aralık 12:30): LİKÖRLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK.
Şişedeki alkol oranları (marka ve ülkeye göre biraz değişir; karekod.org/blog/likor-cesitleri: 'markaya, çeşide ve satış yapılan ülkeye göre'):
Kahlúa %20 (freefoodtips.com/liqueurs-alcohol-percentage-content; thehomecocktail.club/alcohol-database; bazı ülkelerde %16) ·
Malibu %21 (freefoodtips; thehomecocktail.club) · Disaronno %28 (karekod.org/blog/likor-fiyatlari 'Disaronno Originale %28'; freefoodtips amaretto %21-28) ·
Cointreau %40 (karekod.org/blog/likor-cesitleri 'yaklaşık %40'; freefoodtips; thehomecocktail.club). Votka %40 -> kanca.
Elenen: Limoncello (%25-30, Disaronno ile çakışır), Sambuca (%38-42, Cointreau ile çakışır), Baileys/Jägermeister (21 Aralık shot sıralamasında vardı)."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_bottle
OUT = "/home/claude/kk-gorseller/likorler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_bottle((58, 30, 20), glass=(70, 44, 30), label="KAHVE", cap=(214, 180, 60), h=640),
     art_bottle((246, 246, 240), glass=(250, 250, 246), label="H. CEVİZİ", label_col=(214, 34, 44), cap=(30, 30, 30), h=640),
     art_bottle((176, 84, 24), glass=(196, 110, 40), label="BADEM", cap=(40, 30, 26), h=640, round_=True),
     art_bottle((226, 120, 30), glass=(214, 120, 40), label="PORTAKAL", cap=(30, 30, 30), h=640, round_=True)]
names = ["KAHLÚA", "MALIBU", "DISARONNO", "COINTREAU"]
VALS = (20, 21, 28, 40)


def on_bar(a, abv, txt):
    """kapak: şişe, alkol oranı kadar yüksek kırmızı sütunun üstünde"""
    s = S; h = int(560 * s * abv / 40); cw = 700 * s; L = Image.new("RGBA", (cw, a.height + h - 30 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((cw / 2 - 200 * s, a.height - 40 * s, cw / 2 + 200 * s, L.height), fill=ACC); L.alpha_composite(a, (int(cw / 2 - a.width / 2), 0))
    f = F(BEBAS, 190); d = ImageDraw.Draw(L); w = d.textlength(txt, font=f); d.text((cw / 2 - w / 2, a.height + 20 * s), txt, font=f, fill=(255, 246, 232))
    return L


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "TATLI DİYE HAFİF SANMA", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 40)
    txt = ("Likörlerin hepsi şekerli, ama alkolleri çok farklı. Kahve ve hindistan cevizi likörleri şaraptan biraz sert. "
           "Portakal likörü Cointreau ise tatlı olmasına rağmen votka kadar sert: %40.")
    for j, ln in enumerate(wrap(d, txt, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (340 + j * 56) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%20", "%21", "%28", "%40"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("LİKÖRLER:", "EN HAFİFTEN EN SERTE", "hepsi tatlı, ama şişede ne kadar alkol var?", "TATLI COINTREAU, VOTKA KADAR SERT.",
               [on_bar(a, v, f"%{v}") for a, v in zip(g, VALS)], names, OUT + "01.jpg", series=48, extra_w=60)
    M = 44.0
    rows = [(1, g[0], "KAHLÚA", "YAKLAŞIK %20 ALKOL", 20 / M, "Kahve likörü; bazı ülkelerde %16. White Russian ve Espresso Martini'nin tatlısı."),
            (2, g[1], "MALIBU", "YAKLAŞIK %21 ALKOL", 21 / M, "Hindistan cevizli rom likörü. Rom tabanlı ama romun yarısı kadar sert."),
            (3, g[2], "DISARONNO", "YAKLAŞIK %28 ALKOL", 28 / M, "Badem aromalı İtalyan amaretto'su. Amaretto'lar markaya göre %21-28."),
            (4, g[3], "COINTREAU", "YAKLAŞIK %40 ALKOL", 40 / M, "Portakal likörü. Margarita ve Cosmopolitan'ın içinde. Tatlı ama votka kadar sert.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
