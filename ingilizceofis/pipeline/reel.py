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
    t = [round(i * EST_PER_LINE, 2) for i in range(len(LINES))]; return t + [t[-1] + 4.5]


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


def bubble(kind, text):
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
    for i, l in enumerate(lines):
        d.text((bx + 32, 20 + i * 58), l, font=f, fill=tc)
    av = AV[kind]
    L.alpha_composite(av, (0 if left else bw + 30, max(0, bh - 132)))
    return L, left


def card(main, ok, tr, good, etiket=None):
    L = Image.new("RGBA", (960, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col = GRN if good else (RED if good is False else TEAL)
    d.rounded_rectangle((0, 10, 960, 470), 40, fill=(0, 0, 0, 28))
    d.rounded_rectangle((0, 0, 950, 460), 40, fill=(255, 252, 246), outline=col, width=8)
    if etiket:
        fe = F(FIRA, 34); d.text(((950 - d.textlength(etiket, font=fe)) / 2, 34), etiket, font=fe, fill=MUTE)
    fs = 190
    while d.textlength(main, font=F(BEBAS, fs)) > 860: fs -= 6
    fm = F(BEBAS, fs); x = (950 - d.textlength(main, font=fm)) / 2
    y0 = 80 if etiket else 60
    d.text((x, y0), main, font=fm, fill=INK)
    if good is False:
        y = y0 + fs * .52; d.line((x - 20, y, x + d.textlength(main, font=fm) + 20, y), fill=RED, width=14)
    if tr:
        ft = F(FIRA, 54); t = "= " + tr; d.text(((950 - d.textlength(t, font=ft)) / 2, y0 + fs + 20), t, font=ft, fill=MUTE)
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
    off = (t * 18) % 60
    for y in range(-60, H, 60):
        for x in range(-60, W, 60):
            d.ellipse((x + off - 3, y + off - 3, x + off + 3, y + off + 3), fill=DOT)
    d.rectangle((0, 0, W, 150), fill=TEAL)
    d.text((60, 40), "İNGİLİZCEOFİS", font=F(BEBAS, 76), fill=(250, 246, 238))
    tag = f"DOSYA #{META.get('dosya_no', 1)}"; ft = F(BEBAS, 52); d.text((W - 60 - d.textlength(tag, font=ft), 52), tag, font=ft, fill=(255, 210, 190))
    d.rectangle((0, 150, int(W * min(1, t / T)), 162), fill=COR)
    return img


def render(out):
    tm = times(); T = tm[-1]
    starts = tm[:-1]
    BUB = [bubble(k, s) for k, s in LINES]
    CARD = {i: card(*v) for i, v in CARDS.items()}
    ST_BAD, ST_OK = stamp("YANLIŞ", RED), stamp("DOĞRU", GRN)
    fr = "/tmp/ofis_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(T * FPS) + 1
    only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    for i in idxs:
        t = i / FPS
        img = base_frame(t, T)
        cur = max([j for j, s in enumerate(starts) if s <= t] or [0])
        # kart: en son açılmış kart
        ck = max([c for c in CARDS if starts[c] <= t] or [0])
        if cur < len(LINES) - 1 or True:
            k = (t - starts[ck]) / 0.35
            L, s = pop(CARD[ck], k)
            cx, cy = W // 2, 560
            wob = math.sin(t * 2.2) * 4
            img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2 + 235 * s - 235 + wob)))
            good = CARDS[ck][3]
            ks = (t - starts[ck] - 0.45) / 0.18
            if ks > 0:
                S_ = ST_OK if good else ST_BAD
                sc = 1.0 + max(0, 1 - ks) * 1.2
                S2 = S_.resize((int(S_.width * sc), int(S_.height * sc)), Image.BICUBIC)
                a = S2.getchannel("A").point(lambda v: int(v * min(1, ks * 1.5)))
                S2.putalpha(a)
                img.alpha_composite(S2, (int(W - 190 - S2.width / 2), int(345 - S2.height / 2)))
        # sohbet: son 3 balon, aşağıdan yukarı kayar
        shown = [j for j in range(len(LINES)) if starts[j] <= t][-3:]
        y = 1720
        for j in reversed(shown):
            L, left = BUB[j]
            k = ease((t - starts[j]) / 0.3)
            if y - L.height < 860: break
            yy = y - L.height + int((1 - k) * 80)
            x = 50 if left else W - 50 - L.width
            if k < 1:
                L = L.copy(); L.putalpha(L.getchannel("A").point(lambda v: int(v * k)))
            img.alpha_composite(L, (x, yy))
            y -= L.height + 10
        # isim etiketi kim konuşuyor
        d = ImageDraw.Draw(img)
        # kapanış: mühür logosu
        if t > starts[-1] + 0.4:
            k = ease((t - starts[-1] - 0.4) / 0.4)
            d.rectangle((0, 1770, W, H), fill=TEAL)
            msg = META.get("kapanis", "KAYDET")
            fm = F(BEBAS, 72); d.text(((W - d.textlength(msg, font=fm)) / 2, 1805 + int((1 - k) * 60)), msg, font=fm, fill=(250, 246, 238))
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
