"""İngilizceofis SAHNE katmanı (Enes, 11 Aralık): "sohbet güzel ama tamamen onun üzerinden dönmesin; yukarıda olay örgüsü
vektörel çizimle anlatılsın (misafir gelsin, kahve, kafe...)". Üst panelde düz renkli, el çizimi hissi veren vektör sahneler;
alttaki öğrenci-hoca sohbeti aynen sürer. Her satırın sahnesi icerik.json'da: satirlar[i][4] = {"tip": ..., "balon": ..., "dogru": bool|null}.
Sahne tipleri: kapi, sasirma, ikram, arkadas, kafe, cevap (yeni tipler buraya eklenir)."""
import math, random
from PIL import Image, ImageDraw, ImageFont

PW, PH = 1000, 800           # panel boyutu
K = 2                        # çizim ölçeği (2x çizilip küçültülür)
OUTL = (52, 38, 30)
SKIN = (236, 186, 142)
TEAL = (16, 108, 110); COR = (226, 92, 66); RED = (206, 44, 44); GRN = (30, 140, 90)
WALL = (250, 226, 196); FLOOR = (214, 168, 120); CAFE_WALL = (205, 232, 226)
FD = None  # reel.py ayarlar


def F(p, s): return ImageFont.truetype(p, s)


def _e(d, cx, cy, r, **kw): d.ellipse((cx - r, cy - r, cx + r, cy + r), **kw)


# ---------------- karakterler ----------------
CHARS = {
    "ev":      dict(hair=(46, 32, 26), hairs="daginik", body=(222, 170, 52), pants=(60, 72, 96)),   # öğrenci (ev sahibi)
    "misafir": dict(hair=(90, 60, 40), hairs="kisa", body=(110, 150, 90), pants=(70, 60, 50), beard=True),
    "arkadas": dict(hair=(150, 70, 40), hairs="at", body=(120, 130, 210), pants=(50, 50, 60)),
    "barista": dict(hair=(30, 30, 30), hairs="kisa", body=(245, 245, 240), pants=(40, 40, 40), apron=TEAL),
}


