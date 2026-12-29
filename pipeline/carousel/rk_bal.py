"""SIRALAMA #56 (TARİF, 30 Aralık 12:30): BALLI İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur. Paylaşımda ölçü YOK, marka YOK.
Hesap (Python, önceki SIRALAMA yöntemi; çalkalanan +%27 su; bira %5, cin/viski %40, burbon %40-45):
Ballı sıcak bira (grzane piwo): theculturetrip.com/europe/poland/articles/what-exactly-is-grzane-piwo-polands-hot-beer 500 ml bira + 3 yk bal
+ 1 portakal suyu (~80 ml) -> 25/625 = %4,0; polonist.com/polish-mulled-beer-grzaniec 450-500 ml bira + 1/4 portakal + 1 yk bal + 2 sarı + şeker
-> 25/570 = %4,4 => ~%4 (ısıtınca biraz azalır) · Hot Toddy ~%7-15 (#51: cookieandkate %7,2; diffordsguide/987 %14,8) ·
Bee's Knees: diffordsguide.com/cocktails/recipe/2144 '16.91% alc./vol.'; punchdrink.com/recipes/bees-knees 2 oz cin + 3/4 limon + 3/4 bal şurubu,
x1.27 -> 24/133,4 = %18,0 => ~%17-18 · Gold Rush: diffordsguide.com/cocktails/recipe/3629 + vinepair.com/cocktail-recipe/the-gold-rush-recipe
2 oz burbon + 3/4 limon + 3/4 bal şurubu, çalkalanır, buzlu bardağa: x1.27 -> %40 ile 18,0, %45 ile 20,2 => ~%18-20.
Kanca: 18-20 / 4 = 4,5-5 -> 'Gold Rush, ballı sıcak biranın 4 katından sert'."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_coupe, art_rocks
from rk_sicak import mug
OUT = "/home/claude/kk-gorseller/ballilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [mug((214, 136, 36), False), mug((206, 140, 56), False), art_coupe((240, 226, 150)), art_rocks((226, 170, 80), peel=True)]
names = ["SICAK BİRA", "HOT TODDY", "BEE'S KNEES", "GOLD RUSH"]
TXT = ("Ballı sıcak birada alkol biranın kendisinden gelir, portakal ve bal onu biraz daha hafifletir. Hot Toddy'de viski sıcak suyla "
       "seyrelir. Bee's Knees ve Gold Rush'ta ise sert içkinin yanına sadece limon ve bal şurubu gelir; viskili olan bir tık daha serttir.")


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 38)
    for j, ln in enumerate(wrap(d, TXT, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (330 + j * 52) * S), ln, font=fn, fill=INKd)
    for i, (gl, v) in enumerate(zip(g, ("%4", "%7-15", "%17-18", "%18-20"))):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 300 + i * 20)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("BALLI İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "GOLD RUSH, BALLI SICAK BİRANIN 4 KATINDAN SERT.", g, names, OUT + "01.jpg", series=56, extra_w=60)
    M = 22.0
    rows = [(1, g[0], "BALLI SICAK BİRA", "YAKLAŞIK %4 ALKOL", 4.0 / M, "Bira, bal, portakal, karanfil, tarçın; kısık ateşte ısıtılır."),
            (2, g[1], "HOT TODDY", "YAKLAŞIK %7-15 ALKOL", 11.0 / M, "Viski, bal, limon, sıcak su. Su azaldıkça sertleşir."),
            (3, g[2], "BEE'S KNEES", "YAKLAŞIK %17-18 ALKOL", 17.5 / M, "Cin, limon suyu, bal şurubu; buzla çalkalanır."),
            (4, g[3], "GOLD RUSH", "YAKLAŞIK %18-20 ALKOL", 19.0 / M, "Viski, limon suyu, bal şurubu; buzlu bardakta.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
