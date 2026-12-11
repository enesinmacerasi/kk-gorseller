"""İngilizceofis REELS motoru – DOSYA stili (Enes, 11 Aralık): kraft klasör zemini, ataşlı form kartı, mürekkep mühür (YANLIŞ/DOĞRU),
öğrenci = sarı yapışkan not (el yazısı), hoca = daktilo notu + bant. İçerik JSON'dan; zamanlar ses.py'nin çıkardığı zaman.json'dan."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts") + "/"
BEBAS = FD + "bebas-neue.ttf"
TYPE = FD + "SpecialElite.ttf"; TYPE_B = FD + "CourierPrime-Bold.ttf"; HAND = FD + "Kalam-Bold.ttf"
import random, numpy as np
GF = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/"
FIRA, FIRA_B, FIRA_I = GF + "FiraSans-SemiBold.ttf", GF + "FiraSans-Black.ttf", GF + "FiraSans-Italic.ttf"
BG = (214, 186, 140); TEAL = (16, 108, 110); TEAL_L = (214, 234, 230); COR = (226, 92, 66)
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


def avatar(kind, r=62):
    """sade çizim avatar: daire + baş/omuz silüeti (yüz yok)"""
    L = Image.new("RGBA", (r * 2 * 2, r * 2 * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L); R = r * 2
    col = (240, 200, 160) if kind == "ogr" else TEAL
    d.ellipse((0, 0, 2 * R, 2 * R), fill=col)
    body = (40, 52, 70) if kind == "ogr" else (250, 244, 234)
    skin = (226, 176, 132)
    d.ellipse((R * .55, R * 1.35, R * 1.45, R * 2.4), fill=body)
    d.ellipse((R * .68, R * .45, R * 1.32, R * 1.12), fill=skin)
    hair = (54, 38, 30)
    if kind == "ogr":
        d.chord((R * .66, R * .38, R * 1.34, R * .95), 180, 360, fill=hair)
    else:
        d.chord((R * .6, R * .36, R * 1.4, R * 1.0), 180, 360, fill=hair)
        d.rectangle((R * .6, R * .66, R * .74, R * 1.25), fill=hair); d.rectangle((R * 1.26, R * .66, R * 1.4, R * 1.25), fill=hair)
    m = Image.new("L", L.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R, 2 * R), fill=255)
    L.putalpha(Image.composite(L.getchannel("A"), m, m))
    return L.resize((2 * r, 2 * r), Image.LANCZOS)



NAME = {"ogr": "Öğrenci", "hoca": "Hoca"}


def bubble(kind, text):
    """öğrenci: elle yazılmış sarı yapışkan not · hoca: daktiloyla yazılmış resmî not + bant"""
    left = kind == "ogr"
    f = F(HAND, 50) if left else F(TYPE, 44)
    d0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lines = wrap(d0, text, f, 700)
    tw = max(d0.textlength(l, font=f) for l in lines)
    lh = 64 if left else 58
    bw, bh = int(tw + 80), lh * len(lines) + 110
    seed = hash(text) % 1000
    if left:
        P = paper(bw, bh, (255, 230, 120), seed)
        d = ImageDraw.Draw(P)
        d.text((40, 16), "Öğrenci:", font=F(HAND, 38), fill=(150, 110, 40))
        for i, l in enumerate(lines): d.text((40, 66 + i * lh), l, font=f, fill=(40, 40, 70))
        rot = random.Random(seed).uniform(-2.5, -0.8)
    else:
        P = paper(bw, bh, (252, 250, 244), seed, torn=True)
        d = ImageDraw.Draw(P)
        d.text((40, 22), "HOCA:", font=F(TYPE_B, 36), fill=TEAL)
        for i, l in enumerate(lines): d.text((40, 72 + i * lh), l, font=f, fill=(30, 30, 30))
        rot = random.Random(seed).uniform(0.8, 2.2)
    P = P.rotate(rot, expand=True, resample=Image.BICUBIC)
    if not left:
        t = tape(140, 44, -8); P2 = Image.new("RGBA", (P.width, P.height + 24), (0, 0, 0, 0)); P2.alpha_composite(P, (0, 24))
        P2.alpha_composite(t, (P.width // 2 - t.width // 2, 0)); P = P2
    return shadowed(P, 8, 10, 10, 60), left


def card(main, ok, tr, good, etiket=None):
    w, h = 940, 520
    P = paper(w, h, (253, 251, 245), len(main), lines=False); d = ImageDraw.Draw(P)
    # form çizgileri + kenar boşluğu
    d.line((90, 0, 90, h), fill=(232, 160, 150), width=3)
    for y in range(110, h, 70): d.line((0, y, w, y), fill=(214, 226, 232), width=2)
    d.text((110, 26), etiket or ("DOĞRU İFADE:" if good else "SÖYLEDİĞİN:"), font=F(TYPE, 34), fill=MUTE)
    fs = 120
    while d.textlength(main, font=F(TYPE_B, fs)) > w - 260: fs -= 4
    fm = F(TYPE_B, fs); x = 110; y0 = 100
    d.text((x, y0), main, font=fm, fill=INK)
    if good is False:  # kırmızı kalemle titrek üstü çizik
        tw = d.textlength(main, font=fm); yy = y0 + fs * .55
        jline(d, [(x - 15, yy + 6), (x + tw + 20, yy - 8)], RED, 10, seed=3, amp=3)
        jline(d, [(x - 10, yy + 22), (x + tw + 10, yy + 4)], RED, 7, seed=7, amp=3)
    # okunuş YAZILMAZ (Enes, 11 Aralık); kartta sadece ifade + Türkçesi (el yazısı, mercan)
    if tr:
        ft = F(HAND, 66)
        for i, ln in enumerate(wrap(d, "= " + tr, ft, w - 160)[:2]): d.text((x, y0 + fs + 40 + i * 80), ln, font=ft, fill=COR)
    # ataş
    clip = Image.new("RGBA", (70, 170), (0, 0, 0, 0)); cd = ImageDraw.Draw(clip)
    cd.rounded_rectangle((8, 8, 62, 160), 27, outline=(150, 150, 156), width=7); cd.rounded_rectangle((22, 30, 48, 120), 13, outline=(150, 150, 156), width=6)
    P.alpha_composite(clip, (w - 140, -10))
    P = P.rotate(-1.5 if good else 1.5, expand=True, resample=Image.BICUBIC)
    return shadowed(P, 12, 16, 14, 80)


def stamp(word, col):
    f = F(BEBAS, 120); d0 = ImageDraw.Draw(Image.new("RGB", (10, 10))); tw = d0.textlength(word, font=f)
    L = Image.new("RGBA", (int(tw + 100), 200), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((8, 8, L.width - 8, 192), 20, outline=col, width=12)
    d.rounded_rectangle((24, 24, L.width - 24, 176), 12, outline=col, width=4)
    d.text((50, 30), word, font=f, fill=col)
    a = np.asarray(L).copy(); rs = np.random.RandomState(len(word))
    m = rs.rand(*a.shape[:2]); blot = np.asarray(Image.fromarray((rs.rand(a.shape[0] // 8 + 1, a.shape[1] // 8 + 1) * 255).astype(np.uint8)).resize((a.shape[1], a.shape[0]), Image.BICUBIC)) / 255
    keep = (m > 0.22) & (blot > 0.25)
    a[..., 3] = (a[..., 3] * keep * 0.88).astype(np.uint8)
    return Image.fromarray(a).rotate(-12, expand=True, resample=Image.BICUBIC)


def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3


def pop(L, k):
    """büyüyerek gelen (overshoot)"""
    k = max(0, min(1, k)); s = 0.6 + 0.4 * ease(k) + 0.08 * math.sin(k * math.pi) if k < 1 else 1
    return L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BICUBIC), s


_BASE = None


def base_frame(t, T):
    global _BASE
    if _BASE is None:
        B = Image.new("RGBA", (W, H), BG + (255,))
        B = grain(B, 14, 5); d = ImageDraw.Draw(B)
        # klasör kağıdı lifleri
        rr = random.Random(2)
        for _ in range(500):
            x, y = rr.uniform(0, W), rr.uniform(0, H); L_ = rr.uniform(8, 30); a = rr.uniform(0, 3.14)
            d.line((x, y, x + L_ * math.cos(a), y + L_ * math.sin(a)), fill=(196, 166, 120), width=2)
        # dosya sekmesi + etiket
        d.rounded_rectangle((40, 30, 700, 190), 18, fill=(228, 204, 160))
        lab = paper(600, 110, (252, 250, 244), 9); ld = ImageDraw.Draw(lab)
        ld.text((24, 14), "İNGİLİZCEOFİS", font=F(TYPE_B, 52), fill=TEAL)
        ld.text((24, 70), f"DOSYA NO: {META.get('dosya_no', 1):03d} · KONU: {META.get('konu', '')}", font=F(TYPE, 28), fill=MUTE)
        B.alpha_composite(lab, (70, 55))
        _BASE = B
    img = _BASE.copy()
    d = ImageDraw.Draw(img)
    d.rectangle((0, H - 14, int(W * min(1, t / T)), H), fill=TEAL)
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
            cx, cy = W // 2, 540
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
                img.alpha_composite(S2, (int(W - 200 - S2.width / 2), int(800 - S2.height / 2)))
        # sohbet: son 3 balon, aşağıdan yukarı kayar
        shown = [j for j in range(len(LINES)) if starts[j] <= t][-3:]
        y = 1720
        for j in reversed(shown):
            L, left = BUB[j]
            k = ease((t - starts[j]) / 0.3)
            if y - L.height < 880: break
            yy = y - L.height + int((1 - k) * 80)
            x = 20 if left else W - 20 - L.width
            if k < 1:
                L = L.copy(); L.putalpha(L.getchannel("A").point(lambda v: int(v * k)))
            img.alpha_composite(L, (x, yy))
            y -= L.height - 10
        # isim etiketi kim konuşuyor
        d = ImageDraw.Draw(img)
        # kapanış: mühür logosu
        if t > starts[-1] + 0.4:
            k = ease((t - starts[-1] - 0.4) / 0.4)
            d.rectangle((0, 1770, W, H - 14), fill=TEAL)
            msg = META.get("kapanis", "KAYDET")
            fm = F(TYPE_B, 52); d.text(((W - d.textlength(msg, font=fm)) / 2, 1810 + int((1 - k) * 40)), msg, font=fm, fill=(250, 246, 238))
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