def person(kind, pose="idle", mouth=0.0, look=0):
    """~ 260x560 sprite (K ölçekli çizilir). pose: idle, offer, hold, wave, shrug, thumb, order. mouth 0..1 (konuşma)"""
    c = CHARS[kind]; s = K
    W_, H_ = 340 * s, 600 * s
    L = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(L); lw = 5 * s
    cx = 170 * s
    # bacaklar
    d.rounded_rectangle((cx - 52 * s, 380 * s, cx - 8 * s, 580 * s), 18 * s, fill=c["pants"], outline=OUTL, width=lw)
    d.rounded_rectangle((cx + 8 * s, 380 * s, cx + 52 * s, 580 * s), 18 * s, fill=c["pants"], outline=OUTL, width=lw)
    d.rounded_rectangle((cx - 62 * s, 560 * s, cx - 2 * s, 592 * s), 14 * s, fill=OUTL)
    d.rounded_rectangle((cx + 2 * s, 560 * s, cx + 62 * s, 592 * s), 14 * s, fill=OUTL)
    # gövde
    d.rounded_rectangle((cx - 70 * s, 200 * s, cx + 70 * s, 400 * s), 46 * s, fill=c["body"], outline=OUTL, width=lw)
    if c.get("apron"):
        d.rounded_rectangle((cx - 48 * s, 250 * s, cx + 48 * s, 400 * s), 16 * s, fill=c["apron"], outline=OUTL, width=lw)
    # kollar (omuz -> el)
    sh_l, sh_r = (cx - 62 * s, 232 * s), (cx + 62 * s, 232 * s)
    arms = {"idle": ((-90, 360), (90, 360)), "offer": ((-90, 360), (165, 250)), "hold": ((-90, 360), (60, 300)),
            "wave": ((-90, 360), (120, 120)), "shrug": ((-130, 200), (130, 200)), "thumb": ((-90, 360), (110, 230)),
            "order": ((-90, 360), (140, 190))}[pose]
    hands = []
    for (sx, sy), (hx, hy) in zip((sh_l, sh_r), arms):
        ex, ey = cx + hx * s, hy * s
        d.line((sx, sy, ex, ey), fill=OUTL, width=34 * s // 1)
        d.line((sx, sy, ex, ey), fill=c["body"], width=24 * s)
        _e(d, ex, ey, 17 * s, fill=SKIN, outline=OUTL, width=lw); hands.append((ex, ey))
    if pose == "thumb":
        hx_, hy_ = hands[1]; d.rounded_rectangle((hx_ - 6 * s, hy_ - 44 * s, hx_ + 8 * s, hy_ - 8 * s), 6 * s, fill=SKIN, outline=OUTL, width=lw)
    # boyun + baş
    d.rectangle((cx - 16 * s, 170 * s, cx + 16 * s, 210 * s), fill=SKIN)
    hx, hy, hr = cx + look * 6 * s, 120 * s, 70 * s
    if c["hairs"] == "at":
        _e(d, hx - 74 * s, hy + 10 * s, 36 * s, fill=c["hair"], outline=OUTL, width=lw)
    _e(d, hx, hy, hr, fill=SKIN, outline=OUTL, width=lw)
    if c["hairs"] == "daginik":
        rr = random.Random(3)
        for i in range(8):
            px = hx - 62 * s + i * 18 * s; _e(d, px, hy - 52 * s + rr.uniform(-6, 6) * s, 26 * s, fill=c["hair"])
    elif c["hairs"] == "kisa":
        d.chord((hx - hr, hy - hr, hx + hr, hy + hr * .6), 180, 360, fill=c["hair"])
    else:
        d.chord((hx - hr - 4 * s, hy - hr - 4 * s, hx + hr + 4 * s, hy + hr * .5), 180, 360, fill=c["hair"])
    if c.get("beard"):
        d.chord((hx - hr * .85, hy - hr * .1, hx + hr * .85, hy + hr * 1.02), 0, 180, fill=c["hair"])
    for ex in (-24, 24):  # gözler
        _e(d, hx + ex * s + look * 5 * s, hy + 4 * s, 7 * s, fill=OUTL)
    # ağız: konuşurken açılır
    mh = 4 + 18 * mouth
    if c.get("beard"):
        d.ellipse((hx - 14 * s, hy + 40 * s - mh * s / 2, hx + 14 * s, hy + 40 * s + mh * s / 2), fill=(240, 220, 200))
    else:
        d.ellipse((hx - 16 * s, hy + 36 * s - mh * s / 2, hx + 16 * s, hy + 36 * s + mh * s / 2), fill=(150, 60, 50))
    return L.resize((W_ // K, H_ // K), Image.LANCZOS), [(x / K, y / K) for x, y in hands]


# ---------------- nesneler ----------------
def cup(t, steam=True, col=(250, 250, 246)):
    s = K; L = Image.new("RGBA", (140 * s, 170 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(L); lw = 5 * s
    d.rounded_rectangle((20 * s, 70 * s, 100 * s, 160 * s), 16 * s, fill=col, outline=OUTL, width=lw)
    d.arc((86 * s, 90 * s, 130 * s, 140 * s), -90, 90, fill=OUTL, width=lw)
    d.ellipse((24 * s, 64 * s, 96 * s, 84 * s), fill=(110, 66, 40), outline=OUTL, width=lw)
    if steam:
        for i in range(3):
            x0 = 40 * s + i * 20 * s; pts = []
            for k in range(12):
                y = 60 * s - k * 5 * s; pts.append((x0 + math.sin(t * 5 + k * .6 + i) * 6 * s, y))
            d.line(pts, fill=(200, 200, 200), width=4 * s)
    return L.resize((L.width // K, L.height // K), Image.LANCZOS)


def bg_room():
    B = Image.new("RGBA", (PW, PH), WALL + (255,)); d = ImageDraw.Draw(B)
    d.rectangle((0, 610, PW, PH), fill=FLOOR); d.line((0, 610, PW, 610), fill=OUTL, width=5)
    for x in range(0, PW, 120): d.line((x, 612, x - 60, PH), fill=(196, 150, 104), width=3)
    # pencere + bitki
    d.rounded_rectangle((70, 120, 300, 330), 16, fill=(190, 226, 240), outline=OUTL, width=5)
    d.line((185, 120, 185, 330), fill=OUTL, width=5); d.line((70, 225, 300, 225), fill=OUTL, width=5)
    d.rounded_rectangle((520, 520, 620, 612), 14, fill=COR, outline=OUTL, width=5)
    for a in (-0.9, -0.4, 0.1, 0.6):
        d.ellipse((570 + 70 * math.sin(a) - 26, 430 - 50 * math.cos(a) - 46, 570 + 70 * math.sin(a) + 26, 430 - 50 * math.cos(a) + 46), fill=(70, 140, 80), outline=OUTL, width=4)
    return B


def bg_cafe():
    B = Image.new("RGBA", (PW, PH), CAFE_WALL + (255,)); d = ImageDraw.Draw(B)
    d.rectangle((0, 610, PW, PH), fill=(120, 90, 70))
    d.rounded_rectangle((460, 40, 860, 250), 18, fill=(40, 50, 50), outline=OUTL, width=6)
    f = F(FD + "bebas-neue.ttf", 64); d.text((520, 52), "MENU", font=f, fill=(250, 240, 220))
    fs = F(FD + "bebas-neue.ttf", 40)
    for i, w in enumerate(["ESPRESSO", "LATTE", "TEA"]): d.text((520, 122 + i * 40), w, font=fs, fill=(230, 220, 200))
    for x in range(40, 500, 80): d.ellipse((x, 60, x + 40, 100), fill=(255, 230, 150), outline=OUTL, width=4); d.line((x + 20, 0, x + 20, 60), fill=OUTL, width=3)
    return B


def counter(d):
    d.rounded_rectangle((420, 520, 1010, 660), 16, fill=(150, 100, 64), outline=OUTL, width=6)
    d.rectangle((420, 520, 1010, 550), fill=(110, 70, 44))


def door(d, open_k):
    x0, x1 = 760, 960
    d.rectangle((x0 - 14, 150, x1 + 14, 612), fill=(150, 104, 70), outline=OUTL, width=5)
    d.rectangle((x0, 166, x1, 612), fill=(70, 60, 60))  # karanlık kapı boşluğu
    w = (x1 - x0) * (1 - 0.78 * open_k)
    d.rectangle((x1 - w, 166, x1, 612), fill=(196, 140, 92), outline=OUTL, width=5)
    _e(d, x1 - w + 20, 410, 9, fill=(240, 200, 80), outline=OUTL, width=3)


def sofa(d):
    d.rounded_rectangle((200, 430, 820, 600), 40, fill=(120, 170, 170), outline=OUTL, width=6)
    d.rounded_rectangle((170, 470, 260, 620), 30, fill=(110, 160, 160), outline=OUTL, width=6)
    d.rounded_rectangle((760, 470, 850, 620), 30, fill=(110, 160, 160), outline=OUTL, width=6)


# ---------------- konuşma balonu (sahne içi) ----------------
def speech(text, dogru, tail_x, max_w=720):
    f = F(FD + "bebas-neue.ttf", 76); d0 = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    while d0.textlength(text, font=f) > max_w and f.size > 44: f = F(FD + "bebas-neue.ttf", f.size - 4)
    tw = d0.textlength(text, font=f); bw, bh = int(tw + 70), f.size + 50
    L = Image.new("RGBA", (bw + 20, bh + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col = RED if dogru is False else (GRN if dogru else OUTL)
    d.rounded_rectangle((6, 6, bw + 6, bh + 6), 30, fill=(0, 0, 0, 40))
    d.rounded_rectangle((0, 0, bw, bh), 30, fill=(255, 255, 255), outline=col, width=7)
    tx = min(max(40, tail_x), bw - 40)
    d.polygon([(tx - 22, bh - 4), (tx + 22, bh - 4), (tx - 6, bh + 46)], fill=(255, 255, 255), outline=None)
    d.line([(tx - 22, bh - 2), (tx - 6, bh + 46), (tx + 22, bh - 2)], fill=col, width=7)
    d.text((35, 22), text, font=f, fill=(34, 34, 34))
    if dogru is False:
        y = 22 + f.size * .55; d.line((25, y, 45 + tw, y), fill=RED, width=10)
    return L


def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3


_BG = {}


def render_scene(sc, lt, t, env, speaking_who):
    """sc: satırın sahnesi; lt: satır başından beri geçen süre; env: ses zarfı; speaking_who: o an konuşan karakter
    (sahnede ağzı oynar). Dönüş: PW x PH RGBA panel + balonun konumu (x, y) (mühür için)"""
    tip = sc.get("tip", "kapi")
    if tip == "kafe":
        if "kafe" not in _BG: _BG["kafe"] = bg_cafe()
        P = _BG["kafe"].copy()
    else:
        if "oda" not in _BG: _BG["oda"] = bg_room()
        P = _BG["oda"].copy()
    d = ImageDraw.Draw(P)
    bob = lambda ph: math.sin(t * 3 + ph) * 4
    mouth = lambda who: min(1, env * 1.6) if who == speaking_who else 0.0
    bal_anchor = None
    if tip in ("kapi", "sasirma", "ikram", "cevap"):
        door(d, 1.0 if tip != "kapi" else ease(lt / 0.5))
        gx = 700 if tip != "kapi" else 900 - 200 * ease((lt - 0.15) / 0.7)
        gp = {"kapi": "wave", "sasirma": "shrug", "ikram": "idle", "cevap": "thumb"}[tip]
        G, _ = person("misafir", gp, mouth("misafir"), look=-1)
        P.alpha_composite(G, (int(gx - 170), int(185 + bob(1))))
        hp = {"kapi": "hold", "sasirma": "hold", "ikram": "offer", "cevap": "offer"}[tip]
        Hs, hands = person("ev", hp, mouth("ev"), look=1)
        hx = 300 if tip != "ikram" else 300 + 40 * ease(lt / 0.5)
        P.alpha_composite(Hs, (int(hx - 170), int(185 + bob(0))))
        if hp in ("hold", "offer"):
            cx_, cy_ = hands[1]; C = cup(t)
            P.alpha_composite(C, (int(hx - 170 + cx_ - 50), int(185 + bob(0) + cy_ - 110)))
        if tip == "sasirma":
            fq = F(FD + "bebas-neue.ttf", 120)
            for i in range(3):
                k = ease((lt - i * .2) / .3)
                if k > 0: d.text((gx - 40 + i * 50, 150 - 30 * k + math.sin(t * 6 + i) * 6), "?", font=fq, fill=COR)
        bal_anchor = (hx, 150) if tip in ("kapi", "ikram") else (gx, 150)
    elif tip == "arkadas":
        sofa(d)
        A, ah = person("arkadas", "idle", mouth("arkadas"), look=-1)
        Hs, hands = person("ev", "offer", mouth("ev"), look=1)
        P.alpha_composite(A, (int(620 - 170), int(185 + bob(1))))
        P.alpha_composite(Hs, (int(340 - 170), int(185 + bob(0))))
        cx_, cy_ = hands[1]; P.alpha_composite(cup(t, col=(240, 140, 120)), (int(340 - 170 + cx_ - 50), int(185 + bob(0) + cy_ - 110)))
        bal_anchor = (340, 150)
    elif tip == "kafe":
        B_, _ = person("barista", "idle", mouth("barista"), look=-1)
        P.alpha_composite(B_, (int(760 - 170), int(150 + bob(1))))
        counter(d)
        P.alpha_composite(cup(t), (int(560), int(410)))
        Hs, _ = person("ev", "order", mouth("ev"), look=1)
        P.alpha_composite(Hs, (int(260 - 170), int(185 + bob(0))))
        bal_anchor = (260, 150)
    # sahne konuşma balonu
    if sc.get("balon") and lt > 0.15:
        k = ease((lt - 0.15) / 0.22)
        S = speech(sc["balon"], sc.get("dogru"), 0)
        ax = bal_anchor[0]; bx = int(min(max(20, ax - 80), PW - S.width - 20))
        S = speech(sc["balon"], sc.get("dogru"), ax - bx)
        sc_ = 0.7 + 0.3 * k + 0.06 * math.sin(min(1, k) * math.pi)
        S2 = S.resize((max(1, int(S.width * sc_)), max(1, int(S.height * sc_))), Image.BICUBIC)
        by = int(bal_anchor[1] - S.height - 4 + (S.height - S2.height))
        P.alpha_composite(S2, (bx + (S.width - S2.width) // 2, max(10, by)))
        return P, (bx + S.width, by + S.height // 2)
    return P, None
