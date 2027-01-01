"""DİZİ TAHMİN (Enes, 29 Aralık: "bu dizi anlatma konsepti tutuyor, bizim topuzlu hoca anlatsın") – AYDINLIK KART.
Türkçe kanca → 10 İngilizce ipucu (belirsizden belirgine) → Türkçe kapanış; dizinin adı videoda ve açıklamada SÖYLENMEZ.
Hoca (K2) video boyunca ekranda. Üstte kendi çizimlerimiz (afiş, sahne, oyuncu yüzü YOK), altında kelime = Türkçesi hapı, göğüs hizasında
kelime kelime vurgulu altyazı. Ses: dizi_ses.py. Kullanım: python3 kart_dizi.py <klasör> <cikti.mp4> [muzik.mp3]  (ONLY=1,8 önizleme)"""
import json, math, os, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw
import kart as K, anlatici_ornek as AN, tasarim_ornek as TS, karistir
from kart import W, H, F, BEBAS, FIRA, FIRA_B, INK, WHITE

FPS = 30; GAP = .12; Q = 2
BX = (110, 372, 970, 862); CW, CH = BX[2] - BX[0], BX[3] - BX[1]
SK = (242, 200, 166); OL = (44, 32, 30); RED = (222, 60, 70); GOLD = (250, 200, 70)
OUT = "/tmp/kart_dizi_frames"; EK = {}


class C:
    """2x çizim yüzeyi, koordinatlar 860x490"""
    def __init__(s, bg): s.im = Image.new("RGBA", (CW * Q, CH * Q), bg + (255,)); s.d = ImageDraw.Draw(s.im)
    def e(s, x, y, rx, ry, f, o=None, w=4): s.d.ellipse([(x - rx) * Q, (y - ry) * Q, (x + rx) * Q, (y + ry) * Q], fill=f, outline=o, width=w * Q)
    def r(s, x0, y0, x1, y1, f, rad=0, o=None, w=4): s.d.rounded_rectangle([x0 * Q, y0 * Q, x1 * Q, y1 * Q], rad * Q, fill=f, outline=o, width=w * Q)
    def p(s, pts, f): s.d.polygon([(x * Q, y * Q) for x, y in pts], fill=f)
    def l(s, pts, f, w=5): s.d.line([(x * Q, y * Q) for x, y in pts], fill=f, width=int(w * Q), joint="curve")
    def a(s, x, y, rx, ry, a0, a1, f, w=5): s.d.arc([(x - rx) * Q, (y - ry) * Q, (x + rx) * Q, (y + ry) * Q], a0, a1, fill=f, width=int(w * Q))
    def t(s, x, y, t, size, f, path=BEBAS): s.d.text((x * Q, y * Q), t, font=F(path, size * Q), fill=f, anchor="mm")


def kalp(c, x, y, s, f=RED):
    c.e(x - s * .5, y - s * .3, s * .56, s * .56, f); c.e(x + s * .5, y - s * .3, s * .56, s * .56, f)
    c.p([(x - s * 1.0, y - s * .05), (x + s * 1.0, y - s * .05), (x, y + s * 1.15)], f)


