"""SIRALAMA #48 (TARİF, 22 Aralık 12:30): LİKÖRLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK.
Enes, 21 Aralık: MARKA ADI YOK; Baileys yerine "krema likörü". Şişedeki alkol, likör çeşidine göre (marka ve ülkeye göre değişir; karekod.org/blog/likor-cesitleri):
Krema likörü %15-17 (shot sıralaması #47 kaynağı mashed.com/328925: en bilineni %17) · Kahve likörü ~%20 (freefoodtips.com/liqueurs-alcohol-percentage-content;
thehomecocktail.club/alcohol-database; bazı ülkelerde %16) · Amaretto (badem likörü) %20-28 (karekod.org/blog/likor-cesitleri; thehomecocktail.club; freefoodtips %21-28) ·
Sambuca (anasonlu) %38-42 (karekod 'yaklaşık %38'; freefoodtips 'starts from 38%'; thehomecocktail.club %38-42). Kanca: 38/17 = 2,2.
Elenen: limoncello %25-30 (amaretto ile çakışır), portakal likörü (triple sec %15-40, çok değişken)."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_bottle
OUT = "/home/claude/kk-gorseller/likorler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_bottle((236, 222, 196), glass=(150, 110, 70), label="KREMA", cap=(40, 30, 26), h=640),
     art_bottle((58, 30, 20), glass=(70, 44, 30), label="KAHVE", cap=(214, 180, 60), h=640),
     art_bottle((176, 84, 24), glass=(196, 110, 40), label="BADEM", cap=(40, 30, 26), h=640, round_=True),
     art_bottle((226, 236, 240), glass=(200, 226, 236), label="ANASON", cap=(30, 30, 30), h=640)]
names = ["KREMA LİKÖRÜ", "KAHVE LİKÖRÜ", "AMARETTO", "SAMBUCA"]
VALS = (17, 20, 28, 40)
LBL = ("%17", "%20", "%20-28", "%38+")
def on_bar(a, abv, txt):
    """kapak: şişe, alkol oranı kadar yüksek kırmızı sütunun üstünde"""
    s = S; h = int(560 * s * abv / 40); cw = 700 * s; L = Image.new("RGBA", (cw, a.height + h - 30 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((cw / 2 - 200 * s, a.height - 40 * s, cw / 2 + 200 * s, L.height), fill=ACC); L.alpha_composite(a, (int(cw / 2 - a.width / 2), 0))
    f = F(BEBAS, 190 if len(txt) < 5 else 140); d = ImageDraw.Draw(L); w = d.textlength(txt, font=f); d.text((cw / 2 - w / 2, a.height + 20 * s), txt, font=f, fill=(255, 246, 232))
    return L


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "TATLI DİYE HAFİF SANMA", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 40)
    txt = ("Likörlerin hepsi şekerli, ama alkolleri çok farklı. Krema ve kahve likörleri şaraptan biraz sert. "
           "Anasonlu sambuca ise tatlı olmasına rağmen neredeyse votka kadar sert: %38-42.")
    for j, ln in enumerate(wrap(d, txt, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (340 + j * 56) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%17", "%20", "%20-28", "%38+"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("LİKÖRLER:", "EN HAFİFTEN EN SERTE", "hepsi tatlı, ama şişede ne kadar alkol var?", "SAMBUCA, KREMA LİKÖRÜNÜN 2 KATINDAN SERT.",
               [on_bar(a, v, x) for a, v, x in zip(g, VALS, LBL)], names, OUT + "01.jpg", series=48, extra_w=60)
    M = 44.0
    rows = [(1, g[0], "KREMA LİKÖRÜ", "YAKLAŞIK %15-17 ALKOL", 17 / M, "Krema ve viski. Yumuşacık içilir ama şaraptan biraz sert."),
            (2, g[1], "KAHVE LİKÖRÜ", "YAKLAŞIK %16-20 ALKOL", 20 / M, "White Russian ve Espresso Martini'nin tatlısı. Ülkeye göre %16-20."),
            (3, g[2], "AMARETTO", "YAKLAŞIK %20-28 ALKOL", 26 / M, "Badem aromalı İtalyan likörü. Çeşidine göre %20 ile %28 arası."),
            (4, g[3], "SAMBUCA", "YAKLAŞIK %38-42 ALKOL", 40 / M, "Anasonlu İtalyan likörü. Tatlı ama neredeyse votka kadar sert.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
