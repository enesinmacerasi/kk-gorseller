"""İngilizceofis REELS motoru – SOHBET stili (Enes, 11 Aralık): krem zemin, teal şerit, ifade kartı + YANLIŞ/DOĞRU mühür,
öğrenci (sol, beyaz balon) ↔ hoca (sağ, teal balon), el çizimi avatarlar. İçerik JSON'dan; zamanlar ses.py'nin çıkardığı zaman.json'dan."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts") + "/"
BEBAS = FD + "bebas-neue.ttf"
TYPE = FD + "SpecialElite.ttf"; TYPE_B = FD + "CourierPrime-Bold.ttf"; HAND = FD + "Kalam-Bold.ttf"
import random, numpy as np
GF = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/"
FIRA, FIRA_B, FIRA_I = GF + "FiraSans-SemiBold.ttf", GF + "FiraSans-Black.ttf", GF + "FiraSans-Italic.ttf"
BG = (246, 241, 232); TEAL = (16, 108, 110); TEAL_L = (214, 234, 230); COR = (226, 92, 66)
INK = (34, 34, 34); MUTE = (120, 112, 104); RED = (206, 44, 44); GRN = (30, 140, 90)
HERE = os.path.dirname(os.path.abspath(__file__))


def F(p, s): return ImageFont.truetype(p, s)


# ---- içerik JSON'dan: {"dosya_no": 1, "konu": "AGREE", "satirlar": [["ogr"|"hoca", "balon metni", "seslendirme metni"], ...],
#      "kartlar": {"satır_no": ["ANA İFADE", "(okunuş)", "türkçesi" | null, doğru_mu]}, "kapanis": "KAYDET · ..."}
LINES, CARDS, META = [], {}, {}


def load(path):
    global LINES, CARDS, META, _BASE
    d = json.load(open(path)); META = d; _BASE = None
    LINES = [(k, t) for k, t, *_ in d["satirlar"]]
    CARDS = {int(i): tuple(v) for i, v in d["kartlar"].items()}
    return d


EST_PER_LINE = 2.6
ZAMAN = None


def times():
    if ZAMAN and os.path.exists(ZAMAN): return json.load(open(ZAMAN))
    t = [round(i * EST_PER_LINE, 2) for i in range(len(LINES))]; return t + [t[-1] + 4.0]


def wrap(d, t, f, maxw):
    out, cur = [], ""
    for w in t.split():
        s = (cur + " " + w).strip()
        if d.textlength(s, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = s
    if cur: out.append(cur)
    return out



def jline(d, pts, col, w, seed=1, amp=2.5):
    """el çizimi titrek çizgi"""
    rr = random.Random(seed); out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 18))
        for k in range(n):
            u = k / n; out.append((x0 + (x1 - x0) * u + rr.uniform(-amp, amp), y0 + (y1 - y0) * u + rr.uniform(-amp, amp)))
    out.append(pts[-1]); d.line(out, fill=col, width=w, joint="curve")


def grain(L, amt=18, seed=0):
    a = np.asarray(L).astype(np.int16); rs = np.random.RandomState(seed)
    n = rs.randint(-amt, amt + 1, a.shape[:2])[..., None]
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255); return Image.fromarray(a.astype(np.uint8), L.mode)


def paper(w, h, col=(252, 249, 240), seed=0, lines=False, torn=False):
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L); rr = random.Random(seed)
    if torn:
        pts = [(0, 6)] + [(x, rr.uniform(0, 12)) for x in range(20, w, 20)] + [(w, 6), (w, h), (0, h)]
        d.polygon(pts, fill=col)
    else:
        d.rectangle((0, 0, w, h), fill=col)
    if lines:
        for y in range(70, h - 10, 58): d.line((24, y, w - 24, y), fill=(196, 214, 226), width=2)
    return grain(L, 10, seed)


def tape(w=150, h=46, rot=0):
    L = Image.new("RGBA", (w, h), (232, 224, 190, 170)); return L.rotate(rot, expand=True, resample=Image.BICUBIC)


def shadowed(L, dx=10, dy=14, blur=12, op=70):
    pad = blur * 3; S_ = Image.new("RGBA", (L.width + pad * 2, L.height + pad * 2), (0, 0, 0, 0))
    m = Image.new("RGBA", L.size, (40, 25, 10, op)); S_.paste(m, (pad + dx, pad + dy), L)
    S_ = S_.filter(ImageFilter.GaussianBlur(blur)); S_.alpha_composite(L, (pad, pad)); return S_


# ================= SOHBET STİLİ (Enes, 11 Aralık: ilk sessiz önizlemedeki mesajlaşma düzeni) =================
CREAM = (246, 241, 232); DOT = (232, 224, 210); FIRA_B2 = FIRA_B
OUTL = (52, 38, 30)


def avatar(kind, r=66):
    """karakterli el çizimi avatarlar (4x çizilip küçültülür): öğrenci = dağınık saç, hardal kapüşonlu, şaşkın ağız;
    hoca = topuz saç, yuvarlak gözlük, mercan hırka, küpe, hafif gülümseme"""
    K = 4; R2 = r * K; S2 = 2 * R2
    L = Image.new("RGBA", (S2, S2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def e(x0, y0, x1, y1, **kw): d.ellipse((x0 * S2, y0 * S2, x1 * S2, y1 * S2), **kw)
    lw = int(0.018 * S2)
    skin = (236, 186, 142)
    if kind == "ogr":
        e(0, 0, 1, 1, fill=(244, 170, 96))
        d.rounded_rectangle((.2 * S2, .74 * S2, .8 * S2, 1.3 * S2), int(.2 * S2), fill=(222, 170, 52), outline=OUTL, width=lw)  # kapüşonlu
        d.line((.44 * S2, .8 * S2, .42 * S2, .95 * S2), fill=(250, 244, 230), width=lw); d.line((.56 * S2, .8 * S2, .58 * S2, .95 * S2), fill=(250, 244, 230), width=lw)
        d.rectangle((.43 * S2, .62 * S2, .57 * S2, .78 * S2), fill=skin)  # boyun
        e(.27, .24, .73, .74, fill=skin, outline=OUTL, width=lw)
        rr = random.Random(3)
        for i in range(9):  # dağınık saç tutamları
            cx = .3 + i * .05; e(cx - .07, .14 + rr.uniform(-.02, .03), cx + .08, .36, fill=(46, 32, 26))
        e(.36, .47, .41, .52, fill=OUTL); e(.59, .47, .64, .52, fill=OUTL)  # gözler
        d.line((.34 * S2, .435 * S2, .42 * S2, .395 * S2), fill=OUTL, width=lw); d.line((.58 * S2, .395 * S2, .66 * S2, .435 * S2), fill=OUTL, width=lw)
        e(.46, .59, .54, .66, fill=(150, 60, 50))  # şaşkın "o" ağız
        e(.7, .2, .82, .32, fill=(255, 255, 255), outline=OUTL, width=lw)  # soru balonu
        d.text((.735 * S2, .19 * S2), "?", font=F(FIRA_B, int(.1 * S2)), fill=(214, 70, 50))
    else:
        e(0, 0, 1, 1, fill=TEAL)
        d.rounded_rectangle((.18 * S2, .74 * S2, .82 * S2, 1.3 * S2), int(.2 * S2), fill=(232, 110, 86), outline=OUTL, width=lw)  # hırka
        d.polygon([(.42 * S2, .74 * S2), (.5 * S2, .9 * S2), (.58 * S2, .74 * S2)], fill=(250, 244, 230))
        d.rectangle((.43 * S2, .62 * S2, .57 * S2, .78 * S2), fill=skin)
        HAIR = (110, 52, 36)
        e(.22, .22, .78, .78, fill=HAIR)
        e(.29, .27, .71, .75, fill=skin, outline=OUTL, width=lw)
        e(.39, .06, .61, .26, fill=HAIR, outline=OUTL, width=lw)  # topuz
        d.chord((.27 * S2, .22 * S2, .73 * S2, .55 * S2), 180, 360, fill=HAIR)
        for cx in (.39, .61):  # yuvarlak gözlük
            e(cx - .075, .44, cx + .075, .56, outline=OUTL, width=lw)
            e(cx - .018, .485, cx + .018, .52, fill=OUTL)
        d.line((.465 * S2, .49 * S2, .535 * S2, .49 * S2), fill=OUTL, width=lw)
        d.arc((.42 * S2, .56 * S2, .58 * S2, .67 * S2), 20, 160, fill=OUTL, width=lw)  # gülümseme
        e(.255, .6, .29, .635, fill=(246, 200, 80)); e(.71, .6, .745, .635, fill=(246, 200, 80))  # küpe
    m = Image.new("L", L.size, 0); ImageDraw.Draw(m).ellipse((0, 0, S2 - 1, S2 - 1), fill=255)
    a = Image.composite(L.getchannel("A"), m, m); L.putalpha(a)
    ImageDraw.Draw(L).ellipse((lw // 2, lw // 2, S2 - lw // 2, S2 - lw // 2), outline=OUTL, width=lw)
    return L.resize((2 * r, 2 * r), Image.LANCZOS)


AV = {}
NAME = {"ogr": "Öğrenci", "hoca": "Hoca"}


def bubble(kind, text, with_av=True, nvis=None):
    if not AV: AV.update({"ogr": avatar("ogr"), "hoca": avatar("hoca")})
    f = F(FIRA, 44); d0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lines = wrap(d0, text, f, 640)
    tw = max(d0.textlength(l, font=f) for l in lines)
    bw, bh = int(tw + 64), 58 * len(lines) + 44
    L = Image.new("RGBA", (bw + 175, max(bh, 140) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    left = kind == "ogr"
    bx = 155 if left else 0
    fill = (255, 255, 255) if left else TEAL
    tc = INK if left else (250, 246, 238)
    d.rounded_rectangle((bx + 6, 8, bx + bw + 6, bh + 8), 34, fill=(0, 0, 0, 30))
    d.rounded_rectangle((bx, 0, bx + bw, bh), 34, fill=fill)
    wi = 0
    for i, l in enumerate(lines):
        xx = bx + 32
        for w_ in l.split():
            vis = nvis is None or wi < nvis
            col = tc if vis else ((205, 205, 205) if left else (70, 150, 150))
            d.text((xx, 20 + i * 58), w_, font=f, fill=col); xx += d.textlength(w_ + " ", font=f); wi += 1
    av = AV[kind]; axy = (0 if left else bw + 30, max(0, bh - 132))
    if with_av: L.alpha_composite(av, axy); return L, left
    return L, left, axy


def card(main, ok, tr, good, etiket=None):
    L = Image.new("RGBA", (960, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col = GRN if good else (RED if good is False else TEAL)
    d.rounded_rectangle((0, 10, 960, 470), 40, fill=(0, 0, 0, 28))
    d.rounded_rectangle((0, 0, 950, 460), 40, fill=(255, 252, 246), outline=col, width=8)
    # içerik bloğu kutunun içinde dikeyde ORTALANIR (Enes, 11 Aralık)
    fs = 190
    while d.textlength(main, font=F(BEBAS, fs)) > 860: fs -= 6
    fm = F(BEBAS, fs); fe = F(FIRA, 34); ft = F(FIRA, 54)
    parts = []
    if etiket: parts.append(("e", etiket, fe, MUTE))
    if fs < 135 and " " in main:  # uzun ifade: iki satıra böl, daha büyük yaz
        ws = main.split(); best = None
        for i in range(1, len(ws)):
            a_, b_ = " ".join(ws[:i]), " ".join(ws[i:])
            w_ = max(d.textlength(a_, font=F(BEBAS, 100)), d.textlength(b_, font=F(BEBAS, 100)))
            if best is None or w_ < best[0]: best = (w_, a_, b_)
        fs = min(145, int(100 * 860 / best[0])); fm = F(BEBAS, fs)
        parts.append(("m2", best[1], fm, INK)); parts.append(("m", best[2], fm, INK))
    else:
        parts.append(("m", main, fm, INK))
    if tr: parts.append(("t", "= " + tr, ft, MUTE))
    gap = {"e": 26, "m2": 18, "m": 34, "t": 0}
    hs = [d.textbbox((0, 0), p[1], font=p[2]) for p in parts]
    total = sum(bb[3] - bb[1] for bb in hs) + sum(gap[p[0]] for p in parts[:-1])
    y = (460 - total) / 2
    for p, bb in zip(parts, hs):
        k, txt, f, colr = p
        x = (950 - d.textlength(txt, font=f)) / 2
        d.text((x, y - bb[1]), txt, font=f, fill=colr)
        if k in ("m", "m2") and good is False:
            yy = y + (bb[3] - bb[1]) * .5; d.line((x - 20, yy, x + d.textlength(txt, font=f) + 20, yy), fill=RED, width=14)
        y += (bb[3] - bb[1]) + gap[k]
    return L


def stamp(word, col):
    f = F(BEBAS, 120); d0 = ImageDraw.Draw(Image.new("RGB", (10, 10))); tw = d0.textlength(word, font=f)
    L = Image.new("RGBA", (int(tw + 90), 190), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((6, 6, L.width - 6, 184), 26, outline=col, width=12)
    d.text((45, 22), word, font=f, fill=col)
    return L.rotate(-12, expand=True, resample=Image.BICUBIC)


def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3


def pop(L, k):
    k = max(0, min(1, k)); s = 0.6 + 0.4 * ease(k) + 0.08 * math.sin(k * math.pi) if k < 1 else 1
    return L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BICUBIC), s


_BASE = None


def base_frame(t, T):
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    off = (t * 34) % 60
    for y in range(-60, H, 60):
        for x in range(-60, W, 60):
            d.ellipse((x + off - 3, y + off - 3, x + off + 3, y + off + 3), fill=DOT)
    d.rectangle((0, 0, W, 150), fill=TEAL)
    d.text((60, 40), "İNGİLİZCEOFİS", font=F(BEBAS, 76), fill=(250, 246, 238))
    tag = f"DOSYA #{META.get('dosya_no', 1)}"; ft = F(BEBAS, 52); d.text((W - 60 - d.textlength(tag, font=ft), 52), tag, font=ft, fill=(255, 210, 190))
    d.rectangle((0, 150, int(W * min(1, t / T)), 162), fill=COR)
    return img


def envelope(T):
    """konuşma zarfı: ses varsa gerçek RMS (kare başına), yoksa yapay ağız hareketi"""
    p = os.path.join(os.path.dirname(ZAMAN), "ses.mp3") if ZAMAN else None
    n = int(T * FPS) + 2
    if p and os.path.exists(p):
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                             capture_output=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
        lead = int(0.25 * FPS)
        e = [0.0] * lead + [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
        m = max(e) or 1; e = [min(1, v / (m * 0.6)) for v in e]
        return (e + [0.0] * n)[:n]
    import random as _r
    rr = _r.Random(1); return [abs(math.sin(i / FPS * 9.5)) * (0.55 + 0.45 * rr.random()) for i in range(n)]


def typing_pill(kind, ph):
    L = Image.new("RGBA", (330, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(L); left = kind == "ogr"
    bx = 155 if left else 0
    d.rounded_rectangle((bx, 20, bx + 160, 110), 40, fill=(255, 255, 255) if left else TEAL)
    for k in range(3):
        yy = 65 - 12 * max(0, math.sin(ph * 9 - k * 0.9))
        d.ellipse((bx + 38 + k * 34 - 9, yy - 9, bx + 38 + k * 34 + 9, yy + 9), fill=(150, 150, 150) if left else (230, 240, 236))
    return L, left


def render(out):
    tm = times(); T = tm[-1]
    starts = tm[:-1]
    BUB = [bubble(k, s, with_av=False) for k, s in LINES]
    NW = [len(s_.split()) for _, s_ in LINES]
    KCACHE = {}
    ends = [ (starts[j + 1] - 0.35) if j + 1 < len(starts) else T - 1.0 for j in range(len(starts))]
    VURGU = [(META["satirlar"][j][3] if len(META["satirlar"][j]) > 3 else None) for j in range(len(LINES))]
    import random as _rnd
    PRT = []  # parçacıklar: (doğuş, x, y, vx, vy, karakter, renk, boy)
    CARD = {i: card(*v) for i, v in CARDS.items()}
    ckeys = sorted(CARDS)
    ST_BAD, ST_OK = stamp("YANLIŞ", RED), stamp("DOĞRU", GRN)
    ENV = envelope(T)
    import sahne as S_
    S_.FD = FD
    SAHNE_IDX = [j for j, r in enumerate(META['satirlar']) if len(r) > 4 and r[4]]
    SAHNE = bool(SAHNE_IDX)
    PY = 120  # sahne paneli üst kenarı (SADE düzen)
    fr = "/tmp/ofis_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(T * FPS) + 1
    only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    for i in idxs:
        t = i / FPS
        img = base_frame(t, T) if not SAHNE else Image.new('RGBA', (W, H), CREAM + (255,))  # SADE: düz zemin, şerit yok
        cur = max([j for j, s in enumerate(starts) if s <= t] or [0])
        speaking = t < (starts[cur + 1] if cur + 1 < len(starts) else T - 0.9)
        env = ENV[min(i, len(ENV) - 1)] if speaking else 0
        shake = (0, 0)
        if SAHNE:  # ---- SAHNE: üst panelde olay örgüsü (Enes, 11 Aralık) ----
            sj = max([j for j in SAHNE_IDX if starts[j] <= t] or [SAHNE_IDX[0]])
            sc = META["satirlar"][sj][4]; lt = t - starts[sj]
            if sj == SAHNE_IDX[0]: lt += 1.2  # ilk kare dolu başlar (kaydırmayı durdursun): kapı açık, balon ve kanca hazır
            who = {"ogr": "ev", "hoca": None}.get(LINES[cur][0]) if sc.get("konusan") is None else sc.get("konusan")
            Pn, anc = S_.render_scene(sc, lt, t, env if speaking else 0, sc.get("konusan", "ev"))
            Pn = Pn.copy(); pd = ImageDraw.Draw(Pn)
            if sc.get("tr") and lt > 0.35:
                ft_ = F(FIRA_B, 44); tt = "= " + sc["tr"]; tw_ = pd.textlength(tt, font=ft_)
                kx = ease((lt - .35) / .25)
                pd.rounded_rectangle(((S_.PW - tw_) / 2 - 30, 690 + (1 - kx) * 60, (S_.PW + tw_) / 2 + 30, 770 + (1 - kx) * 60), 30, fill=COR)
                pd.text(((S_.PW - tw_) / 2, 704 + (1 - kx) * 60), tt, font=ft_, fill=(255, 250, 240))
            msk = Image.new("L", Pn.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, S_.PW, S_.PH), 44, fill=255)
            Pn.putalpha(msk)
            prev_ = [j for j in SAHNE_IDX if j < sj]
            u = (t - starts[sj]) / 0.22; ox = 0
            if prev_ and u < 1 and META["satirlar"][prev_[-1]][4].get("tip") != sc.get("tip"): ox = int((1 - ease(u)) * 900)
            img.alpha_composite(Image.new("RGBA", (S_.PW, S_.PH), (0, 0, 0, 0)), (0, 0))
            sh_ = Image.new("RGBA", (S_.PW + 40, S_.PH + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh_).rounded_rectangle((20, 26, S_.PW + 20, S_.PH + 26), 44, fill=(0, 0, 0, 40))
            img.alpha_composite(sh_, (20 + ox, PY - 12)); img.alpha_composite(Pn, (40 + ox, PY))
            ImageDraw.Draw(img).rounded_rectangle((40 + ox, PY, 40 + ox + S_.PW, PY + S_.PH), 44, outline=(52, 38, 30), width=6)
            dg = sc.get("dogru")
            ks = (lt - 0.45) / 0.12
            if False and anc and ks > 0 and dg is not None:  # SADE: mühür yok, balon rengi yeter
                Sx = ST_OK if dg else ST_BAD; sc2 = 1.0 + max(0, 1 - ks) * 1.3
                S2 = Sx.resize((int(Sx.width * sc2 * .75), int(Sx.height * sc2 * .75)), Image.BICUBIC)
                S2.putalpha(S2.getchannel("A").point(lambda v: int(v * min(1, ks * 1.5))))
                img.alpha_composite(S2, (int(40 + S_.PW - S2.width + 20), int(170 + S_.PH - S2.height - 120)))  # panelin sağ alt köşesi
                if 1 <= ks < 2.2: a_ = 14 * (2.2 - ks) / 1.2; shake = (int(a_ * math.sin(ks * 40)), int(a_ * math.cos(ks * 33)))
            hk = META.get("kanca_ekran")
            if hk and t < 2.8:  # kanca başlığı: beyaz kutu, siyah kalın büyük harf, tırnak içinde
                fk = F(BEBAS, 84); txt = "“" + hk + "”"; tw_ = ImageDraw.Draw(img).textlength(txt, font=fk)
                kk_ = 1 - ease((t - 2.5) / 0.3); yy_ = PY + S_.PH - 150 + (1 - kk_) * 40
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                ld.rounded_rectangle(((W - tw_) / 2 - 36, yy_, (W + tw_) / 2 + 36, yy_ + 112), 28, fill=(255, 255, 255, int(255 * kk_)))
                ld.text(((W - tw_) / 2, yy_ + 12), txt, font=fk, fill=(20, 20, 20, int(255 * kk_)))
                img.alpha_composite(lay)
        else:
            # ---- kart: canlı (nefes alır), değişirken eskisi kayarak çıkar, yenisi zıplar ----
            ck = max([c for c in ckeys if starts[c] <= t] or [ckeys[0]])
            prev = [c for c in ckeys if c < ck]
            u = (t - starts[ck]) / 0.18
            cx, cy = W // 2, 500
            if prev and u < 1:
                P = CARD[prev[-1]]; e_ = ease(u)
                P2 = P.rotate(-8 * e_, expand=True, resample=Image.BICUBIC)
                img.alpha_composite(P2, (int(cx - P2.width / 2 - e_ * 1100), int(cy - P2.height / 2 + e_ * 60)))
            L, sc = pop(CARD[ck], (t - starts[ck] - (0.06 if prev else 0)) / 0.2)
            breathe = 1 + 0.018 * math.sin(t * 1.6) + 0.025 * max(0, 1 - (t - starts[cur]) / 0.25)  # her yeni satırda küçük vuruş
            L = L.resize((int(L.width * breathe), int(L.height * breathe)), Image.BICUBIC)
            rot = math.sin(t * 1.1) * 0.8
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2 + math.sin(t * 2.2) * 6)))
            good = CARDS[ck][3]
            ks = (t - starts[ck] - 0.25) / 0.12
            shake = (0, 0)
            if ks > 0 and good is not None:
                S_ = ST_OK if good else ST_BAD
                sc2 = 1.0 + max(0, 1 - ks) * 1.3
                S2 = S_.resize((int(S_.width * sc2), int(S_.height * sc2)), Image.BICUBIC)
                S2.putalpha(S2.getchannel("A").point(lambda v: int(v * min(1, ks * 1.5))))
                img.alpha_composite(S2, (int(W - 170 - S2.width / 2), int(720 - S2.height / 2)))
                if 1 <= ks < 2.2:  # mühür çarpınca ekran sarsılır
                    a_ = 14 * (2.2 - ks) / 1.2; shake = (int(a_ * math.sin(ks * 40)), int(a_ * math.cos(ks * 33)))
        # ---- sohbet: yazıyor... balonu + son balonlar + konuşan avatar büyür/dalga ----
        stack = []
        nxt = None  # Enes: 'yazıyor' beklemesi yok, mesajlar pat pat gelir
        if nxt is not None and LINES[nxt][0] != LINES[cur][0] or (nxt is not None and starts[nxt] - starts[cur] > 1.2):
            pass
        shown = [j for j in range(len(LINES)) if starts[j] <= t][-(1 if SAHNE else 2):]  # SADE: sadece o anki satır
        y = (PY + S_.PH + 40 + 260) if SAHNE else 1440  # Instagram alt yazı/kanal adı alanının üstü (Enes: balonlar ortada)
        if nxt is not None:
            P, left = typing_pill(LINES[nxt][0], t)
            k = ease((0.45 - (starts[nxt] - t)) / 0.15)
            y -= int(110 * k)
            x = 50 if left else W - 50 - P.width
            P.putalpha(P.getchannel("A").point(lambda v: int(v * k)))
            img.alpha_composite(P, (x, y - 20))
            avs = AV[LINES[nxt][0]].copy(); avs.putalpha(avs.getchannel("A").point(lambda v: int(v * k * .7)))
            img.alpha_composite(avs, (x + (0 if left else 160 + 30), y - 20 + 10))
            y -= 10
        for j in reversed(shown):
            L, left, axy = BUB[j]
            k = 1.0 if j == 0 else ease((t - starts[j]) / 0.12)
            if not SAHNE and y - L.height < 950: break
            if j == cur and speaking:  # karaoke: kelimeler konuşulurken yanar
                frac = max(0, min(1, (t - starts[j]) / max(0.5, ends[j] - starts[j])))
                nv = max(1, int(round(frac * NW[j] + 0.5)))
                key = (j, nv)
                if key not in KCACHE: KCACHE[key] = bubble(LINES[j][0], LINES[j][1], with_av=False, nvis=nv)[0]
                L = KCACHE[key]
            yy = (PY + S_.PH + 30 + int((1 - k) * 40)) if SAHNE else (y - L.height + int((1 - k) * 90))
            x = 50 if left else W - 120 - L.width
            Lb = L
            if k < 1:
                s_ = 0.85 + 0.15 * k + 0.05 * math.sin(k * math.pi)
                Lb = L.resize((int(L.width * s_), int(L.height * s_)), Image.BICUBIC)
                Lb.putalpha(Lb.getchannel("A").point(lambda v: int(v * k)))
                x += (0 if left else L.width - Lb.width)
            img.alpha_composite(Lb, (x, yy))
            # avatar: konuşan büyür (ses zarfıyla), susan sakin
            av = AV[LINES[j][0]]
            active = (j == cur and speaking)
            g = 1 + (0.16 * env if active else 0)
            A2 = av.resize((int(av.width * g), int(av.height * g)), Image.BICUBIC)
            if not active: A2.putalpha(A2.getchannel("A").point(lambda v: int(v * .8 * k)))
            ax, ay = x + axy[0] - (A2.width - av.width) // 2, yy + axy[1] - (A2.height - av.height) // 2
            img.alpha_composite(A2, (int(ax), int(ay)))
            if active and env > 0.08 and not SAHNE:  # ses dalgaları
                dd = ImageDraw.Draw(img); ccx, ccy = ax + A2.width / 2, ay + A2.height / 2
                side = -1 if left else 1
                for r_ in range(3):
                    rad = A2.width / 2 + 14 + r_ * 16
                    al = int(255 * env * (1 - r_ * .3))
                    col = (226, 92, 66, al)
                    box = (ccx - rad, ccy - rad, ccx + rad, ccy + rad)
                    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                    ld.arc(box, 200 if left else -20, 240 if left else 20, fill=col, width=6)
                    img.alpha_composite(lay)
            y -= L.height + 10
        # ---- AKSİYON ALANI (kart ile sohbet arası): vurgu kelimeleri tek tek fırlar ----
        vz = VURGU[cur] if not SAHNE else None
        if vz and t < T - 2.2:
            ws = vz.split(); lt = t - starts[cur]; span = max(0.6, (ends[cur] - starts[cur]) * 0.8)
            fsz = 150 if len(vz) < 14 else (120 if len(vz) < 20 else 96)
            fnt = F(BEBAS, fsz); dd0 = ImageDraw.Draw(img)
            tot = sum(dd0.textlength(w_ + " ", font=fnt) for w_ in ws)
            if tot > W - 100:
                fnt = F(BEBAS, int(fsz * (W - 100) / tot)); tot = W - 100
            xx = (W - tot) / 2; base_y = 860
            for wi_, w_ in enumerate(ws):
                tw_ = (wi_ / len(ws)) * span * 0.6
                k_ = (lt - tw_) / 0.14
                wl = dd0.textlength(w_ + " ", font=fnt)
                if k_ > 0:
                    sc_ = min(1.0, 0.3 + 0.7 * ease(k_)) + 0.18 * math.sin(min(1, k_) * math.pi)
                    col = COR if (wi_ % 2 == 0) == (LINES[cur][0] == "ogr") else TEAL
                    if any(c in w_ for c in "?"): col = COR
                    Wd = Image.new("RGBA", (int(wl + 40), int(fnt.size * 1.3)), (0, 0, 0, 0))
                    ImageDraw.Draw(Wd).text((10, 0), w_, font=fnt, fill=col + (255,))
                    Wd = Wd.resize((max(1, int(Wd.width * sc_)), max(1, int(Wd.height * sc_))), Image.BICUBIC)
                    Wd = Wd.rotate(math.sin(t * 3 + wi_) * 4, expand=True, resample=Image.BICUBIC)
                    bob = math.sin(t * 4 + wi_ * 1.3) * 8
                    img.alpha_composite(Wd, (int(xx + wl / 2 - Wd.width / 2), int(base_y - Wd.height / 2 + bob)))
                xx += wl
        # ---- parçacıklar: konuşanın avatarından ?/!/nokta yükselir ----
        rr_ = _rnd.Random(i)
        if SAHNE: PRT.clear()
        if not SAHNE and speaking and env > 0.35 and rr_.random() < 0.35:
            left_ = LINES[cur][0] == "ogr"
            ch = "?" if LINES[cur][1].rstrip().endswith("?") or LINES[cur][0] == "ogr" else rr_.choice(["!", "•", "✓"])
            PRT.append((t, rr_.uniform(80, 260) if left_ else W - rr_.uniform(150, 330), 1250, rr_.uniform(-60, 60), rr_.uniform(-260, -180), ch,
                        COR if left_ else TEAL, rr_.randint(40, 70)))
        PRT[:] = [p for p in PRT if t - p[0] < 1.6]
        dd = ImageDraw.Draw(img)
        for (t0, x0, y0, vx, vy, ch, col, sz) in PRT:
            age = t - t0; al = int(255 * max(0, 1 - age / 1.6))
            px, py = x0 + vx * age, y0 + vy * age + 40 * age * age
            if ch == "✓":
                dd.line((px - sz * .3, py, px - sz * .05, py + sz * .25, px + sz * .35, py - sz * .3), fill=col + (al,), width=8)
            elif ch == "•":
                dd.ellipse((px - sz * .15, py - sz * .15, px + sz * .15, py + sz * .15), fill=col + (al,))
            else:
                dd.text((px, py), ch, font=F(FIRA_B, sz), fill=col + (al,))
        d = ImageDraw.Draw(img)
        if t > starts[-1] + 0.4 and t > T - 2.2:  # kapanış bandı ortada (altta Instagram yazısı kapatıyordu)
            k = ease((t - (T - 2.2)) / 0.3)
            msg = META.get("kapanis", "KAYDET"); fm = F(BEBAS, 76)
            bw_ = d.textlength(msg, font=fm) + 90
            bx_ = (W - bw_) / 2 - (1 - k) * W
            KY = 1300 if SAHNE else 1480; d.rounded_rectangle((bx_, KY, bx_ + bw_, KY + 110), 30, fill=TEAL)
            d.text((bx_ + 45, KY + 14), msg, font=fm, fill=(250, 246, 238))
        if shake != (0, 0):
            img2 = Image.new("RGBA", img.size, CREAM + (255,)); img2.alpha_composite(img, shake); img = img2
        # kamera: her satırda "punch-in" (1.00 ↔ 1.05) + sürekli yavaş yakınlaşma
        zt = 1.0 + (0.045 if cur % 2 else 0.0) + 0.006 * (t - starts[cur])
        pz = ease((t - starts[cur]) / 0.14)
        prevz = 1.0 + (0.045 if (cur - 1) % 2 else 0.0) + 0.006 * ((starts[cur] - starts[cur - 1]) if cur else 0)
        z = prevz + (zt - prevz) * pz if cur else zt
        if abs(z - 1) > 0.002 and not SAHNE:
            cw_, ch_ = W / z, H / z; fx, fy = W / 2, 0  # üst şerit sabit kalsın, zoom aşağı doğru
            x0 = min(max(0, fx - cw_ / 2), W - cw_); y0 = min(max(0, fy - ch_ / 2), H - ch_)
            img = img.crop((int(x0), int(y0), int(x0 + cw_), int(y0 + ch_))).resize((W, H), Image.BILINEAR)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only:
        print("önizleme", [os.path.join(fr, f"{i:05d}.jpg") for i in idxs]); return
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], check=True)
    print("ok", out, n, "kare")


if __name__ == "__main__":
    # python3 reel.py icerik.json cikti_sessiz.mp4 [zaman.json]
    load(sys.argv[1])
    if len(sys.argv) > 3: ZAMAN = sys.argv[3]
    render(sys.argv[2])