def kisi(c, x, y, s=1.0, ust=(60, 90, 150), sac=(60, 40, 32), tip="erkek", yuz="mutlu", bak=0):
    """x,y = çene altı; s ölçek. tip: erkek/kadin/topuz/cocuk"""
    k = lambda v: v * s
    if tip == "kadin": c.r(x - k(66), y - k(140), x + k(66), y + k(46), sac, k(56))
    c.r(x - k(80), y + k(18), x + k(80), y + k(420), ust, k(46)); c.r(x - k(17), y - k(16), x + k(17), y + k(34), SK, k(8))
    c.e(x, y - k(62), k(54), k(64), SK, OL, 3)
    if tip == "topuz": c.e(x, y - k(146), k(30), k(28), sac)
    b = [(x - k(57)) * Q, (y - k(134)) * Q, (x + k(57)) * Q, (y - k(34)) * Q]; c.d.chord(b, 180, 360, fill=sac)
    ey = y - k(58)
    for i in (-1, 1):
        ex = x + i * k(21) + bak * k(6)
        if yuz == "asik": kalp(c, ex, ey, k(9)); continue
        c.e(ex, ey, k(5.5), k(7), OL)
        if yuz == "kizgin": c.l([(ex - i * k(13), ey - k(9)), (ex + i * k(13), ey - k(20))], OL, 4 * s)
        elif yuz == "saskin": c.a(ex, ey - k(16), k(12), k(8), 200, 340, OL, 4 * s)
    my = y - k(26)
    if yuz in ("mutlu", "asik"): c.a(x, my - k(8), k(18), k(13), 20, 160, OL, 4 * s)
    elif yuz == "kizgin": c.a(x, my + k(9), k(17), k(11), 200, 340, OL, 4 * s)
    elif yuz == "saskin": c.e(x, my + k(2), k(8), k(10), (176, 64, 74))
    else: c.l([(x - k(12), my), (x + k(12), my)], OL, 4 * s)


def ev(c, x, y, w, h, isik=(255, 226, 140)):
    c.r(x, y, x + w, y + h, (250, 246, 236)); c.p([(x - 26, y), (x + w + 26, y), (x + w - 40, y - 74), (x + 40, y - 74)], (178, 84, 66))
    n = 5; g = w / n
    for r_ in range(2):
        for i in range(n):
            if r_ == 1 and i == 2: c.r(x + g * i + g * .2, y + h * .56, x + g * i + g * .8, y + h, (120, 74, 50), 10)
            else: c.r(x + g * i + g * .24, y + h * (.12 + .46 * r_), x + g * i + g * .76, y + h * (.40 + .46 * r_), isik, 6, (150, 130, 110), 3)


