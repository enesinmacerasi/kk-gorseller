# 094 dizi tahmin #5 – bölüme özel çizimler (860x490). C, kisi, ev, kalp, math, RED, GOLD, WHITE, OL, SK hazır gelir.
s = math.sin
NAVY = (44, 52, 86); TEAL = (40, 108, 120); CREAM = (255, 246, 228); GREY = (120, 124, 136); DARK = (30, 32, 44); YEL = (250, 200, 50)
PURP = (120, 70, 140); STONE = (236, 226, 206)


def eski(t):
    """eski parşömen, tüy kalem ve kum saati: çok eski bir zaman"""
    c = C((240, 228, 204))
    y = 70 + s(t * 2) * 3
    c.r(120, y, 520, y + 340, (250, 238, 206), 10, (190, 160, 110), 5)
    c.e(120, y + 170, 22, 176, (226, 204, 160)); c.e(520, y + 170, 22, 176, (226, 204, 160))
    for k in range(6): c.r(170, y + 50 + k * 46, 470 - (k % 3) * 40, y + 60 + k * 46, (180, 150, 110), 4)
    c.l([(440, y + 330), (560, y + 150)], (110, 80, 60), 5)
    c.p([(560, y + 150), (600, y + 60), (610, y + 90), (590, y + 150)], WHITE); c.p([(560, y + 150), (600, y + 60), (574, y + 120)], (220, 220, 226))
    # kum saati
    hx, hy = 700, 250
    c.r(hx - 80, hy - 150, hx + 80, hy - 130, (150, 100, 60), 6); c.r(hx - 80, hy + 130, hx + 80, hy + 150, (150, 100, 60), 6)
    c.p([(hx - 60, hy - 130), (hx + 60, hy - 130), (hx + 8, hy), (hx - 8, hy)], (210, 230, 240))
    c.p([(hx - 8, hy), (hx + 8, hy), (hx + 60, hy + 130), (hx - 60, hy + 130)], (210, 230, 240))
    k = (t * .25) % 1
    top = 40 + 60 * (1 - k)
    c.p([(hx - top * .55, hy - top * 1.0), (hx + top * .55, hy - top * 1.0), (hx, hy)], (230, 190, 110))
    c.p([(hx - 56, hy + 128), (hx + 56, hy + 128), (hx, hy + 128 - 90 * k)], (230, 190, 110))
    c.l([(hx, hy), (hx, hy + 120)], (230, 190, 110), 3)
    return c


def saray(t):
    """büyük bir saray kapısı; kapıya elinde küçük bohçasıyla yürüyen genç kız"""
    c = C((206, 226, 244))
    c.r(40, 150, 820, 430, STONE, 6)
    for x in (110, 750):
        c.r(x - 40, 60, x + 40, 430, (226, 214, 190)); c.p([(x - 50, 60), (x + 50, 60), (x, -10)], (90, 110, 150))
    c.e(430, 150, 150, 110, (110, 130, 170)); c.r(280, 140, 580, 160, STONE)
    for k in range(7): c.r(160 + k * 90, 190, 190 + k * 90, 250, (140, 170, 200), 12)
    c.r(350, 270, 510, 430, (140, 90, 50), 0); c.e(430, 270, 80, 60, (140, 90, 50))
    c.l([(430, 220), (430, 430)], (110, 70, 40), 4)
    for x in (400, 460): c.e(x, 350, 7, 7, GOLD)
    c.r(0, 430, 860, 490, (200, 186, 160))
    gx = 760 - min(1, t / 3) * 120
    kisi(c, gx, 300, .45, (170, 130, 110), (190, 100, 50), tip="kadin", yuz="saskin", bak=-1)
    c.e(gx + 44, 360, 22, 18, (200, 170, 120))
    return c


def guc(t):
    """saray penceresi önünde taçlı bir kadın silueti; elinde anahtar, etrafında parıltı"""
    c = C((60, 50, 90))
    c.e(430, 250, 250, 230, (90, 80, 130)); c.r(180, 250, 680, 490, (90, 80, 130))
    for k in range(5): c.r(215 + k * 90, 150, 265 + k * 90, 470, (70, 62, 110), 24)
    kisi(c, 430, 260, .95, PURP, (120, 60, 40), tip="kadin", yuz="mutlu")
    c.p([(380, 150), (396, 110), (414, 140), (430, 98), (446, 140), (464, 110), (480, 150)], GOLD)
    for x in (396, 430, 464): c.e(x, 112 if x != 430 else 100, 6, 6, RED)
    ky = 330 + s(t * 3) * 5
    c.l([(540, ky), (610, ky)], GOLD, 10); c.e(630, ky, 24, 24, None, GOLD, 8); c.r(560, ky, 570, ky + 24, GOLD); c.r(580, ky, 590, ky + 18, GOLD)
    for i, (x, y) in enumerate(((220, 110), (650, 160), (250, 380), (700, 400))):
        z = 12 + 6 * s(t * 6 + i * 2); c.l([(x - z, y), (x + z, y)], YEL, 5); c.l([(x, y - z), (x, y + z)], YEL, 5)
    return c


