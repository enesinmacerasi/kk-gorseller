# 091 B1 hikâye #1 – fırıncı Lily (860x490). C, kisi, ev, kalp, math, RED, GOLD, WHITE, OL, SK hazır gelir.
s = math.sin
CREAM = (255, 246, 228); BROWN = (190, 120, 60); DBROWN = (120, 74, 50); GREY = (120, 124, 136); DARK = (30, 32, 44)
LILY = dict(ust=(120, 170, 110), sac=(200, 110, 50), tip="kadin")
YASLI = dict(ust=(110, 100, 90), sac=(210, 210, 210))


def somun(c, x, y, k=1.0):
    c.e(x, y, 46 * k, 26 * k, BROWN, DBROWN, 3)
    for i in (-1, 0, 1): c.l([(x + i * 18 * k - 8 * k, y - 12 * k), (x + i * 18 * k + 8 * k, y + 4 * k)], (240, 200, 150), 4 * k)


def firin(t):
    """sakin kasabada küçük fırın: tabelada ekmek, vitrin, ağaçlar"""
    c = C((206, 230, 248)); c.e(720, 80, 40, 40, GOLD)
    c.r(0, 380, 860, 490, (150, 196, 140))
    c.r(230, 140, 630, 400, (250, 236, 214)); c.p([(210, 140), (650, 140), (590, 70), (270, 70)], (190, 80, 70))
    c.r(300, 110, 560, 160, WHITE, 12, DBROWN, 4); somun(c, 430, 135, .7)
    c.r(260, 200, 420, 320, (190, 220, 240), 6, DBROWN, 5)
    for i in range(3): somun(c, 290 + i * 48, 300, .45)
    c.r(460, 220, 590, 400, DBROWN, 8); c.e(570, 310, 6, 6, GOLD)
    for i in range(5): c.p([(230 + i * 80, 170), (310 + i * 80, 170), (300 + i * 80, 196), (240 + i * 80, 196)], RED if i % 2 else WHITE)
    for x in (110, 760): c.r(x - 8, 300, x + 8, 390, DBROWN); c.e(x, 280, 54, 50, (110, 170, 110))
    for i in range(3): c.a(440 + s(t * 2 + i) * 8, 60 - i * 20, 12, 12, 90, 270, (220, 220, 226), 4)
    return c


def ekmek(t):
    """sabah beşte Lily fırına ekmek sürer; saat 5, fırının içi turuncu"""
    c = C((255, 236, 214))
    c.e(130, 100, 56, 56, WHITE, DARK, 6); c.l([(130, 100), (130, 62)], DARK, 6); c.l([(130, 100), (100, 118)], DARK, 6); c.t(130, 190, "05:00", 40, DARK)
    c.r(460, 120, 800, 440, (150, 150, 160), 30); c.e(630, 290, 130, 110, (60, 40, 30))
    f = 90 + 10 * s(t * 8); c.e(630, 320, f + 10, 60, (255, 150, 40)); c.e(630, 330, f - 30, 36, (255, 210, 80))
    kisi(c, 300, 230, 1.05, **LILY, yuz="mutlu", bak=1)
    c.r(262, 84, 338, 100, WHITE, 6); c.r(276, 30, 324, 90, WHITE, 18)
    x = 360 + min(1, (t % 2) / 1.2) * 180; c.l([(330, 330), (x, 300)], (200, 160, 110), 10); c.r(x - 30, 292, x + 50, 306, (200, 160, 110), 4); somun(c, x + 10, 280, .6)
    return c


def yagmur(t):
    """yağmurlu sabah: kapıdan giren şemsiyesiz, ıslak yaşlı adam; boş cüzdan"""
    c = C((120, 136, 160))
    for i in range(40):
        x = (i * 73) % 860; y = (i * 57 + t * 500) % 520 - 20; c.l([(x, y), (x - 6, y + 22)], (200, 220, 240), 3)
    c.r(120, 60, 420, 470, DBROWN, 10); c.r(150, 90, 390, 470, (250, 236, 214))
    kisi(c, 270, 240, 1.0, **YASLI, yuz="duz")
    c.r(560, 250, 700, 340, (90, 60, 40), 10); c.r(560, 250, 700, 280, (110, 76, 52), 10)
    c.t(630, 200, "0", 70, WHITE)
    for i in range(3): c.e(230 + i * 40, 120 + (t * 80 + i * 30) % 60, 6, 9, (170, 200, 240))
    return c


def ikram(t):
    """Lily tezgâhın üstünden sıcak ekmeği uzatır, adam gülümser; tabelada BEDAVA değil kalp"""
    c = C((255, 240, 220))
    c.r(0, 360, 860, 490, (190, 140, 90))
    kisi(c, 240, 220, 1.0, **LILY, yuz="mutlu", bak=1)
    kisi(c, 620, 230, 1.0, **YASLI, yuz="mutlu", bak=-1)
    c.l([(300, 330), (400, 310)], LILY["ust"], 22); c.l([(560, 330), (470, 310)], YASLI["ust"], 22)
    somun(c, 435, 296, .8)
    for i in range(3): c.a(420 + i * 16 + s(t * 3 + i) * 5, 250, 8, 14, 90, 270, (210, 210, 216), 3)
    kalp(c, 435, 130 + s(t * 4) * 6, 26)
    return c