def sahne(ad, t):
    s = math.sin
    if ad in EK: return EK[ad](t).im.resize((CW, CH), Image.LANCZOS)  # bölüme özel çizim: <klasör>/sahne_ek.py
    if ad == "yali":
        c = C((190, 226, 246)); c.e(730, 80, 42, 42, GOLD); c.e(180 + t * 8, 90, 60, 22, WHITE); c.e(225 + t * 8, 74, 44, 26, WHITE)
        c.p([(0, 300), (160, 190), (330, 290), (560, 180), (860, 300), (860, 360), (0, 360)], (134, 186, 140)); ev(c, 230, 170, 400, 180)
        c.r(0, 350, 860, 490, (62, 134, 188)); c.r(190, 346, 670, 362, (170, 150, 124))
        for i in range(12):
            x = (i * 80 + t * 22) % 940 - 40; y = 390 + (i % 3) * 32; c.a(x, y, 26, 9, 200, 340, (170, 212, 238), 4)
        bx = 120 + t * 14; by = 412 + s(t * 2) * 4; c.p([(bx - 50, by), (bx + 50, by), (bx + 32, by + 26), (bx - 32, by + 26)], WHITE); c.p([(bx, by - 6), (bx, by - 76), (bx + 40, by - 6)], RED)
    elif ad == "aile":
        c = C((255, 240, 214)); c.r(560, 60, 730, 230, WHITE, 6, (150, 100, 60), 12); c.e(645, 150, 34, 40, (205, 200, 196)); c.r(604, 192, 686, 222, (205, 200, 196), 16)
        c.l([(674, 66), (724, 116)], OL, 14)
        kisi(c, 300, 236 + s(t * 2) * 3, 1.15, (52, 60, 84), (112, 108, 108), yuz="duz"); kisi(c, 130, 352, .8, (240, 150, 170), (90, 56, 36), "kadin"); kisi(c, 464, 368, .74, (90, 160, 210), (60, 40, 30))
    elif ad == "dugun":
        c = C((255, 228, 234))
        for i in range(16): kx = (i * 97) % 860; ky = (i * 61 + t * 60) % 520 - 15; c.e(kx, ky, 6, 6, [(255, 180, 60), RED, (120, 180, 230)][i % 3])
        kisi(c, 300, 250, 1.2, (46, 50, 66), (128, 124, 124)); c.p([(300, 285), (272, 270), (272, 302)], RED); c.p([(300, 285), (328, 270), (328, 302)], RED)
        c.r(478, 96, 642, 480, (255, 250, 250), 70); kisi(c, 560, 262, 1.12, WHITE, (70, 40, 28), "kadin"); c.e(560, 130, 44, 10, (240, 214, 120))
        kalp(c, 430, 120 + s(t * 4) * 6, 30)
    elif ad == "anne":
        c = C((255, 214, 200)); j = s(t * 28) * 3
        for i in range(3):
            y = 80 - ((t * 60 + i * 34) % 100); c.e(330 + s(i + t * 3) * 10, y + 66, 15, 11, WHITE); c.e(530 + s(i + t * 3) * 10, y + 66, 15, 11, WHITE)
        kisi(c, 430 + j, 280, 1.4, (128, 50, 110), (120, 60, 34), "topuz", "kizgin"); c.e(430 - 76 + j, 238, 8, 12, GOLD); c.e(430 + 76 + j, 238, 8, 12, GOLD)
        for x, q in ((150, 1), (710, -1)): c.p([(x, 90), (x + 46 * q, 170), (x + 14 * q, 170), (x + 52 * q, 270), (x - 34 * q, 158), (x, 158)], (250, 170, 50))
    elif ad == "yegen":
        c = C((214, 232, 250)); ev(c, 60, 150, 380, 250); c.r(0, 398, 860, 490, (150, 196, 140))
        kisi(c, 630, 262 + s(t * 2.4) * 4, 1.25, (40, 108, 120), (44, 30, 24)); c.p([(562, 158), (600, 116), (690, 110), (702, 160), (650, 140)], (44, 30, 24))
        for i, (x, y) in enumerate(((520, 90), (760, 130), (740, 300))):
            z = 13 + 6 * s(t * 5 + i * 2); c.p([(x, y - z * 1.8), (x + z * .4, y - z * .4), (x + z * 1.6, y), (x + z * .4, y + z * .4), (x, y + z * 1.8), (x - z * .4, y + z * .4), (x - z * 1.6, y), (x - z * .4, y - z * .4)], GOLD)
    elif ad == "ask":
        c = C((255, 214, 222))
        for i in range(8): kalp(c, (i * 113 + 40) % 860, 500 - (t * 70 + i * 67) % 560, 13 + i % 3 * 5, (250, 160, 178))
        kisi(c, 280, 264, 1.25, (190, 52, 74), (70, 40, 28), "kadin", "asik"); kisi(c, 580, 264, 1.25, (40, 108, 120), (44, 30, 24), yuz="asik"); kalp(c, 430, 190, 46 + 7 * s(t * 6))
    elif ad == "gizli":
        c = C((34, 40, 74)); c.e(720, 90, 46, 46, (250, 236, 180)); c.e(740, 78, 42, 42, (34, 40, 74))
        for i in range(14): c.e((i * 137) % 860, (i * 53) % 200 + 14, 3, 3, (240, 240, 255))
        kisi(c, 300, 290, 1.1, (190, 52, 74), (70, 40, 28), "kadin", "duz", 1); kisi(c, 520, 290, 1.1, (40, 108, 120), (44, 30, 24), yuz="duz", bak=-1)
        c.r(200, 380, 640, 490, (44, 92, 66), 40)
        for i in range(7): c.e(200 + i * 74, 388, 48, 34, (44, 92, 66))
        c.e(410, 130, 88, 54, WHITE); c.p([(390, 176), (430, 176), (410, 206)], WHITE); c.t(410, 134, "ŞŞŞ!", 60, (34, 40, 74))
    elif ad == "yuzuk":
        c = C((236, 226, 250)); y = 300 + s(t * 2) * 5
        c.e(430, y, 112, 112, None, (222, 170, 50), 26); c.p([(372, y - 164), (488, y - 164), (522, y - 128), (430, y - 52), (338, y - 128)], (150, 220, 246))
        c.p([(372, y - 164), (430, y - 128), (338, y - 128)], (206, 242, 252)); c.p([(488, y - 164), (522, y - 128), (430, y - 128)], (110, 190, 226))
        for i, (x, yy) in enumerate(((250, 130), (620, 120), (660, 300), (200, 310))): z = 16 + 8 * s(t * 6 + i * 1.7); c.l([(x - z, yy), (x + z, yy)], GOLD, 6); c.l([(x, yy - z), (x, yy + z)], GOLD, 6)
        for x in (90, 770): c.t(x, 230, "?!", 130, (150, 110, 210))
    elif ad == "sofor":
        c = C((226, 238, 226)); c.r(0, 400, 860, 490, (120, 124, 130)); x = 40
        c.p([(x + 100, 290), (x + 160, 200), (x + 360, 200), (x + 430, 290)], (30, 34, 44)); c.p([(x + 124, 288), (x + 170, 216), (x + 250, 216), (x + 250, 288)], (170, 210, 230)); c.p([(x + 264, 288), (x + 264, 216), (x + 350, 216), (x + 402, 288)], (170, 210, 230))
        c.r(x + 10, 284, x + 500, 384, (30, 34, 44), 34); c.e(x + 486, 322, 13, 13, GOLD)
        for wx in (x + 120, x + 390): c.e(wx, 386, 46, 46, (20, 20, 24)); c.e(wx, 386, 20, 20, (190, 190, 196))
        kisi(c, 690, 262, 1.15, (52, 60, 84), (40, 28, 24), yuz="saskin", bak=-1); c.r(622, 96, 758, 138, (24, 28, 44), 16); c.r(612, 132, 750, 146, (12, 14, 24), 7); c.t(690, 60 + s(t * 7) * 5, "!", 84, RED)
    elif ad == "tv":
        c = C((44, 40, 66)); g = int(20 * s(t * 5)); c.r(230, 60, 630, 300, (18, 18, 24), 20); c.r(248, 78, 612, 282, (120 + g, 160 + g, 210 + g), 10); c.t(430, 164, "SON", 90, WHITE); c.t(430, 238, "BÖLÜM", 60, WHITE); c.r(380, 300, 480, 322, (18, 18, 24))
        for i in range(9):
            x = 50 + i * 95; y = 424 + (i % 2) * 14 + s(t * 4 + i) * 4; c.e(x, y, 34, 38, [(90, 60, 44), (40, 30, 30), (128, 80, 44)][i % 3]); c.r(x - 48, y + 32, x + 48, 520, [(200, 90, 90), (80, 130, 180), (90, 160, 110), (190, 150, 70)][i % 4], 24)
    else: raise KeyError(f"sahne yok: {ad} (sahne_ek.py'ye ekle)")
    return c.im.resize((CW, CH), Image.LANCZOS)


