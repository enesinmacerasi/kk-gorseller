"""İngilizceofis TAHTA formatı (Enes, 11 Aralık; referans instagram.com/reel/De7GTjyiS65: öğretmen siyah tahtada
Present | Past tablosunu neon kalemle canlı dolduruyor). Bizde öğretmen animasyon bir KIZ (hoca sesi).
Tahtada sol sütun (yeşil) baştan yazılı; hoca "I eat" der, kısa bir an (izleyici tahmin eder), "I ate" der ve pembe kalemle yazar;
sağda küçük beyaz Türkçe anlam. İlk kare: tahta + "KAÇINI BİLİYORSUN?". Ses: ses.py uret (tek istek) -> burada sessizlik
analiziyle konuşma parçaları bulunur, aralar kısaltılır, hafif hızlanır.
Kullanım: python3 tahta.py <klasör> <cikti.mp4> [muzik.mp3]"""
import json, math, os, re, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import reel as R
ACC = (255, 196, 90); KRED = (214, 34, 44)

W, H, FPS = 1080, 1920, 30
FD = R.FD
BEBAS = FD + "bebas-neue.ttf"; HAND = FD + "Kalam-Bold.ttf"; FIRA = R.FIRA; FIRA_B = R.FIRA_B
SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ses") + "/"
GRN = (120, 240, 140); PNK = (255, 90, 190); WHT = (235, 235, 230)
OUTL = (40, 30, 28); SKIN = (240, 196, 160); HAIR = (60, 36, 28)
MAXGAP_ARA = 0.55   # present ile past arası: izleyici tahmin etsin
MAXGAP = 0.32       # diğer aralar
HIZ = 1.08


def F(p, s): return R.F(p, s)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def audio(folder, n_pairs):
    src = os.path.join(folder, "ses.mp3"); total = dur(src)
    r = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-38dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    chunks, cur = [], 0.0
    for a, b in zip(st, en):
        if a > cur + 0.05: chunks.append((cur, a))
        cur = b
    if total > cur + 0.05: chunks.append((cur, total))
    n_intro = len(chunks) - 2 * n_pairs - 2
    assert n_intro >= 1, (len(chunks), chunks)
    # yeni zaman çizelgesi: parçalar arası boşluk sınırlı
    keep, newt, t = [], [], 0.0
    for i, (a, b) in enumerate(chunks):
        if i:
            k = i - n_intro
            g = MAXGAP_ARA if (0 <= k < 2 * n_pairs and k % 2 == 1) else MAXGAP
            gap = min(g, a - chunks[i - 1][1]); t += gap
            keep.append(("sil", gap))
        keep.append(("seg", a, b)); newt.append((t, t + (b - a))); t += b - a
    flt, parts = [], []
    for k, item in enumerate(keep):
        if item[0] == "seg": flt.append(f"[0:a]atrim={item[1]:.3f}:{item[2]:.3f},asetpts=N/SR/TB[s{k}]")
        else: flt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{item[1]:.3f}[s{k}]")
        parts.append(f"[s{k}]")
    flt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1,atempo={HIZ}[a]")
    out = os.path.join(folder, "ses_tahta.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", ";".join(flt), "-map", "[a]", "-ac", "1", "-ar", "44100", out], check=True)
    newt = [(a / HIZ, b / HIZ) for a, b in newt]
    intro = newt[:n_intro]; pairs = [(newt[n_intro + 2 * i], newt[n_intro + 2 * i + 1]) for i in range(n_pairs)]
    outro = newt[n_intro + 2 * n_pairs:]
    return out, intro, pairs, outro, dur(out)


