# 085 film tahmin #1 – bölüme özel çizimler (860x490). C, kisi, ev, kalp, math, RED, GOLD, WHITE, OL, SK hazır gelir.
# Genel çizimler: deniz dibi, kasa, yaşlı kadın, para, ressam, çizim, gemi + buzdağı, filika, kolye. Film karesi/afiş/karakter benzetmesi YOK.
s = math.sin
NAVY = (30, 52, 96); SEA = (40, 90, 140); DEEP = (20, 46, 84); PINK = (236, 120, 150); CREAM = (255, 246, 228); BLUE = (70, 130, 220)


def deniz(t):
    """okyanus dibi: kum, yosun, kabarcıklar, ışıklı küçük denizaltı ve hazine sandığı"""
    c = C(DEEP)
    for i in range(6): c.r(0, i * 40, 860, i * 40 + 40, (20 + i * 2, 46 + i * 4, 84 + i * 6))
    c.p([(0, 420), (200, 400), (420, 430), (640, 405), (860, 425), (860, 490), (0, 490)], (194, 170, 120))
    for x in (90, 300, 720):
        for k in range(3): c.l([(x + k * 14, 430), (x + k * 14 + 12 * s(t * 2 + k), 360), (x + k * 14, 320)], (60, 140, 90), 7)
    c.r(560, 360, 680, 430, (140, 90, 50), 10, (90, 56, 30), 5); c.a(620, 362, 60, 30, 180, 360, (120, 76, 40), 10)
    c.r(610, 380, 630, 400, GOLD, 4)
    for i in range(4): c.e(580 + i * 30, 350 - 6 * s(t * 3 + i), 8, 8, GOLD)
    sx = 250 + 30 * s(t * .8)
    c.p([(sx + 140, 200), (sx + 220, 150), (sx + 220, 250)], (180, 180, 190))
    c.e(sx, 200, 150, 56, (236, 240, 244), OL, 5); c.r(sx - 30, 130, sx + 40, 160, (230, 110, 60), 10, OL, 5)
    for k in range(3): c.e(sx - 70 + k * 60, 200, 18, 18, (150, 210, 240), OL, 4)
    c.p([(sx - 150, 190), (sx - 380, 120), (sx - 380, 290)], (70, 100, 140))
    for i in range(6):
        by = 400 - ((t * 60 + i * 70) % 400); c.e(120 + i * 120 + 10 * s(t + i), by, 8, 8, None, (170, 210, 240), 3)
    return c


def kasa(t):
    """açılan eski kasa: içinde sadece rulo kâğıt (kadın portresi çizimi), etrafta tortu"""
    c = C((214, 226, 232))
    c.r(220, 70, 640, 440, (90, 100, 110), 20, (50, 56, 64), 8); c.r(250, 100, 610, 410, (60, 66, 76), 12)
    k = min(1, t / 1.0)
    c.r(250, 100, 250 + 360 * (1 - k * .82), 410, (110, 120, 130), 12, (50, 56, 64), 6)
    c.e(250 + 360 * (1 - k * .82) - 50, 255, 30, 30, (180, 180, 186), OL, 5)
    if k > .5:
        y = 300 - 20 * min(1, (t - .5) / .6)
        c.r(380, y - 140, 560, y, CREAM, 6, (170, 150, 120), 4)
        c.e(470, y - 92, 26, 30, None, (90, 80, 70), 3); c.a(470, y - 110, 34, 30, 200, 340, (90, 80, 70), 3)
        c.l([(440, y - 60), (470, y - 50), (500, y - 60)], (90, 80, 70), 3); c.l([(430, y - 30), (510, y - 30)], (90, 80, 70), 3)
    for i in range(5): c.e(240 + i * 100, 450, 30, 8, (150, 150, 140))
    return c


def yasli(t):
    """çok yaşlı kadın telefonda; yanında çiçek, duvarda eski fotoğraflar"""
    c = C((250, 238, 226))
    for i, x in enumerate((80, 200, 690)): c.r(x, 60, x + 90, 160, (230, 214, 190), 6, (150, 110, 80), 5); c.e(x + 45, 100, 16, 18, (190, 170, 150))
    c.r(260, 330, 600, 490, (160, 90, 90), 30)
    kisi(c, 430, 260, 1.15, (130, 150, 200), (235, 235, 238), "kadin", "mutlu")
    for i in range(4): c.a(430, 214 + i * 6, 40, 4, 200, 340, (200, 150, 130), 2)
    c.r(500, 160, 524, 236, (40, 40, 48), 8)
    for i in range(3):
        r = 20 + ((t * 40 + i * 20) % 60); c.a(540, 190, r, r, 300, 420, (120, 170, 220), 4)
    c.r(700, 340, 780, 430, (120, 170, 200), 10); c.l([(740, 340), (740, 260)], (80, 150, 90), 5)
    for k in range(3): c.e(720 + k * 20, 250 - 10 * (k % 2), 16, 16, (240, 150, 170))
    return c