def hazirla(folder):
    c = json.load(open(folder + "/icerik.json")); T0 = 0.0; parts = {}
    for ad in ("giris", "ipucu", "kapanis"):
        import ses
        parts[ad] = (T0, [(w, a + T0, b + T0) for w, a, b in json.load(open(f"{folder}/zaman_{ad}.json"))]); T0 += ses.dur(f"{folder}/ses_{ad}.mp3") + GAP
    kurgu = folder + "/ses_kurgu.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *sum([["-i", f"{folder}/ses_{a}.mp3"] for a in parts], []), "-filter_complex",
                    ";".join(f"[{i}:a]apad=pad_dur={GAP}[a{i}]" for i in range(3)) + ";[a0][a1][a2]concat=n=3:v=0:a=1[o]", "-map", "[o]", "-ar", "44100", kurgu], check=True)
    q = 0; IP = []; W2 = parts["ipucu"][1]
    for x in c["ipuclari"]:
        n = len(x["en"].split()); ws = W2[q:q + n]; assert " ".join(w for w, _, _ in ws) == x["en"], x["en"]; q += n; IP.append(dict(x, ws=ws))
    for i, x in enumerate(IP): x["t0"] = x["ws"][0][1] - .1; x["t1"] = IP[i + 1]["ws"][0][1] - .1 if i + 1 < len(IP) else parts["kapanis"][0]
    def grup(ws):  # cümle sonunda böl, uzun cümleyi dengeli parçalara ayır (~27 harf)
        G, c_ = [], []
        for w in ws:
            c_.append(w)
            if w[0][-1] in ".?!":
                tot = sum(len(v[0]) + 1 for v in c_); n = math.ceil(tot / 27); g, L = [], 0
                for v in c_:
                    if g and L + len(v[0]) / 2 > tot * (len([1 for x in G if x[0][1] >= c_[0][1]]) + 1) / n: G.append(g); g = []
                    g.append(v); L += len(v[0]) + 1
                G.append(g); c_ = []
        return G
    G = grup(parts["giris"][1]) + sum([grup(x["ws"]) for x in IP], []) + grup(parts["kapanis"][1])
    return c, IP, G, parts["ipucu"][0], parts["kapanis"][0], T0 + .7, kurgu