def audio_anlatim(folder, n_pairs):
    """ANLATIMLI TAHTA (Enes 16 Ara: "acele etmeyen, öğreti ilerleyen"): her tablo satırı İKİ ses satırı = ipucu
    ("Begin, başlamak. Sonuna -ed gelmez.") + cevap/örnek ("Began. The movie began at nine."). Zamanlar zaman.json'dan
    (ses.py uret + sikistir); cevap satırı başlayınca sağ sütun yazılır."""
    z = json.load(open(os.path.join(folder, "zaman.json")))
    sk = os.path.join(folder, "ses_kurgu.wav"); src = sk if os.path.exists(sk) else os.path.join(folder, "ses.mp3")
    intro = [(z[0], z[1])]; pairs = []
    for k in range(n_pairs):
        L = 1 + 2 * k
        pairs.append(((z[L], z[L + 1]), (z[L + 1], min(z[L + 2], z[L + 1] + 0.8))))
    outro = [(z[-2], z[-1])]
    return src, intro, pairs, outro, z[-1] - 0.6


class KX:
    """Konuşan Kokteyller reelfx başlık dili (slide / pop / hook_box) – bağımsız kopya, KK kurulumuna gerek yok."""
    CREAM = (246, 234, 214); INK = (34, 24, 20); RW = W
    B = staticmethod(lambda s: ImageFont.truetype(R.FD + "bebas-neue.ttf", s))
    _D = ImageDraw.Draw(Image.new("RGBA", (1, 1)))

    @staticmethod
    def back(t):
        t = max(0, min(1, t)); c = 1.9
        return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

    @staticmethod
    def fit(t, f, maxw=1000):
        while KX._D.textlength(t, font=f) > maxw: f = KX.B(f.size - 4)
        return f

    @staticmethod
    def text_layer(t, f, col, box=None):
        w = int(KX._D.textlength(t, font=f)); pad = 34 if box else 6; vp = 14 if box else 4
        L = Image.new("RGBA", (w + 2 * pad, int(f.size * 1.25) + 2 * vp), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        if box: d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 36, fill=box)
        d.text((pad, vp), t, font=f, fill=col)
        return L

    @staticmethod
    def slide(img, y, t, f, col, lt, delay=0.0, side=1, box=None):
        if lt < delay: return
        L = KX.text_layer(t, KX.fit(t, f, 960 if box else 1000), col, box)
        k = KX.back((lt - delay) / .35)
        img.alpha_composite(L, (int(W / 2 - L.width / 2 + side * (1 - k) * 900), int(y + 4 * math.sin((lt - delay) * 5))))

    @staticmethod
    def pop(img, cy, t, f, col, lt, delay=0.0, box=None, pulse=.03):
        if lt < delay: return
        L = KX.text_layer(t, KX.fit(t, f, 960), col, box)
        k = max(.05, KX.back((lt - delay) / .3) * (1 + pulse * math.sin((lt - delay) * 8)))
        L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.LANCZOS)
        img.alpha_composite(L, (int(W / 2 - L.width / 2), int(cy - L.height / 2)))

    @staticmethod
    def hook_box(img, y, text, t, size=230, fill=(214, 34, 44), col=(246, 234, 214), shake=(0.9, 1.2)):
        while size > 50 and KX._D.textlength(text, font=KX.B(int(size * 1.06))) > W - 150: size -= 4  # uzun kanca ekrana sığsın
        f = KX.B(int(size * (1 + .06 * math.sin(t * 9)))); w = KX._D.textlength(text, font=f)
        box = Image.new("RGBA", (int(w + 90), f.size + 50), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
        bd.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=fill); bd.text((45, 8), text, font=f, fill=col)
        box = box.rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        sh = 14 * math.sin(t * 40) if shake[0] < t < shake[1] else 0
        img.alpha_composite(box, (int(W / 2 - box.width / 2 + sh), y))

    @staticmethod
    def rozet(img, y, text, t, fill=(255, 196, 90), col=(25, 25, 25)):
        """KANCA TESTİ (Enes 14 Ara): ilk karede SAYI · SÜRE rozeti; 0. karede görünür, hafif nabız"""
        f = KX.B(int(76 * (1 + .03 * math.sin(t * 7)))); w = KX._D.textlength(text, font=f)
        box = Image.new("RGBA", (int(w + 70), f.size + 30), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
        bd.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 26, fill=fill, outline=(25, 25, 25), width=5)
        bd.text((35, 10), text, font=f, fill=col)
        box = box.rotate(2, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(box, (int(W / 2 - box.width / 2), int(y)))

    @staticmethod
    def seviye(img, text, y=190):
        d = ImageDraw.Draw(img); fb = KX.B(58); w = d.textlength(text, font=fb)
        d.rounded_rectangle((W / 2 - w / 2 - 26, y, W / 2 + w / 2 + 26, y + 78), 20, fill=(255, 214, 60)); d.text((W / 2 - w / 2, y + 8), text, font=fb, fill=(25, 25, 25))


# ---------- sahne ----------
BX0, BY0, BX1, BY1 = 30, 300, 740, 1480   # tahta


def wall():
    B = Image.new("RGBA", (W, H), (34, 34, 38, 255)); d = ImageDraw.Draw(B)
    rr = random.Random(1)
    for _ in range(900):
        x, y = rr.uniform(0, W), rr.uniform(0, H); c = rr.randint(30, 44); d.point((x, y), fill=(c, c, c + 4))
    # tahta askısı + tahta
    d.rectangle((BX0 + 40, BY0 - 30, BX1 - 40, BY0 - 10), fill=(90, 90, 96))
    d.rounded_rectangle((BX0, BY0, BX1, BY1), 14, fill=(18, 20, 20), outline=(60, 60, 64), width=6)
    A = np.asarray(B).copy(); rs = np.random.RandomState(3)
    n = rs.randint(-6, 7, (BY1 - BY0, BX1 - BX0))
    A[BY0:BY1, BX0:BX1, :3] = np.clip(A[BY0:BY1, BX0:BX1, :3].astype(int) + n[..., None], 0, 255)
    B = Image.fromarray(A.astype(np.uint8)); d = ImageDraw.Draw(B)
    d.rectangle((BX0 + 20, BY1, BX1 - 20, BY1 + 26), fill=(70, 60, 50))  # kalemlik
    for i, col in enumerate([PNK, GRN, WHT]):
        d.rounded_rectangle((BX0 + 60 + i * 90, BY1 + 4, BX0 + 130 + i * 90, BY1 + 20), 8, fill=col)
    return B


def glow_text(img, xy, txt, font, col, reveal=1.0):
    """neon kalem: parlama + soldan sağa yazılarak açılma"""
    d0 = ImageDraw.Draw(Image.new("RGB", (8, 8))); tw = d0.textlength(txt, font=font); th = font.size * 1.4
    L = Image.new("RGBA", (int(tw + 40), int(th + 30)), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.text((20, 8), txt, font=font, fill=col)
    G = L.filter(ImageFilter.GaussianBlur(8)); Gd = Image.new("RGBA", L.size, (0, 0, 0, 0)); Gd.alpha_composite(G); Gd.alpha_composite(G); Gd.alpha_composite(L)
    if reveal < 1:
        m = Image.new("L", Gd.size, 0); ImageDraw.Draw(m).rectangle((0, 0, int(20 + tw * reveal), Gd.height), fill=255)
        a = Image.fromarray((np.asarray(Gd.getchannel("A")).astype(np.float32) * (np.asarray(m) / 255)).astype(np.uint8)); Gd.putalpha(a)
    img.alpha_composite(Gd, (int(xy[0] - 20), int(xy[1] - 8)))
    return xy[0] + tw * reveal


def girl(mouth, blink, hand, t):
    """sağda duran kız öğretmen, 2x çizilip küçültülür (pürüzsüz). hand: elin hedef noktası (abs) ya da None (el önde, kalem tutar)."""
    K = 2; Lb = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0)); d = ImageDraw.Draw(Lb); lw = 5 * K
    def P(x, y): return (x * K, y * K)
    def E(x0, y0, x1, y1, **kw): d.ellipse((x0 * K, y0 * K, x1 * K, y1 * K), **kw)
    def RR(x0, y0, x1, y1, r, **kw): d.rounded_rectangle((x0 * K, y0 * K, x1 * K, y1 * K), r * K, **kw)
    cx, top = 905 + math.sin(t * 1.3) * 3, 700
    CARD = (16, 108, 110); CARD2 = (12, 88, 90)
    # arka saç (omuz hizasına uzun dalgalı)
    RR(cx - 112, top - 10, cx + 100, top + 330, 100, fill=HAIR)
    for i in range(4): E(cx - 120 + i * 18, top + 250 + i * 6, cx - 60 + i * 18, top + 350 + i * 6, fill=HAIR)
    # gövde: omuzlar yuvarlak, belde daralan hırka
    d.polygon([P(cx - 150, top + 330), P(cx + 150, top + 330), P(cx + 185, H), P(cx - 185, H)], fill=CARD)
    E(cx - 175, top + 290, cx - 75, top + 400, fill=CARD); E(cx + 75, top + 290, cx + 175, top + 400, fill=CARD)
    d.polygon([P(cx - 55, top + 300), P(cx + 55, top + 300), P(cx + 30, H), P(cx - 30, H)], fill=(250, 246, 238))  # gömlek
    d.line([P(cx - 55, top + 300), P(cx - 20, H)], fill=CARD2, width=8 * K); d.line([P(cx + 55, top + 300), P(cx + 20, H)], fill=CARD2, width=8 * K)
    for i in range(3): E(cx - 8, top + 450 + i * 90, cx + 8, top + 466 + i * 90, fill=(200, 190, 175))
    # boyun + kafa
    RR(cx - 30, top + 220, cx + 30, top + 320, 14, fill=SKIN)
    E(cx - 100, top + 10, cx + 95, top + 260, fill=SKIN, outline=OUTL, width=lw)
    E(cx - 110, top + 120, cx - 80, top + 170, fill=SKIN, outline=OUTL, width=lw)  # kulak (sol)
    # kâkül
    d.chord((P(cx - 112, top - 14)[0], P(cx - 112, top - 14)[1], P(cx + 106, top + 170)[0], P(cx + 106, top + 170)[1]), 180, 360, fill=HAIR)
    d.pieslice((P(cx - 112, top - 14)[0], P(cx - 112, top - 14)[1], P(cx + 20, top + 200)[0], P(cx + 20, top + 200)[1]), 160, 270, fill=HAIR)
    d.arc((P(cx - 60, top + 5)[0], P(cx - 60, top + 5)[1], P(cx + 60, top + 60)[0], P(cx + 60, top + 60)[1]), 200, 320, fill=(110, 70, 52), width=4 * K)  # parlama
    # yanaklar
    E(cx - 82, top + 170, cx - 50, top + 195, fill=(240, 160, 150)); E(cx + 30, top + 170, cx + 62, top + 195, fill=(240, 160, 150))
    # gözler (sola bakar) + gözlük
    for ex in (-48, 20):
        ey = top + 140
        if blink: d.line([P(cx + ex - 12, ey), P(cx + ex + 12, ey)], fill=OUTL, width=4 * K)
        else: E(cx + ex - 12, ey - 11, cx + ex + 4, ey + 11, fill=OUTL); E(cx + ex - 9, ey - 8, cx + ex - 4, ey - 3, fill=(255, 255, 255))
        E(cx + ex - 28, ey - 26, cx + ex + 24, ey + 24, outline=OUTL, width=4 * K)
    d.line([P(cx - 24, top + 140), P(cx - 4, top + 140)], fill=OUTL, width=4 * K)
    d.arc((P(cx - 66, top + 100)[0], P(cx - 66, top + 100)[1], P(cx - 26, top + 116)[0], P(cx - 26, top + 116)[1]), 200, 340, fill=OUTL, width=4 * K)
    d.arc((P(cx + 2, top + 100)[0], P(cx + 2, top + 100)[1], P(cx + 42, top + 116)[0], P(cx + 42, top + 116)[1]), 200, 340, fill=OUTL, width=4 * K)
    # burun + ağız (konuşurken açılır)
    d.line([P(cx - 22, top + 160), P(cx - 28, top + 186), P(cx - 18, top + 188)], fill=(200, 140, 110), width=3 * K)
    mh = 5 + 26 * mouth
    E(cx - 44, top + 214 - mh / 2, cx - 4, top + 214 + mh / 2, fill=(170, 60, 70), outline=OUTL, width=2 * K)
    E(cx + 62, top + 160, cx + 78, top + 180, fill=(250, 210, 90))  # küpe
    # kol
    sx, sy = cx - 140, top + 360
    if hand is None:
        hx, hy = cx - 60, top + 560
    else:
        hx, hy = hand
    ex_, ey_ = (sx + hx) / 2 + 30, max(sy, hy) + 80
    for p, q in (((sx, sy), (ex_, ey_)), ((ex_, ey_), (hx + 28, hy + 22))):
        d.line([P(*p), P(*q)], fill=OUTL, width=66 * K); d.line([P(*p), P(*q)], fill=CARD, width=54 * K)
    E(hx + 2, hy - 6, hx + 54, hy + 46, fill=SKIN, outline=OUTL, width=lw)
    d.line([P(hx + 18, hy + 10), P(hx - 16, hy - 10)], fill=PNK, width=16 * K)
    return Lb.resize((W, H), Image.LANCZOS)


