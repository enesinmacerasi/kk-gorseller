"""'Kalabalığa Kokteyl' e-kitap kapağı – 100 Klasik Kokteyl / Evde Kokteyl kapaklarıyla aynı seri dili (covers.py)."""
import math, random, sys
from PIL import Image, ImageDraw
from styles import F, BEBAS, wobble, sk_rect, sk_ellipse
from covers import base, wordmark, CW, CH, CREAM, FIRA

BG = (22, 56, 48)          # koyu çam yeşili
GOLD = (244, 196, 90)
ORANGE = (240, 140, 50)
POM = (210, 40, 60)


def pitcher(img, d, cx, top, k, ink):
    w, h = 420 * k, 560 * k
    x0, x1, y1 = cx - w / 2, cx + w / 2, top + h
    body = [(x0 + 10 * k, top), (x1 - 10 * k, top), (x1 + 20 * k, y1 - 90 * k), (x1 - 15 * k, y1), (x0 + 15 * k, y1), (x0 - 20 * k, y1 - 90 * k)]
    wobble(d, body, ink, int(7 * k), closed=True, passes=3, jitter=3)
    # spout
    wobble(d, [(x0 + 10 * k, top), (x0 - 60 * k, top - 40 * k), (x0 + 50 * k, top + 6 * k)], ink, int(6 * k), passes=2, jitter=2)
    # handle
    pts = [(x1 + 4 * k + 120 * k * math.sin(t / 20 * math.pi), top + 80 * k + 300 * k * t / 20) for t in range(21)]
    wobble(d, pts, ink, int(8 * k), passes=3, jitter=2)
    # wine fill (like the coloured fill on the Evde Kokteyl mug)
    lt = top + 110 * k
    fl = Image.new("RGBA", img.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
    fd.polygon([(x0 + 4 * k, lt), (x1 - 4 * k, lt), (x1 + 10 * k, y1 - 92 * k), (x1 - 22 * k, y1 - 10 * k), (x0 + 22 * k, y1 - 10 * k), (x0 - 10 * k, y1 - 92 * k)], fill=(150, 30, 50, 175))
    img.paste(fl, (0, 0), fl)
    d = ImageDraw.Draw(img)
    # liquid hatching
    for i in range(30):
        yy = lt + i * 14 * k
        if yy > y1 - 30 * k: break
        u = (yy - top) / (h - 90 * k)
        ext = 20 * k * min(1, u)
        wobble(d, [(x0 - ext + 26 * k, yy), (x1 + ext - 26 * k, yy + random.uniform(-4, 4))], ink, max(2, int(2 * k)), passes=1, jitter=2)
    col = Image.new("RGBA", img.size, (0, 0, 0, 0)); cd = ImageDraw.Draw(col)
    # orange wheels floating
    for (ox, oy, r) in [(-90, 170, 62), (80, 250, 58), (-30, 380, 60)]:
        lx, ly, lr = cx + ox * k, top + oy * k, r * k
        for i in range(12):
            a = i * 2 * math.pi / 12
            cd.line((lx, ly, lx + math.cos(a) * lr * .9, ly + math.sin(a) * lr * .9), fill=ORANGE + (220,), width=int(9 * k))
    # pomegranate seeds
    rr = random.Random(7)
    for _ in range(26):
        sx, sy = cx + rr.uniform(-150, 150) * k, top + rr.uniform(140, 520) * k
        cd.ellipse((sx - 9 * k, sy - 9 * k, sx + 9 * k, sy + 9 * k), fill=POM + (230,))
    img.paste(col, (0, 0), col)
    d = ImageDraw.Draw(img)
    for (ox, oy, r) in [(-90, 170, 62), (80, 250, 58), (-30, 380, 60)]:
        wobble(d, sk_ellipse(cx + ox * k, top + oy * k, r * k, r * k, 40), ink, int(4 * k), passes=2, jitter=2)
    # cinnamon stick
    wobble(d, [(cx + 40 * k, top - 120 * k), (cx - 60 * k, top + 260 * k)], ink, int(9 * k), passes=2, jitter=2)
    return d


def tumbler(img, x0, top, k, ink):
    w, h = 200 * k, 230 * k
    fl = Image.new("RGBA", img.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
    fd.polygon([(x0 + 8 * k, top + 50 * k), (x0 + w - 8 * k, top + 50 * k), (x0 + w - 16 * k, top + h - 6 * k), (x0 + 16 * k, top + h - 6 * k)], fill=(150, 30, 50, 175))
    img.paste(fl, (0, 0), fl)
    d = ImageDraw.Draw(img)
    wobble(d, [(x0, top), (x0 + 12 * k, top + h), (x0 + w - 12 * k, top + h), (x0 + w, top)], ink, int(6 * k), passes=3, jitter=2)
    wobble(d, sk_ellipse(x0 + w / 2, top, w / 2, 16 * k, 30), ink, int(4 * k), passes=2, jitter=2)
    for (ox, oy, s) in [(30, 60, 70), (100, 50, 65), (60, 130, 68)]:
        wobble(d, sk_rect(x0 + ox * k, top + oy * k, x0 + (ox + s) * k, top + (oy + s) * k, 6), ink, int(4 * k), closed=True, passes=2, jitter=2)


def cover(tag="E-KİTAP"):
    random.seed(11)
    img = base(BG, 3)
    d = ImageDraw.Draw(img)
    wordmark(img, 110, 110, 150, CREAM, GOLD)
    d.text((110, 330), "KALABALIĞA", font=F(BEBAS, 150), fill=CREAM)
    d.text((110, 620), "KOKTEYL", font=F(BEBAS, 190), fill=GOLD)
    sub = F(FIRA, 21)
    for i, t in enumerate(["Sürahide, kâsede, tencerede:", "sangria, punch ve parti kokteylleri.", "50 tarif, hepsi 10 kişilik."]):
        d.text((115, 1030 + i * 60), t, font=sub, fill=(214, 206, 186))
    d = pitcher(img, d, 830, 1300, 1.0, CREAM)
    tumbler(img, 1150, 1600, 0.95, CREAM)
    d = ImageDraw.Draw(img)
    d.text((110, 1930), "KONUŞAN KOKTEYLLER", font=F(BEBAS, 26), fill=GOLD)
    d.text((CW - 110 - d.textlength(tag, font=F(BEBAS, 26)), 1930), tag, font=F(BEBAS, 26), fill=(170, 190, 170))
    return img


def cover_square(N=1500):
    random.seed(11)
    img = Image.new("RGB", (N, N), BG)
    rr = random.Random(3); d = ImageDraw.Draw(img)
    for _ in range(60000):
        d.point((rr.randrange(N), rr.randrange(N)), fill=tuple(max(0, min(255, c + rr.choice([-8, 7]))) for c in BG))
    wordmark(img, 100, 100, 130, CREAM, GOLD)
    d.text((95, 290), "KALABALIĞA", font=F(BEBAS, 128), fill=CREAM)
    d.text((95, 530), "KOKTEYL", font=F(BEBAS, 160), fill=GOLD)
    sub = F(FIRA, 19)
    for i, t in enumerate(["Sürahide, kâsede, tencerede:", "sangria, punch ve parti kokteylleri.", "50 tarif, hepsi 10 kişilik."]):
        d.text((100, 900 + i * 54), t, font=sub, fill=(214, 206, 186))
    d = pitcher(img, d, 1060, 890, 0.8, CREAM)
    tumbler(img, 1290, 1110, 0.75, CREAM)
    d = ImageDraw.Draw(img)
    d.text((100, 1380), "KONUŞAN KOKTEYLLER", font=F(BEBAS, 24), fill=GOLD)
    d.text((N - 100 - d.textlength("E-KİTAP", font=F(BEBAS, 24)), 1380), "E-KİTAP", font=F(BEBAS, 24), fill=(170, 190, 170))
    return img


if __name__ == "__main__":
    q = cover_square(); q.save("/home/claude/out/shopier/Kalabaliga Kokteyl kapak seri kare.jpg", quality=95)
    q.resize((500, 500)).save("/home/claude/out/q.jpg")
    c = cover(); c.save("/home/claude/out/shopier/Kalabaliga Kokteyl kapak seri.png")
    c.convert("RGB").save("/home/claude/out/shopier/Kalabaliga Kokteyl kapak seri.jpg", quality=95)
    s = Image.new("RGB", (CW * 3 + 80, CH), "white")
    for i, im in enumerate([Image.open("/home/claude/book/assets/cover_klasik.png").convert("RGB"), Image.open("/home/claude/book/assets/cover_evde.png").convert("RGB"), c]):
        s.paste(im, (i * (CW + 40), 0))
    s.resize((s.width // 4, s.height // 4)).save("/home/claude/out/c.jpg")
    print("ok")