def init(folder):
    global D, S, ENV
    D = hazirla_cache; S = K.Stil("defter"); ENV = K.env_of(D[-1], FPS)


def altyazi(img, G, t, y):
    g = None
    for i, x in enumerate(G):
        if x[0][1] - .05 <= t and (i + 1 == len(G) or t < G[i + 1][0][1] - .05): g = x
    if not g: return
    f = F(FIRA_B, 58); sp = 15
    while sum(f.getlength(w[0]) + sp for w in g) - sp > 900: f = F(FIRA_B, f.size - 2)
    tw = sum(f.getlength(w[0]) + sp for w in g) - sp; x = W / 2 - tw / 2
    box = (x - 34, y - 52, x + tw + 34, y + 52); TS.shadow(img, box, 28, off=(0, 8), blur=14, op=60); d = ImageDraw.Draw(img); d.rounded_rectangle(box, 28, fill=WHITE)
    for i, (w, a, b) in enumerate(g):
        on = a - .04 <= t < (g[i + 1][1] - .04 if i + 1 < len(g) else b + .25); wl = f.getlength(w)
        if on: d.rounded_rectangle((x - 9, y - 39, x + wl + 9, y + 39), 14, fill=S.p["acc"])
        d.text((x, y), w, font=f, fill=INK if t >= a - .04 else (150, 150, 158), anchor="lm"); x += wl + sp