def title_box(img, txt, y, a=1.0, size=88):
    d = ImageDraw.Draw(img); f = F(BEBAS, size); t = "“" + txt + "”"; tw = d.textlength(t, font=f)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(((W - tw) / 2 - 34, y, (W + tw) / 2 + 34, y + size + 30), 26, fill=(255, 255, 255, int(255 * a)))
    ld.text(((W - tw) / 2, y + 12), t, font=f, fill=(15, 15, 15, int(255 * a))); img.alpha_composite(lay)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    rows = [r[3] for r in c["satirlar"] if len(r) > 3]
    if c.get("anlatim"): audio_p, intro, pairs, outro, AT = audio_anlatim(folder, len(rows))
    else: audio_p, intro, pairs, outro, AT = audio(folder, len(rows))
    T = round(AT + 0.6, 2)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    ENV = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(ENV) or 1; ENV = [min(1, v / (m * .55)) for v in ENV] + [0] * 300
    BG = wall()
    fP = F(HAND, 74); fH = F(HAND, 66); fT = F(FIRA, 28)
    rh = (BY1 - BY0 - 170) / len(rows)
    ROWY = [BY0 + 150 + i * rh for i in range(len(rows))]
    XP, XQ, XS = BX0 + 45, BX0 + c.get("xq", 345), BX0 + 50
    # uzun ifadeler sütuna sığsın: önce font küçült (sol <=246 px, sağ <=335 px); satır yüksekliği yeterliyse
    # (az satırlı tablo) 58 px altına inmek yerine iki satıra böl
    def _fit(txt, mw):
        sz = 74
        while sz > c.get("min_sz", 34) and F(HAND, sz).getlength(txt) > mw: sz -= 2
        if sz >= 58 or rh < 200 or " " not in txt: return [txt], F(HAND, sz)
        w = txt.split(" "); best = None
        for k in range(1, len(w)):
            a, b = " ".join(w[:k]), " ".join(w[k:]); m = max(F(HAND, 74).getlength(a), F(HAND, 74).getlength(b))
            if best is None or m < best[0]: best = (m, [a, b])
        lines = best[1]; sz = 74
        while sz > 40 and max(F(HAND, sz).getlength(x) for x in lines) > mw: sz -= 2
        return lines, F(HAND, sz)
    LL = [_fit(r[0], c.get("sol_genislik", 246)) for r in rows]; LR = [_fit(r[1], c.get("sag_genislik", 335)) for r in rows]
    LH = lambda f: int(f.size * 1.08)
    fr = "/tmp/tahta_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(T * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    rr = random.Random(5); blinks = sorted(rr.uniform(0, T) for _ in range(int(T / 3)))
    sfx = []
    for i, (p, q) in enumerate(pairs):
        sfx.append((q[0], "marker.mp3", .35))
    for i in idxs:
        t = i / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
        # başlık satırı + ayraçlar
        d.text((XP, BY0 + 38), c["basliklar"][0], font=KX.B(84), fill=ACC)
        d.text((XQ, BY0 + 38), c["basliklar"][1], font=KX.B(84), fill=ACC)
        d.line((XQ - 30, BY0 + 50, XQ - 30, BY1 - 40), fill=(220, 220, 215), width=4)
        d.line((BX0 + 40, BY0 + 135, BX1 - 40, BY0 + 135), fill=(220, 220, 215), width=4)
        hand = None
        for k, (pr, pa, tr) in enumerate(rows):
            (ll, fl), (lr, frr) = LL[k], LR[k]
            for j, ln in enumerate(ll):
                glow_text(img, (XP, ROWY[k] + (74 - fl.size) // 2 + j * LH(fl)), ln, fl, GRN)
            (p0, p1), (q0, q1) = pairs[k]
            extra = (len(lr) - 1) * (LH(frr) + 22)
            if t >= q0 - 0.05:
                rv = min(1, (t - q0 + 0.05) / max(0.35, (q1 - q0) * 0.9))
                tot = sum(len(x) for x in lr); done = 0
                for j, ln in enumerate(lr):
                    part = max(0.0, min(1.0, (rv * tot - done) / len(ln))); done += len(ln)
                    if part <= 0: break
                    yj = ROWY[k] + (74 - frr.size) // 2 + j * LH(frr)
                    xe = glow_text(img, (XQ, yj), ln, frr, PNK, part)
                    if part < 1: hand = (xe, yj + 40)
                if rv >= 1 and t > q1 + 0.1:
                    ka = ease((t - q1 - .1) / .3)
                    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text((XQ + 6, ROWY[k] + 86 + extra - (1 - ka) * 8), '= ' + tr, font=fT, fill=(215, 215, 210, int(255 * ka))); img.alpha_composite(lay); d = ImageDraw.Draw(img)
            if p0 <= t < q0 - 0.05:  # sıradaki satır: el bekler, satır hafif vurgulu
                hand = (XQ + 10, ROWY[k] + 50)
                hx = max(len(ll) - 1, len(lr) - 1) * LH(frr)
                d.rounded_rectangle((XP - 20, ROWY[k] - 6, BX1 - 30, ROWY[k] + 100 + hx), 18, outline=(90, 90, 94), width=3)
        env = ENV[min(i, len(ENV) - 1)]
        blink = any(0 <= t - b < 0.12 for b in blinks)
        img.alpha_composite(girl(min(1, env * 1.7), blink, hand, t))
        # KK başlık dili: krem Bebas üst satır kayarak gelir, kanca kırmızı eğik nabız kutusu
        if t < 3.0:
            KX.slide(img, 40, c["seri"].split("#")[0].strip(), KX.B(118), KX.CREAM, t, 0, 1)
            KX.hook_box(img, 165, c["kanca_ekran"], t, size=112, shake=(0.5, 0.8))
            if c.get("rozet"): KX.rozet(img, 330, c["rozet"], t)
        else:
            lt2 = t - 3.0
            KX.slide(img, 70, c["seri"].split("#")[0].strip(), KX.B(104), KX.CREAM, lt2, 0, -1)
            if c.get("seviye"): KX.seviye(img, f"SEVİYE {c['seviye']}")
            # "BÖLÜM N" ekranda YOK (Enes 11 Ara: #1 1300, "ikinci bölüm" 100 izlenme)
        if outro and t >= outro[0][0]:
            lo = t - outro[0][0]
            KX.hook_box(img, 1515, "KAÇINI BİLDİN?", lo + 1.0, size=120, shake=(1.1, 1.4))
            KX.slide(img, 1690, "KAYDET, SONRA TEKRAR ET", KX.B(70), KX.CREAM, lo, .25, 1)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme"); return
    vid = "/tmp/tahta_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    ins = ["-i", vid, "-i", audio_p]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for (tt, f, vol) in sfx:
        ins += ["-i", SFX + f]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]atrim=0:0.9,adelay={dd}|{dd},volume={vol}[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]atrim=0:{T},asetpts=N/SR/TB,volume=0.28,afade=t=out:st={T - 1.0}:d=1.0[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{T},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, T, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
