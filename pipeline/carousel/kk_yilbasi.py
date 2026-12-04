"""Yılbaşı kampanyası (Aralık 2026): 'Kalabalığa Kokteyl' e-kitabı (50 tarif, 49,90 TL).
python3 kk_yilbasi.py  ->  YB_bordo_09.jpg, YB_komur_09.jpg (gönderilerin 9. sayfası) + DUYURU_01..05.jpg (duyuru gönderisi).
Kitap kapağı: /home/claude/book/assets/cover_kalabalik.jpg ; örnek sayfalar: /home/claude/book/assets/kk_ornek_*.png"""
from kk7 import *
import kk

A = "/home/claude/book/assets/"
COVER = Image.open(A + "cover_kalabalik.jpg").convert("RGBA")
GREEN = (150, 196, 70)
URL = "shopier.com/konusankokteyller/53810127"


def head(img, P, label, num=None):
    d = ImageDraw.Draw(img)
    lw = wordmark(img, MX, 58 * S, 88 * S, *P["logo"])
    d.text((MX + lw + 30 * S, 82 * S), label, font=F(BEBAS, 44), fill=P["text"])
    if num:
        f = F(BEBAS, 44); d.text((W - MX - d.textlength(num, font=f), 73 * S), num, font=f, fill=P["num"])


def book(w, rot):
    h = int(COVER.height * w / COVER.width)
    b = Image.new("RGBA", (w + 26 * S, h), (0, 0, 0, 0))
    ImageDraw.Draw(b).rectangle((0, 0, 26 * S, h), fill=(10, 46, 36))
    b.alpha_composite(COVER.resize((w, h), Image.LANCZOS), (26 * S, 0))
    return b.rotate(rot, expand=True, resample=Image.BICUBIC)


def shadowed(img, L, x, y, op=170):
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, op), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(22 * S))
    img.alpha_composite(sh, (int(x + 22 * S), int(y + 30 * S))); img.alpha_composite(L, (int(x), int(y)))


def price_tag(R=170, col=GREEN, l1="SADECE", l2="49,90", l3="TL"):
    R = R * S
    st = Image.new("RGBA", (2 * R + 20 * S, 2 * R + 20 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=col)
    sd.ellipse((c - R + 12 * S, c - R + 12 * S, c + R - 12 * S, c + R - 12 * S), outline=INK, width=4 * S)
    k = R / (172 * S)
    for t, fs, yy in ((l1, 40, -100), (l2, 118, -62), (l3, 56, 52)):
        f_ = F(BEBAS, int(fs * k))
        sd.text((c - sd.textlength(t, font=f_) / 2, c + yy * k * S), t, font=f_, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


def promo_page(pal, out, num="9/9"):
    """9. sayfa (final afişi): okura faydası öne çıkar – MİSAFİRLER GELMEDEN KOKTEYLLER HAZIR + 3 fayda + kitap + 49,90 TL.
    Reels kapanışında da bu afiş kullanılır (reel_cta.py)."""
    P = PALETTES[pal]
    img = bg(P, 909); head(img, P, "KALABALIĞA KOKTEYL", num)
    big_stack(img, P, ["MİSAFİRLER GELMEDEN", "KOKTEYLLER HAZIR."], 160 * S, 120, {1})
    d = ImageDraw.Draw(img)
    for i, t in enumerate(["Her tarif 10 kişilik, tek sürahide", "Kaç bardak, ne kadar buz: hesabı hazır", "Hazırlık planı ve alışveriş listesi"]):
        y = (430 + i * 84) * S; cx, cy, r = MX + 26 * S, y + 30 * S, 26 * S
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN)
        d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=INK, width=7 * S, joint="curve")
        d.text((MX + 72 * S, y), t, font=F(FIRA, 44), fill=P["text"])
    b = book(285 * S, -5)
    shadowed(img, b, 140 * S, 680 * S)
    st = price_tag(150)
    img.alpha_composite(st, (int(W - st.width - 110 * S), int(740 * S)))
    body(img, P, [("50 tarif, sadece 49,90 TL.", 0), ("Linki profilin açıklama kısmında.", 1)], 1190 * S, 46)
    save(img, out)


def page_cover():
    P = PALETTES["bordo"]
    img = bg(P, 501); head(img, P, "YILBAŞINA ÖZEL")
    d = ImageDraw.Draw(img)
    d.text((MX, 165 * S), "50 TARİF,", font=F(BEBAS, 230), fill=P["text"])
    d.text((MX, 375 * S), "49,90 TL.", font=F(BEBAS, 230), fill=GREEN)
    d.text((MX, 600 * S), "Tarif başına 1 lira bile değil.", font=F(FIRA, 50), fill=P["text"])
    b = book(420 * S, -6); shadowed(img, b, W - b.width - 40 * S, 690 * S)
    d = ImageDraw.Draw(img)
    pill_t = "YENİ E-KİTAP"; f = F(BEBAS, 64); tw = d.textlength(pill_t, font=f)
    d.rounded_rectangle((MX, 760 * S, MX + tw + 60 * S, 860 * S), 40 * S, fill=P["emph_text"])
    d.text((MX + 30 * S, 772 * S), pill_t, font=f, fill=INK)
    d.text((MX, 900 * S), "KALABALIĞA", font=F(BEBAS, 120), fill=P["text"])
    d.text((MX, 1010 * S), "KOKTEYL", font=F(BEBAS, 120), fill=P["emph_text"])
    d.text((MX, 1150 * S), "kaydır →", font=F(FIRA, 36), fill=P["num"])
    save(img, "DUYURU_01.jpg")