def danisman(t):
    """iki yakın dost bir masada harita/ferman üzerine eğilmiş konuşuyor"""
    c = C((250, 238, 218))
    c.r(0, 380, 860, 490, (160, 110, 70))
    kisi(c, 250, 200, .9, (60, 90, 150), (40, 30, 24), yuz="mutlu", bak=1)
    kisi(c, 610, 200, .9, (150, 50, 60), (70, 50, 40), yuz="mutlu", bak=-1)
    c.r(140, 330, 720, 400, (190, 140, 90), 10)
    y = 300 + s(t * 2) * 2
    c.r(300, y, 560, y + 60, (250, 236, 200), 6, (190, 160, 110), 3)
    c.l([(320, y + 30), (380, y + 20), (430, y + 40), (500, y + 24), (540, y + 36)], (70, 120, 180), 4)
    for x, yy in ((360, y + 18), (480, y + 42)): c.e(x, yy, 7, 7, RED)
    b = abs(s(t * 3))
    c.r(350, 70, 510, 130, WHITE, 24, (180, 180, 190), 3)
    for k in range(3): c.e(395 + k * 35, 100, 8 * (0.6 + 0.4 * ((k + int(t * 3)) % 3 == 0)), 8, GREY)
    c.p([(410, 128), (440, 128), (400, 150)], WHITE)
    return c


def kayip(t):
    """boş kalmış makam minderi, devrilmiş mühür ve savrulan kâğıtlar; gri, hüzünlü renkler"""
    c = C((206, 208, 214))
    c.r(0, 380, 860, 490, (160, 160, 168))
    c.r(260, 290, 600, 390, (140, 120, 150), 20); c.r(280, 250, 580, 300, (160, 140, 170), 20)
    for i in range(6):
        k = (t * .35 + i / 6) % 1; x = 150 + i * 110 + s(t * 2 + i) * 30; y = 60 + k * 330
        a = s(t * 3 + i) * 20
        c.p([(x - 22, y - 14 + a * .3), (x + 22, y - 14 - a * .3), (x + 22, y + 14 - a * .3), (x - 22, y + 14 + a * .3)], (240, 236, 226))
    c.e(700, 410, 40, 16, (120, 100, 90)); c.r(680, 360, 720, 410, (150, 120, 100), 8)
    c.l([(420, 120), (440, 160)], (90, 90, 100), 6); c.e(430, 100, 22, 22, None, (90, 90, 100), 6)
    return c


def taht(t):
    """altın işlemeli büyük taht, kırmızı halı, iki yanda sütun"""
    c = C((130, 40, 50))
    for x in (110, 750): c.r(x - 30, 40, x + 30, 490, (200, 160, 90)); c.r(x - 44, 30, x + 44, 56, (220, 180, 100), 6)
    c.p([(330, 490), (370, 360), (490, 360), (530, 490)], (180, 40, 50))
    c.r(320, 90, 540, 330, GOLD, 30); c.r(344, 120, 516, 300, (170, 40, 60), 24)
    c.e(430, 90, 60, 40, GOLD); c.e(430, 80, 14, 14, RED)
    c.r(290, 260, 570, 350, GOLD, 16); c.r(310, 270, 550, 320, (190, 50, 70), 14)
    c.r(300, 350, 340, 400, GOLD, 6); c.r(520, 350, 560, 400, GOLD, 6)
    for i in range(5):
        z = 10 + 6 * s(t * 5 + i * 1.3); x = 240 + i * 95; y = 60 + (i % 2) * 40
        c.l([(x - z, y), (x + z, y)], YEL, 4); c.l([(x, y - z), (x, y + z)], YEL, 4)
    return c


def dunya(t):
    """dönen dünya, etrafında küçük televizyon ekranları; milyonlarca izleyici"""
    c = C((220, 234, 250))
    cx, cy = 430, 260
    c.e(cx, cy, 160, 160, (90, 150, 220), (60, 110, 180), 6)
    off = (t * 40) % 320
    for k, (dx, dy, rx, ry) in enumerate(((-60, -60, 60, 40), (40, 30, 70, 50), (-30, 90, 40, 30), (80, -80, 40, 30))):
        x = cx + ((dx + off) % 320) - 160
        if abs(x - cx) < 130: c.e(x, cy + dy, rx * (1 - abs(x - cx) / 200), ry, (110, 180, 110))
    c.e(cx, cy, 160, 160, None, (60, 110, 180), 6)
    for i in range(6):
        a = t * .6 + i * math.pi / 3; x = cx + 290 * math.cos(a); y = cy + 190 * math.sin(a)
        c.r(x - 46, y - 32, x + 46, y + 32, DARK, 8); c.r(x - 38, y - 24, x + 38, y + 24, (250, 220, 140), 4)
        c.p([(x - 10, y - 12), (x - 10, y + 12), (x + 12, y)], RED)
    return c


SAHNE = {"eski": eski, "saray": saray, "guc": guc, "danisman": danisman, "kayip": kayip, "taht": taht, "dunya": dunya}
