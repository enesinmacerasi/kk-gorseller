"""Reels kapanış sahnesi – yılbaşı kampanyası: gönderilerin final afişi (Enes: link yazısı değil afiş; süs değil okura fayda).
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


POSTER = Image.open("/home/claude/book/assets/afis_reels.jpg").convert("RGBA")
_pw = 940; POSTER = POSTER.resize((_pw, int(POSTER.height * _pw / POSTER.width)), Image.LANCZOS)


def cta_yilbasi(img, lt):
    """Reels kapanışı = gönderilerin final afişi (kk_yilbasi.promo_page, sayfa numarasız): fayda + kitap + 49,90 TL"""
    k = _ease(lt / .45)
    y = int(250 + (1 - k) * 160)
    sh = Image.new("RGBA", POSTER.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, int(170 * k)), (0, 0), POSTER); sh = sh.filter(ImageFilter.GaussianBlur(24))
    p = POSTER.copy(); p.putalpha(int(255 * k))
    img.alpha_composite(sh, ((1080 - _pw) // 2 + 18, y + 26)); img.alpha_composite(p, ((1080 - _pw) // 2, y))