def page_inside():
    P = PALETTES["komur"]
    img = bg(P, 502); head(img, P, "İÇİNDE NE VAR?")
    big_stack(img, P, ["YILBAŞI SOFRASI", "İÇİN 50 TARİF."], 160 * S, 120, {1})
    d = ImageDraw.Draw(img)
    rows = [("8", "SANGRIA"), ("10", "PUNCH"), ("7", "SICAK İÇKİ"), ("7", "KÖPÜKLÜ"), ("12", "SÜRAHİDE KLASİK"), ("6", "ALKOLSÜZ")]
    for i, (n, t) in enumerate(rows):
        cx = MX + (i % 2) * 470 * S; cy = 440 * S + (i // 2) * 200 * S
        d.rounded_rectangle((cx, cy, cx + 440 * S, cy + 170 * S), 28 * S, fill=(44, 41, 38))
        d.text((cx + 30 * S, cy + 12 * S), n, font=F(BEBAS, 140), fill=GREEN)
        f = F(BEBAS, 56)
        while d.textlength(t, font=f) > 260 * S: f = F(BEBAS, f.size // S - 4)
        d.text((cx + 175 * S, cy + 58 * S), t, font=f, fill=P["text"])
    body(img, P, [("Hepsi 10 kişilik ölçülerle. Shaker yok: sürahi, kâse, tencere ya da şişe yeter.", 0)], 1080 * S, 48)
    save(img, "DUYURU_02.jpg")


def page_sample():
    P = PALETTES["bordo"]
    img = bg(P, 503); head(img, P, "KİTAPTAN BİR SAYFA")
    big_stack(img, P, ["SU BARDAĞIYLA", "ÖLÇ, SÜRAHİYE DÖK."], 160 * S, 120, {1})
    pg = Image.open(A + "kk_ornek_tarif.png").convert("RGBA")
    w = 560 * S; pg = pg.resize((w, int(pg.height * w / pg.width)), Image.LANCZOS).rotate(-3, expand=True, resample=Image.BICUBIC)
    shadowed(img, pg, (W - pg.width) / 2, 420 * S)
    save(img, "DUYURU_03.jpg")


def page_bonus():
    P = PALETTES["komur"]
    img = bg(P, 504); head(img, P, "BONUS")
    big_stack(img, P, ["PARTİ PLANI", "DA İÇİNDE."], 160 * S, 120, {1})
    names = ["kk_ornek_hesap.png", "kk_ornek_plan.png", "kk_ornek_liste.png"]
    for i, nm in enumerate(names):
        pg = Image.open(A + nm).convert("RGBA")
        w = 300 * S; pg = pg.resize((w, int(pg.height * w / pg.width)), Image.LANCZOS).rotate((-5, 2, 6)[i], expand=True, resample=Image.BICUBIC)
        shadowed(img, pg, 30 * S + i * 345 * S, (450 + (i % 2) * 40) * S)
    body(img, P, [("Kaç bardak, ne kadar buz, neyi ne zaman hazırlayacağın ve tek bir alışveriş listesi.", 0)], 1080 * S, 48)
    save(img, "DUYURU_04.jpg")


def page_cta():
    P = PALETTES["bordo"]
    img = bg(P, 505); head(img, P, "YILBAŞINA ÖZEL")
    big_stack(img, P, ["LİNK PROFİLİN", "AÇIKLAMA KISMINDA"], 160 * S, 112, {1})
    b = book(440 * S, -5); shadowed(img, b, 100 * S, 430 * S)
    st = price_tag(175); img.alpha_composite(st, (int(W - st.width - 40 * S), int(520 * S)))
    body(img, P, [("Kalabalığa Kokteyl · 50 tarif · 64 sayfa PDF", 0), (URL, 1)], 1100 * S, 48)
    save(img, "DUYURU_05.jpg")


if __name__ == "__main__":
    promo_page("bordo", "YB_bordo_09.jpg"); promo_page("komur", "YB_komur_09.jpg")
    promo_page("bordo", "/home/claude/book/assets/afis_reels.jpg", num=None)  # Reels kapanışı (sayfa numarasız)
    page_cover(); page_inside(); page_sample(); page_bonus(); page_cta()
    print("ok")
