"""Reels kapanış sahnesi – yılbaşı kampanyası: 'YILBAŞINA ÖZEL YENİ E-KİTAP' + Kalabalığa Kokteyl kapağı + SADECE 49,90 TL + ürün linki.
Kullanım: from reel_cta import cta_yilbasi; cta_yilbasi(img, lt)   (img 1080x1920 RGBA, lt = sahnenin başından beri saniye)"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kk import BEBAS, FIRA

CREAM = (246, 234, 214); INK = (34, 24, 20); GOLD = (246, 196, 84); GREEN = (150, 196, 70)
URL = "shopier.com/konusankokteyller/53810127"
B = lambda s: ImageFont.truetype(BEBAS, s); FI = lambda s: ImageFont.truetype(FIRA, s)
_cv = Image.open("/home/claude/book/assets/cover_kalabalik.jpg").convert("RGBA")
_h = 760; _w = int(_cv.width * _h / _cv.height)
BOOK = Image.new("RGBA", (_w + 16, _h), (0, 0, 0, 0))
ImageDraw.Draw(BOOK).rectangle((0, 0, 16, _h), fill=(10, 46, 36))
BOOK.alpha_composite(_cv.resize((_w, _h), Image.LANCZOS), (16, 0))
BOOK = BOOK.rotate(-4, expand=True, resample=Image.BICUBIC)


def _tag(R=170):
    st = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=GREEN); sd.ellipse((c - R + 12, c - R + 12, c + R - 12, c + R - 12), outline=INK, width=4)
    k = R / 172
    for t, fs, yy in (("SADECE", 40, -100), ("49,90", 118, -62), ("TL", 56, 52)):
        f = B(int(fs * k)); sd.text((c - sd.textlength(t, font=f) / 2, c + yy * k), t, font=f, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


TAG = _tag()


def _ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def _ctext(d, y, t, f, col, maxw=1000):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    d.text((540 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def cta_yilbasi(img, lt):
    d = ImageDraw.Draw(img)
    _ctext(d, 200, "YILBAŞINA ÖZEL", B(110), CREAM)
    _ctext(d, 310, "YENİ E-KİTAP ÇIKTI", B(128), GOLD)
    k = _ease(lt / .45); off = int((1 - k) * 800)
    bx, by = 110 - off, 470
    sh = Image.new("RGBA", BOOK.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), BOOK); sh = sh.filter(ImageFilter.GaussianBlur(20))
    img.alpha_composite(sh, (bx + 20, by + 28)); img.alpha_composite(BOOK, (bx, by))
    if lt > .5:
        ks = min(1.0, .6 + .4 * _ease((lt - .5) / .25)) * (1 + .06 * max(0, math.sin((lt - .5) * 10)) * (lt < 1.1))
        st = TAG.resize((int(TAG.width * ks), int(TAG.height * ks)), Image.LANCZOS)
        img.alpha_composite(st, (int(830 - st.width / 2), int(1000 - st.height / 2)))
    d = ImageDraw.Draw(img)
    if lt > .8:
        lines = [("Kalabalığa Kokteyl: 50 tarif, hepsi 10 kişilik.", CREAM, FI(44)), ("Linki profilin açıklama kısmında:", CREAM, FI(44)), (URL, GOLD, FI(46))]
        for i, (ln, col, f) in enumerate(lines):
            while d.textlength(ln, font=f) > 1000: f = FI(f.size - 2)
            d.text((540 - d.textlength(ln, font=f) / 2, 1290 + i * 64), ln, font=f, fill=col)