def kare(i):
    c, IP, G, ti, tk, TT, _ = D; t = i / FPS; img = S.bg(); S.brand(img); p = S.p
    k = K.smooth((t - ti + .35) / .45); m = min(1, ENV[min(i, len(ENV) - 1)] * 1.7)
    if t > TT - .9: m = 0
    # hoca: girişte büyük, sonra küçülüp aşağı iner, hep ekranda
    sc = 1.32 - .52 * k; cy = 660 + (1055 - 660) * k; st = dict(S.hoca[3])
    g = AN.flat_girl(st, t, m, t * (1 if k < .5 else .3)); w2, h2 = int(W * sc), int(H * sc); g = g.resize((w2, h2), Image.LANCZOS)
    img.alpha_composite(g if sc == 1 else _yer(g, 540 - 540 * sc, cy - 600 * sc))
    if k < .4:
        B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); AN.hook_bubble(B, c["kanca_ekran"], c["rozet"], p["main"], 230); K.fade_layer(B, 1 - k / .4); img.alpha_composite(B)
    if t >= ti - .1:
        lt = t - ti + .1; n = max([j for j, x in enumerate(IP) if x["t0"] <= t] or [0]); x = IP[n]; son = t >= tk
        S.head(img, c["baslik_ekran"], f"SEVİYE {c['seviye']} · {c.get("sayac", "İPUCU")} {n + 1} / {len(IP)}", lt)
        q = K.back((lt if n == 0 else t - x["t0"]) / .3); bw = .86 + .14 * min(1.03, q)
        sh = sahne(x["sahne"], t - x["t0"]) if not son else None
        if son:
            z = C(p["main"]); z.t(430, 236, "?", 400, WHITE); sh = z.im.resize((CW, CH), Image.LANCZOS)
        M = Image.new("L", (CW * 2, CH * 2), 0); ImageDraw.Draw(M).rounded_rectangle((0, 0, CW * 2 - 1, CH * 2 - 1), 80, fill=255); sh.putalpha(M.resize((CW, CH), Image.LANCZOS))
        ImageDraw.Draw(sh).rounded_rectangle((0, 0, CW - 1, CH - 1), 40, outline=p["main"], width=9)
        TS.shadow(img, BX, 40, op=45); s2 = sh.resize((int(CW * bw), int(CH * bw)), Image.LANCZOS); K.fade_layer(s2, min(1, lt / .3)); img.alpha_composite(_yer(s2, 540 - s2.width / 2, (BX[1] + BX[3]) / 2 - s2.height / 2))
        if son: S.big_chip(img, 862, c["kapanis_ekran"], t - tk, size=78)
        else:
            tw = next((a for w, a, b in x["ws"] if w.strip(".,?!").lower() == x["kelime"].split()[0]), x["t0"])
            if t >= tw:
                kk = max(.05, K.back((t - tw) / .28)); f1 = F(FIRA_B, 46); a, b = x["kelime"], " = " + x["tr"]; wa, wb = f1.getlength(a), f1.getlength(b)
                L = Image.new("RGBA", (int(wa + wb + 76), 88), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rounded_rectangle((0, 0, L.width - 1, 87), 44, fill=p["dark"]); d.text((38, 43), a, font=f1, fill=p["acc"], anchor="lm"); d.text((38 + wa, 43), b, font=f1, fill=WHITE, anchor="lm")
                L = L.resize((int(L.width * kk), int(88 * kk)), Image.LANCZOS); img.alpha_composite(L, (540 - L.width // 2, 862 - L.height // 2))
    altyazi(img, G, t, 1385 if k > .5 else 1300)
    img.convert("RGB").save(f"{OUT}/{i:05d}.jpg", quality=92)


def _yer(g, x, y):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.paste(g, (int(round(x)), int(round(y)))); return L


if __name__ == "__main__":
    folder, out = sys.argv[1:3]; muz = sys.argv[3] if len(sys.argv) > 3 else None
    ekp = folder + "/sahne_ek.py"   # SAHNE = {"ad": lambda t: C yüzeyi}; C, kisi, ev, kalp hazır gelir
    if os.path.exists(ekp):
        ns = dict(C=C, kisi=kisi, ev=ev, kalp=kalp, math=math, RED=RED, GOLD=GOLD, WHITE=WHITE, OL=OL, SK=SK); exec(compile(open(ekp).read(), ekp, "exec"), ns); EK.update(ns["SAHNE"])
    hazirla_cache = hazirla(folder); TT = hazirla_cache[5]; os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(OUT + "/" + f)
    only = [int(float(x) * FPS) for x in os.environ.get("ONLY", "").split(",") if x]
    with Pool(os.cpu_count(), init, (folder,)) as P: P.map(kare, only or range(int(TT * FPS)), chunksize=8 if not only else 1)
    print("ipucu", [round(x["t0"], 2) for x in hazirla_cache[1]], "kapanış", round(hazirla_cache[4], 2), "toplam", round(TT, 2))
    if not only:
        v = "/tmp/dizi_sessiz.mp4"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", OUT + "/%05d.jpg", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", v], check=True)
        sfx = [(x["t0"], "pop.mp3", .3) for x in hazirla_cache[1]]
        karistir.mix(v, hazirla_cache[6], sfx, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sesler") + "/", muz, TT, out); print("ok", out)
