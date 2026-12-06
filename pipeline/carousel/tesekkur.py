"""Teşekkür + 'sınırlı süreyle hâlâ satışta' kapağı (Enes, 7 Aralık) – taslak. Ürün: Kalabalığa Kokteyl."""
from kk_yilbasi import *

P = PALETTES["komur"]; GOLD = (246, 196, 84)
img = bg(P, 707)
sunburst(img, 560 * S, 820 * S, 640 * S, GOLD, alpha=36)
head(img, P, "KALABALIĞA KOKTEYL")
d = ImageDraw.Draw(img)
t1 = "İLGİN İÇİN"; t2 = "TEŞEKKÜRLER!"
d.text((MX, 150 * S), t1, font=F(BEBAS, 120), fill=P["text"])
d.text((MX, 262 * S), t2, font=F(BEBAS, 150), fill=P["emph_text"])
# gold banner
t3 = "SINIRLI SÜREYLE HÂLÂ SATIŞTA"; f3 = F(BEBAS, 78); w3 = d.textlength(t3, font=f3)
ban = Image.new("RGBA", (int(w3 + 70 * S), int(110 * S)), (0, 0, 0, 0)); bd = ImageDraw.Draw(ban)
bd.rounded_rectangle((0, 0, ban.width - 1, ban.height - 1), 18 * S, fill=GOLD)
bd.text((35 * S, 14 * S), t3, font=f3, fill=INK)
ban = ban.rotate(-2, expand=True, resample=Image.BICUBIC)
shadowed(img, ban, MX - 10 * S, 440 * S, op=140)
b = book(400 * S, -5)
shadowed(img, b, 560 * S, 560 * S, op=200)
for i, (t, c, rot) in enumerate([("50 TARİF", (246, 234, 214), 3), ("HEPSİ 10 KİŞİLİK", P["emph_text"], -2), ("HAZIRLIK PLANI", GREEN, 2)]):
    chip(img, (50 + (i % 2) * 20) * S, (590 + i * 108) * S, t, c, rot, 50)
st = price_tag(140)
img.alpha_composite(st, (int(120 * S), int(925 * S)))
d = ImageDraw.Draw(img)
d.rectangle((0, 1238 * S, W, H), fill=(18, 14, 12))
t = "LİNKİ PROFİLİN AÇIKLAMA KISMINDA"; f = F(BEBAS, 60)
d.text(((W - d.textlength(t, font=f)) / 2, 1258 * S), t, font=f, fill=GOLD)
save(img, "/tmp/claude-0/tesekkur_kalabalik.jpg")
print("ok")