def para(t):
    """para sorunları: boş cüzdan, borç faturaları, kırmızı eksi; endişeli anne"""
    c = C((244, 236, 222))
    kisi(c, 250, 250, 1.05, (110, 70, 110), (60, 40, 32), "topuz", "saskin")
    c.r(470, 120, 760, 400, WHITE, 10, (170, 150, 120), 5)
    for i in range(5): c.l([(500, 160 + i * 40), (700 - (i % 2) * 60, 160 + i * 40)], (180, 180, 190), 6)
    c.t(700, 350, "−$", 70, RED)
    for i in range(3):
        x = 560 + i * 70; y = 70 + ((t * 70 + i * 40) % 90); c.r(x, y, x + 44, y + 26, (150, 200, 140), 4, (90, 140, 90), 3)
        c.l([(x + 22, y - 6), (x + 22, y - 30)], RED, 4); c.p([(x + 12, y - 8), (x + 32, y - 8), (x + 22, y + 4)], RED)
    c.r(0, 440, 860, 490, (150, 110, 80))
    c.r(330, 380, 440, 440, (120, 80, 50), 10); c.r(330, 380, 440, 400, (100, 64, 40), 10)
    return c


def ressam(t):
    """yoksul genç ressam: yamalı ceket, eskiz defteri; masada iskambil kartları ve bilet"""
    c = C((232, 240, 248))
    kisi(c, 260, 220, 1.05, (150, 120, 90), (200, 160, 90), yuz="mutlu")
    c.r(220, 330, 250, 360, (200, 170, 130), 4)
    c.r(330, 240, 450, 330, CREAM, 6, (150, 130, 100), 4); c.l([(350, 300), (380, 270), (410, 290), (430, 260)], (90, 90, 100), 3)
    c.r(0, 400, 860, 490, (140, 100, 70))
    for i in range(4):
        a = -18 + i * 12 + 3 * s(t * 2 + i); x = 560 + i * 44
        c.r(x, 300 + abs(a), x + 70, 400, WHITE, 8, (60, 60, 70), 4)
        c.t(x + 35, 340 + abs(a), ["A", "K", "Q", "J"][i], 34, RED if i % 2 else OL)
    ty = 220 - 14 * abs(s(t * 2))
    c.r(600, ty, 780, ty + 70, (250, 220, 120), 8, (180, 140, 60), 4); c.t(690, ty + 36, "TICKET", 34, (120, 80, 30))
    return c


def cizim(t):
    """şövalede yarım kalmış karakalem portre, kalem çiziyor; köşede kalp"""
    c = C((248, 236, 240))
    c.l([(330, 470), (430, 60)], (130, 90, 60), 10); c.l([(530, 470), (430, 60)], (130, 90, 60), 10)
    c.r(280, 80, 580, 380, WHITE, 6, (170, 150, 120), 5)
    k = min(1, t / 1.6)
    c.a(430, 200, 60, 74, 180, 180 + 360 * k, (70, 70, 80), 4)
    if k > .4: c.a(430, 180, 80, 70, 200, 340, (70, 70, 80), 4)
    if k > .7: c.l([(390, 300), (430, 330), (470, 300)], (70, 70, 80), 4)
    px = 430 + 60 * math.cos(t * 4); py = 200 + 74 * math.sin(t * 4)
    c.l([(px, py), (px + 60, py - 70)], (240, 190, 60), 10); c.p([(px, py), (px + 4, py - 12), (px + 10, py - 6)], OL)
    kalp(c, 700, 140 + 8 * s(t * 3), 40, PINK); kalp(c, 140, 300 + 8 * s(t * 3 + 1), 26, PINK)
    return c


