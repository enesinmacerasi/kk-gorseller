"""İngilizceofis TASARIM STANDARDI örnekleri (Enes, 27 Aralık: "pasaparola dahil 5 farklı tasarım örneği at, bir standart haline
getirelim; konseptler için renk değişebilir ama tasarım aynı olsun. Her videonun başında anlatıcı kız gözüksün, video başlayınca gitsin;
onun da görsel çeşitlerini ver").
Her TASARIM (D1-D5) aynı iskeleti kullanır: üstte marka hapı + başlık + seviye rozeti, ortada ana sahne kartı, altta ~450 px boş
(Instagram açıklama alanı), sağ kenar ikonlara açık. Her formatın kendi rengi (palet) var; tasarım değişmeden renk değişir.
Çıktı: ingilizceofis/tasarim/D<n>_<ad>.jpg (4 format yan yana), tek tek kareler, K<n> kız varyantları.
Kullanım: python3 tasarim_ornek.py"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import reel as R

W, H = 1080, 1920
FD = R.FD
BEBAS, HAND, FIRA, FIRA_B = FD + "bebas-neue.ttf", FD + "Kalam-Bold.ttf", R.FIRA, R.FIRA_B
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tasarim")
os.makedirs(OUT, exist_ok=True)
_fc = {}
def F(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

# format paletleri: tasarım aynı, renk konsepte göre
PAL = {
    "pasaparola": dict(main=(52, 72, 190), dark=(24, 32, 92), light=(226, 232, 255), acc=(255, 200, 40), ok=(60, 190, 110)),
    "kelime":     dict(main=(16, 128, 130), dark=(8, 60, 62), light=(222, 244, 242), acc=(255, 196, 70), ok=(70, 200, 120)),
    "defter":     dict(main=(222, 90, 70), dark=(110, 36, 28), light=(255, 236, 228), acc=(255, 214, 80), ok=(40, 150, 90)),
    "tablo":      dict(main=(56, 150, 80), dark=(20, 70, 36), light=(228, 246, 232), acc=(255, 196, 70), ok=(56, 150, 80)),
}
INK = (24, 24, 28); WHITE = (255, 255, 255)


def ctext(d, cx, y, t, f, fill, anchor="ma"):
    d.text((cx, y), t, font=f, fill=fill, anchor=anchor)


def fit(d, t, path, size, maxw):
    while size > 20 and d.textlength(t, font=F(path, size)) > maxw: size -= 2
    return F(path, size)


def shadow(img, box, r, off=(0, 18), blur=26, op=60, col=(0, 0, 0)):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), r, fill=col + (op,))
    img.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur)) if blur else L)


def arrow(d, x0, y, x1, col, w=6):
    d.line([(x0, y), (x1 - 14, y)], fill=col, width=w)
    d.polygon([(x1, y), (x1 - 22, y - 13), (x1 - 22, y + 13)], fill=col)


# ---------------------------------------------------------------- TASARIMLAR (tema = görsel dil)
class Theme:
    name = ""; title_font = BEBAS; body_font = FIRA_B; hand_font = HAND
    def __init__(s, p): s.p = p
    # renk rolleri
    def fg(s): return INK
    def sub(s): return (90, 90, 96)
    def big(s): return s.p["main"]
    def ans(s): return s.p["main"]
    def slot_empty(s): return (230, 230, 234)


class D1(Theme):  # KARA TAHTA NEON: koyu duvar, ahşap çerçeveli tahta, neon yazı
    name = "TAHTA NEON"
    def bg(s):
        B = Image.new("RGBA", (W, H), (30, 30, 34, 255)); d = ImageDraw.Draw(B); rr = random.Random(1)
        for _ in range(1500):
            x, y = rr.uniform(0, W), rr.uniform(0, H); c = rr.randint(26, 44); d.point((x, y), fill=(c, c, c + 4))
        return B
    def card(s, img, box):
        x0, y0, x1, y1 = box; shadow(img, box, 16, op=120)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((x0 - 18, y0 - 18, x1 + 18, y1 + 18), 22, fill=(104, 72, 46))
        d.rounded_rectangle(box, 10, fill=(20, 24, 23))
        A = np.asarray(img).copy(); n = np.random.RandomState(3).randint(-6, 7, (y1 - y0, x1 - x0))
        A[y0:y1, x0:x1, :3] = np.clip(A[y0:y1, x0:x1, :3].astype(int) + n[..., None], 0, 255); img.paste(Image.fromarray(A))
    def fg(s): return (238, 236, 228)
    def sub(s): return (170, 172, 166)
    def big(s): return tuple(min(255, c + 90) for c in s.p["ok"])
    def ans(s): return (255, 110, 200)
    def slot_empty(s): return (60, 64, 62)
    def head(s, img, t, chip):
        d = ImageDraw.Draw(img)
        f = fit(d, t, BEBAS, 96, 900); ctext(d, W / 2, 150, t, f, (250, 232, 200))
        s.chip(img, W / 2, 268, chip, s.p["acc"], INK)
    def chip(s, img, cx, y, t, bgc, fgc, size=40):
        d = ImageDraw.Draw(img); f = F(BEBAS, size); w = d.textlength(t, font=f)
        d.rounded_rectangle((cx - w / 2 - 22, y, cx + w / 2 + 22, y + size + 16), 12, fill=bgc)
        ctext(d, cx, y + 9, t, f, fgc)
    def brand(s, img):
        d = ImageDraw.Draw(img); f = F(FIRA_B, 30); ctext(d, W / 2, 80, "İNGİLİZCEOFİS", f, (150, 150, 150))


class D2(Theme):  # AYDINLIK KART: açık noktalı zemin, beyaz kart, kalın renkli kenar, sade
    name = "AYDINLIK KART"
    def bg(s):
        B = Image.new("RGBA", (W, H), s.p["light"] + (255,)); d = ImageDraw.Draw(B)
        c = tuple(max(0, x - 22) for x in s.p["light"])
        for y in range(20, H, 44):
            for x in range(20 + (y // 44 % 2) * 22, W, 44): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=c)
        return B
    def card(s, img, box):
        shadow(img, box, 44, op=45); d = ImageDraw.Draw(img)
        d.rounded_rectangle(box, 44, fill=WHITE, outline=s.p["main"], width=8)
    def fg(s): return s.p["dark"]
    def big(s): return s.p["main"]
    def ans(s): return s.p["ok"]
    def head(s, img, t, chip):
        d = ImageDraw.Draw(img); f = fit(d, t, BEBAS, 92, 900); ctext(d, W / 2, 170, t, f, s.p["dark"])
        s.chip(img, W / 2, 280, chip, s.p["main"], WHITE)
    def chip(s, img, cx, y, t, bgc, fgc, size=38):
        d = ImageDraw.Draw(img); f = F(BEBAS, size); w = d.textlength(t, font=f)
        d.rounded_rectangle((cx - w / 2 - 26, y, cx + w / 2 + 26, y + size + 18), 30, fill=bgc)
        ctext(d, cx, y + 10, t, f, fgc)
    def brand(s, img):
        s.chip(img, W / 2, 70, "İNGİLİZCEOFİS", s.p["dark"], WHITE, 34)


class D3(Theme):  # DEFTER KAĞIDI: masa, çizgili kâğıt, bant, el yazısı başlık, fosforlu vurgu
    name = "DEFTER KAĞIDI"
    title_font = HAND
    def bg(s):
        B = Image.new("RGBA", (W, H), (226, 212, 186, 255)); A = np.asarray(B).copy()
        n = np.random.RandomState(5).randint(-7, 8, (H, W)); A[..., :3] = np.clip(A[..., :3].astype(int) + n[..., None], 0, 255)
        return Image.fromarray(A)
    def card(s, img, box):
        x0, y0, x1, y1 = box; shadow(img, box, 6, off=(6, 14), blur=14, op=70); d = ImageDraw.Draw(img)
        d.rectangle(box, fill=(253, 251, 243))
        for y in range(y0 + 90, y1 - 20, 62): d.line([(x0 + 10, y), (x1 - 10, y)], fill=(190, 214, 236), width=2)
        d.line([(x0 + 96, y0), (x0 + 96, y1)], fill=(236, 140, 140), width=3)
        for tx in (x0 + 80, x1 - 230):
            L = Image.new("RGBA", (160, 50), s.p["acc"] + (170,)); L = L.rotate(-6 if tx < W / 2 else 5, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(L, (int(tx), y0 - 30))
    def fg(s): return (30, 30, 36)
    def big(s): return (30, 80, 190)
    def ans(s): return (30, 80, 190)
    def head(s, img, t, chip):
        d = ImageDraw.Draw(img); f = fit(d, t, HAND, 96, 900); ctext(d, W / 2, 150, t, f, s.p["dark"])
        w = d.textlength(t, font=f); d.line([(W / 2 - w / 2, 270), (W / 2 + w / 2, 262)], fill=s.p["main"], width=8)
        s.chip(img, W / 2, 290, chip, s.p["main"], WHITE)
    def chip(s, img, cx, y, t, bgc, fgc, size=36):
        d = ImageDraw.Draw(img); f = F(HAND, size); w = d.textlength(t, font=f)
        L = Image.new("RGBA", (int(w + 50), size + 30), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rounded_rectangle((0, 0, w + 49, size + 29), 8, fill=bgc); ld.text(((w + 50) / 2, 6), t, font=f, fill=fgc, anchor="ma")
        L = L.rotate(-2, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (int(cx - L.width / 2), int(y)))
    def brand(s, img):
        d = ImageDraw.Draw(img); ctext(d, W / 2, 70, "İngilizceofis", F(HAND, 44), (120, 96, 70))


class D4(Theme):  # POP BLOK: düz renkli zemin, siyah kalın kenarlı beyaz bloklar, sert gölge
    name = "POP BLOK"
    def bg(s):
        B = Image.new("RGBA", (W, H), s.p["main"] + (255,)); d = ImageDraw.Draw(B)
        c = tuple(min(255, x + 14) for x in s.p["main"])
        for i in range(-H, W, 70): d.line([(i, 0), (i + H, H)], fill=c, width=22)
        return B
    def card(s, img, box):
        x0, y0, x1, y1 = box; d = ImageDraw.Draw(img)
        d.rounded_rectangle((x0 + 18, y0 + 18, x1 + 18, y1 + 18), 28, fill=INK)
        d.rounded_rectangle(box, 28, fill=WHITE, outline=INK, width=8)
    def fg(s): return INK
    def big(s): return INK
    def ans(s): return s.p["main"]
    def head(s, img, t, chip):
        d = ImageDraw.Draw(img); f = fit(d, t, BEBAS, 100, 900); w = d.textlength(t, font=f)
        d.rounded_rectangle((W / 2 - w / 2 - 30 + 10, 140 + 10, W / 2 + w / 2 + 30 + 10, 140 + 128), 18, fill=INK)
        d.rounded_rectangle((W / 2 - w / 2 - 30, 140, W / 2 + w / 2 + 30, 258), 18, fill=WHITE, outline=INK, width=6)
        ctext(d, W / 2, 152, t, f, INK)
        s.chip(img, W / 2, 290, chip, s.p["acc"], INK)
    def chip(s, img, cx, y, t, bgc, fgc, size=40):
        d = ImageDraw.Draw(img); f = F(BEBAS, size); w = d.textlength(t, font=f)
        d.rounded_rectangle((cx - w / 2 - 24 + 6, y + 6, cx + w / 2 + 24 + 6, y + size + 22), 10, fill=INK)
        d.rounded_rectangle((cx - w / 2 - 24, y, cx + w / 2 + 24, y + size + 16), 10, fill=bgc, outline=INK, width=5)
        ctext(d, cx, y + 9, t, f, fgc)
    def brand(s, img):
        d = ImageDraw.Draw(img); ctext(d, W / 2, 70, "İNGİLİZCEOFİS", F(BEBAS, 46), WHITE)


class D5(Theme):  # GECE CAM: koyu renk geçişli zemin, ışık lekeleri, yarı saydam cam kart, parlayan vurgu
    name = "GECE CAM"
    def bg(s):
        y = np.linspace(0, 1, H)[:, None]; top = np.array(s.p["dark"]) * 1.0; bot = np.array((8, 8, 14)) * 1.0
        A = (top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]) * np.ones((H, W, 1))
        B = Image.fromarray(A.astype(np.uint8)).convert("RGBA")
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.ellipse((-200, 200, 500, 900), fill=s.p["main"] + (150,)); d.ellipse((650, 1000, 1300, 1700), fill=s.p["acc"] + (70,))
        B.alpha_composite(L.filter(ImageFilter.GaussianBlur(120)))
        return B
    def card(s, img, box):
        x0, y0, x1, y1 = box
        reg = img.crop(box).filter(ImageFilter.GaussianBlur(30)); img.paste(reg, (x0, y0))
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle(box, 48, fill=(255, 255, 255, 30), outline=(255, 255, 255, 90), width=3); img.alpha_composite(L)
    def fg(s): return (245, 245, 250)
    def sub(s): return (180, 184, 200)
    def big(s): return WHITE
    def ans(s): return s.p["acc"]
    def slot_empty(s): return (255, 255, 255)
    def head(s, img, t, chip):
        d = ImageDraw.Draw(img); f = fit(d, t, BEBAS, 96, 900)
        G = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(G).text((W / 2, 160), t, font=f, fill=s.p["main"] + (255,), anchor="ma")
        img.alpha_composite(G.filter(ImageFilter.GaussianBlur(14))); ctext(ImageDraw.Draw(img), W / 2, 160, t, f, WHITE)
        s.chip(img, W / 2, 280, chip, None, s.p["acc"])
    def chip(s, img, cx, y, t, bgc, fgc, size=38):
        d = ImageDraw.Draw(img); f = F(BEBAS, size); w = d.textlength(t, font=f)
        d.rounded_rectangle((cx - w / 2 - 26, y, cx + w / 2 + 26, y + size + 18), 30, fill=bgc, outline=fgc if bgc is None else None, width=3)
        ctext(d, cx, y + 10, t, f, fgc if bgc is None else fgc)
    def brand(s, img):
        d = ImageDraw.Draw(img); ctext(d, W / 2, 80, "İNGİLİZCEOFİS", F(FIRA_B, 30), (200, 200, 215))


DESIGNS = [D1, D2, D3, D4, D5]
CARD = (60, 380, 1020, 1400)   # ortak sahne kartı (alt 450 px boş kalır)


# ---------------------------------------------------------------- FORMATLAR (iskelet her tasarımda aynı)
def f_pasaparola(T):
    img = T.bg(); T.brand(img); T.head(img, "PASAPAROLA", "SEVİYE A2 · 26 HARF"); T.card(img, CARD); d = ImageDraw.Draw(img)
    cx, cy, Rr, rc = 540, 910, 380, 32
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; cur = 7
    for j, h in enumerate(letters):
        a = -math.pi / 2 + j * 2 * math.pi / 26; x, y = cx + Rr * math.cos(a), cy + Rr * math.sin(a)
        if j < cur: col, tc, r = T.p["ok"], WHITE, rc
        elif j == cur: col, tc, r = T.p["acc"], INK, rc + 10
        else: col, tc, r = T.p["main"], WHITE, rc
        if isinstance(T, D4): d.ellipse((x - r + 4, y - r + 4, x + r + 4, y + r + 4), fill=INK)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=INK if isinstance(T, D4) else None, width=4)
        ctext(d, x, y, h, F(BEBAS, 38 if j != cur else 48), tc, "mm")
    ctext(d, cx, 740, "H İLE BAŞLAR", F(BEBAS, 52), T.p["acc"] if isinstance(T, (D1, D5)) else T.p["main"])
    ctext(d, cx, 805, "KALP", F(T.title_font, 120), T.fg())
    n = 5; bw = 66; x0 = cx - (n * bw + (n - 1) * 14) / 2
    for i in range(n):
        bx = x0 + i * (bw + 14); d.rounded_rectangle((bx, 975, bx + bw, 1055), 10, outline=T.big() if not isinstance(T, D1) else (200, 200, 200), width=5,
                                                    fill=None if isinstance(T, (D1, D5)) else T.p["light"])
    # geri sayım halkası
    d.arc((cx - 60, 1080, cx + 60, 1200), -90, 150, fill=T.p["acc"] if not isinstance(T, D4) else INK, width=12)
    ctext(d, cx, 1140, "2", F(BEBAS, 80), T.fg(), "mm")
    counter(T, d, "8 / 26")
    return img


def counter(T, d, t):
    x0, y0 = CARD[0], CARD[1]
    d.rounded_rectangle((x0 + 50, y0 + 50, x0 + 190, y0 + 106), 14, fill=T.p["light"] if not isinstance(T, (D1, D5)) else (64, 68, 76))
    ctext(d, x0 + 120, y0 + 60, t, F(FIRA_B, 32), T.p["dark"] if not isinstance(T, (D1, D5)) else WHITE)


def f_kelime(T):
    img = T.bg(); T.brand(img); T.head(img, "DOKTORDA DUYDUĞUN 20 KELİME", "SEVİYE B1 · 2 SANİYE"); T.card(img, CARD); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = CARD
    counter(T, d, "10 / 20")
    d.rounded_rectangle((x0 + 220, y0 + 72, x1 - 50, y0 + 86), 7, fill=(200, 200, 205) if not isinstance(T, (D1, D5)) else (70, 74, 80))
    d.rounded_rectangle((x0 + 220, y0 + 72, x0 + 220 + (x1 - x0 - 270) * 0.5, y0 + 86), 7, fill=T.p["acc"])
    wf = F(HAND if isinstance(T, (D1, D3)) else BEBAS, 150)
    if isinstance(T, (D1, D5)):
        G = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(G).text((W / 2, y0 + 170), "Painkiller", font=wf, fill=T.big() + (255,), anchor="ma")
        img.alpha_composite(G.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(img)
    ctext(d, W / 2, y0 + 170, "Painkiller", wf, T.big())
    ctext(d, W / 2, y0 + 370, "Türkçesi ne?", F(FIRA_B, 40), T.sub())
    d.ellipse((W / 2 - 62, y0 + 440, W / 2 + 62, y0 + 564), outline=(200, 200, 205) if not isinstance(T, (D1, D5)) else (70, 74, 80), width=12)
    d.arc((W / 2 - 62, y0 + 440, W / 2 + 62, y0 + 564), -90, 120, fill=T.p["acc"] if not isinstance(T, D4) else INK, width=12)
    ctext(d, W / 2, y0 + 502, "2", F(BEBAS, 80), T.fg(), "mm")
    d.line([(x0 + 60, y0 + 610), (x1 - 60, y0 + 610)], fill=(220, 220, 224) if not isinstance(T, (D1, D5)) else (70, 74, 80), width=3)
    words = [("Sick", "hasta"), ("Fever", "ateş"), ("Pharmacy", "eczane"), ("Prescription", "reçete"), ("Pill", "hap"),
             ("Sneeze", "hapşırmak"), ("Treatment", "tedavi"), ("Dizzy", "başı dönen"), ("Rash", "kızarıklık")]
    lf = F(HAND if isinstance(T, (D1, D3)) else FIRA_B, 34)
    for i, (e, t) in enumerate(words):
        cx = x0 + 80 + (i // 5) * 440; y = y0 + 640 + (i % 5) * 64
        d.text((cx, y), e, font=lf, fill=T.big() if not isinstance(T, D4) else INK); w = d.textlength(e + "  ", font=lf)
        d.text((cx + w, y), t, font=lf, fill=T.ans())
    return img


def f_defter(T):
    img = T.bg(); T.brand(img); T.head(img, "YAPMAYA ALIŞTIM", "SEVİYE B1 · KALIP"); T.card(img, CARD); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = CARD
    rows = [("Erken kalkmaya alıştım.", "I'm used to getting up early.", "be used to + fiil-ing = …-maya alışkınım"),
            ("Yalnız yaşamaya alıştım.", "I'm used to living alone.", "live, living · alone = yalnız"),
            ("Soğuğa alıştım.", None, None), ("Gece çalışmaya alıştım.", None, None)]
    tf = F(HAND if isinstance(T, (D1, D3)) else FIRA_B, 50); ef = F(HAND, 46) if isinstance(T, (D1, D3)) else F(FIRA_B, 44); nf = F(HAND if isinstance(T, (D1, D3)) else FIRA, 30)
    y = y0 + 70
    for i, (tr, en, note) in enumerate(rows):
        cur = i == 1
        nx = x0 + 60 if not isinstance(T, D3) else x0 + 40
        d.ellipse((nx, y + 6, nx + 52, y + 58), fill=T.p["main"]); ctext(d, nx + 26, y + 32, str(i + 1), F(BEBAS, 40), WHITE, "mm")
        tx = nx + 76
        if cur:
            w = d.textlength(tr, font=tf); hl = T.p["acc"] if not isinstance(T, D5) else T.p["acc"]
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle((tx - 10, y + 6, tx + w + 10, y + 66), 10, fill=hl + (150,))
            img.alpha_composite(L); d = ImageDraw.Draw(img)
        d.text((tx, y), tr, font=tf, fill=T.fg()); y += 78
        if en:
            d.text((tx, y), en, font=ef, fill=T.ans() if not isinstance(T, D3) else (30, 80, 190)); y += 64
            d.text((tx, y), note, font=nf, fill=T.p["ok"] if not isinstance(T, D5) else T.p["acc"]); y += 60
        else: y += 40
    # son satır: cevabı yoruma yaz
    d.line([(x0 + 140, y + 20), (x1 - 140, y + 20)], fill=T.p["main"], width=4)
    T.chip(img, W / 2, y + 60, "CEVABI YORUMA YAZ", (214, 40, 50), WHITE, 44)
    return img


def f_tablo(T):
    img = T.bg(); T.brand(img); T.head(img, "DIDN'T + YALIN FİİL", "SEVİYE A2 · 6 ÖRNEK"); T.card(img, CARD); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = CARD; mid = (x0 + x1) / 2
    hf = F(BEBAS, 64)
    ctext(d, (x0 + mid) / 2, y0 + 50, "PAST", hf, T.p["acc"] if isinstance(T, (D1, D5)) else T.p["main"])
    ctext(d, (mid + x1) / 2, y0 + 50, "NEGATIVE", hf, T.p["acc"] if isinstance(T, (D1, D5)) else T.p["main"])
    lc = (80, 84, 82) if isinstance(T, (D1, D5)) else (215, 215, 220)
    d.line([(mid, y0 + 40), (mid, y1 - 60)], fill=lc, width=4); d.line([(x0 + 40, y0 + 140), (x1 - 40, y0 + 140)], fill=lc, width=4)
    rows = [("I went", "I didn't go", "gitmek"), ("She saw", "She didn't see", "görmek"), ("We ate", "We didn't eat", "yemek"),
            ("He bought", "He didn't buy", "almak"), ("They came", "", "gelmek"), ("I made", "", "yapmak")]
    rf = F(HAND if isinstance(T, (D1, D3)) else FIRA_B, 50); sf = F(FIRA, 28)
    for i, (a, b, tr) in enumerate(rows):
        y = y0 + 175 + i * 132
        if i == 3:
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle((x0 + 24, y - 14, x1 - 24, y + 106), 16, fill=T.p["acc"] + (70,))
            img.alpha_composite(L); d = ImageDraw.Draw(img)
        ctext(d, (x0 + mid) / 2, y, a, rf, T.big() if not isinstance(T, D4) else INK)
        ctext(d, (x0 + mid) / 2, y + 66, tr, sf, T.sub())
        if b: ctext(d, (mid + x1) / 2, y, b, rf, T.ans())
        else: ctext(d, (mid + x1) / 2, y + 10, "?", F(BEBAS, 60), lc)
    return img


FORMATS = [("pasaparola", f_pasaparola), ("kelime", f_kelime), ("defter", f_defter), ("tablo", f_tablo)]


def sheet(frames, title, sub, path, scale=0.36):
    w, h = int(W * scale), int(H * scale); pad = 24
    S = Image.new("RGB", (pad + len(frames) * (w + pad), h + 150), (246, 244, 240)); d = ImageDraw.Draw(S)
    d.text((pad, 22), title, font=F(BEBAS, 62), fill=INK); d.text((pad, 92), sub, font=F(FIRA, 28), fill=(90, 90, 96))
    for i, (lab, im) in enumerate(frames):
        x = pad + i * (w + pad); S.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (x, 140))
        dd = ImageDraw.Draw(S); dd.rectangle((x, 140 + h - 450 * scale, x + w, 140 + h), outline=(200, 60, 60), width=1)
    S.save(path, quality=90)


if __name__ == "__main__":
    import sys
    only = sys.argv[1:] or [c.__name__ for c in DESIGNS]
    for k, Dc in enumerate(DESIGNS, 1):
        if Dc.__name__ not in only: continue
        fr = []
        for fname, fn in FORMATS:
            im = fn(Dc(PAL[fname])); im.convert("RGB").save(os.path.join(OUT, f"D{k}_{fname}.jpg"), quality=90); fr.append((fname, im))
        sheet(fr, f"TASARIM {k} · {Dc.name}", "Pasaparola · Kelime testi · Defter · Tablo  (renk konsepte göre değişir, iskelet aynı; kırmızı çerçeve = Instagram'ın kapattığı alt alan)",
              os.path.join(OUT, f"D{k}_{Dc.name.replace(' ', '_')}.jpg"))
        print("ok", k, Dc.name)
