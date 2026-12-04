"""Reels kapanış sahnesi – yılbaşı kampanyası (Enes: süs yerine okura faydası vurgulansın): MİSAFİRLER GELMEDEN KOKTEYLLER HAZIR + 3 fayda + Kalabalığa Kokteyl + 49,90 TL + ürün linki.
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


BENEFITS = ["Her tarif 10 kişilik, tek sürahide", "Kaç bardak, ne kadar buz: hesabı hazır", "Hazırlık planı ve alışveriş listesi"]
SMALL = BOOK.resize((int(BOOK.width * .58), int(BOOK.height * .58)), Image.LANCZOS)
TAG_S = TAG.resize((int(TAG.width * .82), int(TAG.height * .82)), Image.LANCZOS)


def _check(d, cx, cy, r=30):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN)
    d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=INK, width=8, joint="curve")


def cta_yilbasi(img, lt):
    """fayda odaklı kapanış: MİSAFİRLER GELMEDEN KOKTEYLLER HAZIR + 3 fayda + kitap + 49,90 TL + ürün linki"""
    d = ImageDraw.Draw(img)
    _ctext(d, 200, "MİSAFİRLER GELMEDEN", B(112), CREAM)
    _ctext(d, 318, "KOKTEYLLER HAZIR.", B(140), GOLD)
    for i, t in enumerate(BENEFITS):
        if lt > .25 + i * .3:
            y = 520 + i * 100
            _check(d, 120, y + 28)
            f = FI(46)
            while d.textlength(t, font=f) > 860: f = FI(f.size - 2)
            d.text((170, y), t, font=f, fill=CREAM)
    if lt > 1.1:
        k = _ease((lt - 1.1) / .4); off = int((1 - k) * 700)
        bx, by = 150 - off, 860
        sh = Image.new("RGBA", SMALL.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), SMALL); sh = sh.filter(ImageFilter.GaussianBlur(16))
        img.alpha_composite(sh, (bx + 16, by + 22)); img.alpha_composite(SMALL, (bx, by))
    if lt > 1.4:
        ks = min(1.0, .6 + .4 * _ease((lt - 1.4) / .25))
        st = TAG_S.resize((int(TAG_S.width * ks), int(TAG_S.height * ks)), Image.LANCZOS)
        img.alpha_composite(st, (int(760 - st.width / 2), int(1080 - st.height / 2)))
    d = ImageDraw.Draw(img)
    if lt > 1.6:
        lines = [("Kalabalığa Kokteyl · 50 tarif · e-kitap", CREAM, FI(42)), ("Linki profilin açıklama kısmında:", CREAM, FI(42)), (URL, GOLD, FI(46))]
        for i, (ln, col, f) in enumerate(lines):
            while d.textlength(ln, font=f) > 1000: f = FI(f.size - 2)
            d.text((540 - d.textlength(ln, font=f) / 2, 1320 + i * 60), ln, font=f, fill=col)