def buzdagi(t):
    """gece: büyük yolcu gemisi, önünde buzdağı; yıldızlar, ay"""
    c = C((16, 24, 50))
    for i in range(18): c.e((i * 97) % 860, (i * 53) % 220, 2.5, 2.5, (240, 240, 255))
    c.e(760, 70, 30, 30, (250, 246, 220))
    c.r(0, 330, 860, 490, (20, 40, 80))
    sx = 120 + 40 * min(1, t / 2)
    c.p([(sx, 250), (sx + 480, 250), (sx + 440, 340), (sx + 30, 340)], (30, 30, 36))
    c.r(sx + 20, 200, sx + 440, 252, (240, 236, 226))
    for i in range(4): c.r(sx + 80 + i * 90, 120, sx + 120 + i * 90, 205, (230, 150, 50)); c.r(sx + 80 + i * 90, 120, sx + 120 + i * 90, 136, (30, 30, 36))
    for i in range(12): c.e(sx + 50 + i * 34, 226, 5, 5, (255, 230, 140))
    c.p([(640, 340), (700, 170), (760, 220), (830, 340)], (220, 236, 248)); c.p([(700, 170), (720, 260), (680, 340), (640, 340)], (180, 210, 236))
    if t > 1.6:
        for i in range(5): c.l([(sx + 470, 290), (sx + 470 + 30 * math.cos(i), 290 - 30 * math.sin(i + .5))], (255, 250, 200), 4)
    for i in range(6): c.a(100 + i * 140 + 20 * s(t), 360, 40, 8, 200, 340, (60, 100, 150), 3)
    return c


def filika(t):
    """dalgalı soğuk deniz: kadın ve çocuklar küçük bir filikada; gökyüzünde yıldızlar"""
    c = C((20, 30, 60))
    for i in range(14): c.e((i * 131) % 860, (i * 47) % 160, 2.5, 2.5, (240, 240, 255))
    c.r(0, 300, 860, 490, (30, 60, 100))
    by = 300 + 8 * s(t * 2)
    kisi(c, 330, by - 40, .5, (190, 80, 100), (70, 40, 28), "kadin", "saskin")
    kisi(c, 410, by - 20, .38, (240, 170, 60), (50, 36, 28), "cocuk", "saskin")
    kisi(c, 480, by - 40, .5, (120, 120, 170), (40, 30, 26), "kadin", "duz")
    c.r(0, by + 40, 860, 490, (30, 60, 100))
    c.p([(240, by), (580, by), (540, by + 60), (280, by + 60)], (240, 240, 236)); c.r(240, by - 8, 580, by + 6, (200, 80, 60), 4)
    for i in range(7): c.a(60 + i * 130 + 16 * s(t * 2 + i), 420 + (i % 2) * 30, 50, 10, 200, 340, (120, 170, 220), 4)
    for i in range(5): c.e(680 + i * 30, 120 + 20 * s(t + i), 3, 3, (230, 240, 255))
    return c


def kolye(t):
    """denize düşen mavi taşlı kolye: parıltılar, dalgalar, altta karanlık deniz"""
    c = C((200, 226, 246))
    c.r(0, 300, 860, 490, (40, 90, 150))
    for i in range(6): c.a(80 + i * 150 + 10 * s(t * 2 + i), 300, 50, 10, 200, 340, WHITE, 4)
    y = 80 + min(1, t / 2.2) * 300
    for k in range(10):
        a = math.pi * (k / 9); c.e(430 + 70 * math.cos(a), y - 70 * math.sin(a) + 10, 6, 6, (230, 230, 240))
    c.p([(430, y + 6), (468, y + 46), (430, y + 96), (392, y + 46)], BLUE); c.p([(430, y + 16), (452, y + 46), (430, y + 76), (408, y + 46)], (150, 200, 255))
    for i in range(4):
        z = 10 + 6 * s(t * 6 + i * 2); x = 430 + [-110, 110, -70, 90][i]; yy = y + [20, 40, 90, 110][i]
        c.l([(x - z, yy), (x + z, yy)], WHITE, 4); c.l([(x, yy - z), (x, yy + z)], WHITE, 4)
    if y > 300:
        for i in range(3): r = 30 + i * 30 + (t * 30) % 30; c.a(430, 300, r, r * .25, 0, 360, (220, 240, 255), 3)
    return c


SAHNE = {"deniz": deniz, "kasa": kasa, "yasli": yasli, "para": para, "ressam": ressam, "cizim": cizim, "buzdagi": buzdagi, "filika": filika, "kolye": kolye}