def kapi(t):
    """adam kapıdan çıkıp gidiyor, elinde ekmek; başının üstünde soru işaretli isim kartı"""
    c = C((190, 206, 226))
    c.r(0, 400, 860, 490, (150, 150, 158))
    c.r(80, 80, 330, 400, DBROWN, 10); c.r(100, 100, 310, 400, (250, 236, 214))
    x = 470 + min(1, t / 2) * 160
    kisi(c, x, 250, .85, **YASLI, yuz="mutlu", bak=1); somun(c, x + 70, 320, .5)
    c.r(x - 80, 90, x + 80, 150, WHITE, 14, DARK, 4); c.t(x, 121, "? ? ?", 44, RED)
    for k in range(3): c.l([(x - 100 - k * 24, 300 + k * 20), (x - 130 - k * 24, 300 + k * 20)], WHITE, 3)
    return c


def gazete(t):
    """gazete sayfası: başlıkta fırın çizimi, sütunlar, yanında kahve"""
    c = C((236, 232, 222)); y = 50 + s(t * 2) * 3
    c.r(200, y, 660, y + 400, (250, 248, 240), 8, (170, 170, 170), 4)
    c.r(230, y + 24, 630, y + 70, DARK, 4); c.t(430, y + 48, "GAZETE", 40, WHITE)
    c.r(240, y + 90, 420, y + 230, (220, 210, 190), 4); c.r(270, y + 150, 390, y + 225, (250, 236, 214)); c.p([(260, y + 150), (400, y + 150), (330, y + 110)], (190, 80, 70)); somun(c, 330, y + 190, .5)
    for i in range(6): c.r(440, y + 96 + i * 22, 630, y + 106 + i * 22, (190, 190, 196), 4)
    for i in range(7): c.r(240, y + 250 + i * 20, 630 if i % 3 else 560, y + 260 + i * 20, (190, 190, 196), 4)
    c.r(720, 300, 800, 390, WHITE, 10, DARK, 4); c.a(808, 340, 20, 24, 270, 90, DARK, 5)
    for i in range(3): c.a(745 + i * 14 + s(t * 3 + i) * 4, 270, 6, 12, 90, 270, (180, 180, 186), 3)
    return c


def kuyruk(t):
    """fırının önünde uzun kuyruk"""
    c = C((206, 230, 248)); c.r(0, 380, 860, 490, (180, 180, 186))
    c.r(20, 120, 250, 400, (250, 236, 214)); c.p([(0, 120), (270, 120), (230, 60), (40, 60)], (190, 80, 70)); c.r(90, 250, 180, 400, DBROWN, 6)
    cols = [(80, 120, 200), (200, 90, 90), (90, 160, 110), (190, 150, 70), (150, 100, 190), (70, 150, 170)]
    for i in range(6):
        x = 300 + i * 95; kisi(c, x, 270 + s(t * 3 + i) * 3, .55, cols[i], [(50, 36, 28), (90, 60, 40), (30, 24, 20)][i % 3], "kadin" if i % 2 else "erkek", "mutlu", -1)
    return c


def okuma(t):
    """Lily gazeteyi okur, şaşırır; başının üstünde ünlem"""
    c = C((252, 236, 220))
    kisi(c, 430, 210, 1.15, **LILY, yuz="saskin")
    y = 310 + s(t * 2) * 3; c.r(270, y, 590, y + 170, (250, 248, 240), 6, (160, 160, 160), 4); c.l([(430, y), (430, y + 170)], (190, 190, 196), 3)
    for i in range(5): c.r(290, y + 20 + i * 28, 410, y + 30 + i * 28, (190, 190, 196), 4); c.r(450, y + 20 + i * 28, 570, y + 30 + i * 28, (190, 190, 196), 4)
    c.t(600, 90 + s(t * 7) * 6, "!", 110, RED)
    return c


def yazar(t):
    """yaşlı adam masada daktiloyla yazıyor; kâğıtta kalp"""
    c = C((230, 226, 246))
    c.r(580, 60, 800, 240, (200, 220, 236), 12, DBROWN, 8)
    for i in range(4): c.r(600, 80 + i * 40, 640, 110 + i * 40, [RED, GOLD, (120, 180, 220), (150, 200, 120)][i], 4)
    kisi(c, 300, 200, 1.0, **YASLI, yuz="mutlu", bak=1)
    c.r(0, 360, 860, 490, (150, 110, 80))
    c.r(360, 300, 560, 370, (60, 64, 72), 14)
    for i in range(8): c.e(385 + i * 24, 330 + (i % 2) * 14, 8, 8, (200, 200, 206))
    py = 230 - min(1, t / 2) * 20; c.r(400, py, 520, 300, WHITE, 4, (170, 170, 170), 2); kalp(c, 460, py + 30, 14)
    for i in range(3): c.r(412, py + 52 + i * 8, 508, py + 56 + i * 8, (190, 190, 196))
    return c


def mutlu(t):
    """kalabalık fırında mutlu Lily, raflar dolu; kapıda ihtiyacı olana ekmek"""
    c = C((255, 240, 214))
    for k in range(2):
        y = 80 + k * 90; c.r(40, y + 60, 360, y + 70, DBROWN)
        for i in range(5): somun(c, 80 + i * 62, y + 44, .5)
    kisi(c, 560, 220, 1.05, **LILY, yuz="mutlu", bak=1)
    c.r(0, 380, 860, 490, (190, 140, 90))
    somun(c, 700, 330, .7); c.l([(620, 340), (680, 334)], LILY["ust"], 20)
    kisi(c, 800, 300, .6, (90, 90, 110), (60, 50, 40), yuz="mutlu", bak=-1)
    for i in range(5): kalp(c, (i * 173 + 60) % 860, 480 - (t * 60 + i * 80) % 480, 12, (240, 110, 130))
    return c


SAHNE = {"firin": firin, "ekmek": ekmek, "yagmur": yagmur, "ikram": ikram, "kapi": kapi, "gazete": gazete, "kuyruk": kuyruk, "okuma": okuma, "yazar": yazar, "mutlu": mutlu}
