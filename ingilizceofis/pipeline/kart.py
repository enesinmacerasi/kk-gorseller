"""İngilizceofis STANDART TASARIM = AYDINLIK KART (Enes, 27-28 Aralık: "genel tema aydınlık kart olsun; hocaları her konsepte
farklı yap; her videonun başında anlatıcı kız gözüksün, video başlayınca gitsin").
Ortak iskelet (bütün formatlar): açık noktalı zemin (format rengi), üstte koyu "İNGİLİZCEOFİS" hapı, Bebas başlık, renkli seviye
hapı; ortada beyaz, renkli kalın kenarlı, yuvarlak köşeli kart (60,380)-(1020,1400); alt ~450 px boş (Instagram açıklaması).
GİRİŞ: kanca sesi süresince formatın hocası + beyaz kanca balonu (kanca_ekran + rozet); ilk içerik satırından 0,45 sn önce hoca
aşağı kayarak çıkar, başlık ve kart gelir.
Format -> renk + hoca: kelime teal + K3 kitaplı · pasaparola mavi + K4 çubuklu · defter mercan + K2 topuzlu ·
tahta/tablo yeşil + K1 tahta hocası · telaffuz/gramer quiz mor + K5 rozet."""
import math
from PIL import Image, ImageDraw, ImageFilter
import tasarim_ornek as TS
import anlatici_ornek as AN
from tasarim_ornek import W, H, F, BEBAS, FIRA, FIRA_B, INK, WHITE

PAL = dict(TS.PAL)
PAL["tahta"] = PAL["tablo"]
PAL["quiz"] = dict(main=(124, 72, 196), dark=(58, 28, 100), light=(240, 232, 255), acc=(255, 196, 70), ok=(46, 160, 90))
HOCA = {"kelime": "K3", "pasaparola": "K4", "defter": "K2", "tahta": "K1", "quiz": "K5"}
CARD = TS.CARD
EXIT = 0.45
GREY = (110, 110, 118)


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def smooth(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def back(x):
    x = max(0.0, min(1.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


class Stil:
    def __init__(s, fmt):
        s.fmt = fmt; s.p = PAL[fmt]; s.T = TS.D2(s.p); s._bg = s.T.bg()
        s.hoca = next(v for v in AN.VARIANTS if v[0] == HOCA[fmt])

    # --- zemin + üst bilgi
    def bg(s): return s._bg.copy()
    def brand(s, img): s.T.brand(img)

    def head(s, img, title, chip, lt=1.0):
        """başlık + seviye hapı; lt = girişten sonra geçen süre (kayarak gelir)"""
        k = back(lt / 0.35)
        L = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); s.T.head(L, title, chip)
        if k < 1: L.putalpha(L.getchannel("A").point(lambda a: int(a * min(1, max(0, k)))))
        img.alpha_composite(L, (0, int(-40 * (1 - min(1, k)))))

    def card(s, img, lt=1.0, box=CARD):
        k = ease(lt / 0.4)
        if k >= 1: s.T.card(img, box); return
        C = Image.new("RGBA", img.size, (0, 0, 0, 0)); s.T.card(C, box)
        C.putalpha(C.getchannel("A").point(lambda a: int(a * k)))
        img.alpha_composite(C.transform(C.size, Image.AFFINE, (1, 0, 0, 0, 1, -160 * (1 - k))))

    def chip(s, img, cx, y, t, bgc=None, fgc=WHITE, size=38):
        s.T.chip(img, cx, y, t, bgc or s.p["main"], fgc, size)

    def counter(s, d, t, box=CARD):
        x0, y0 = box[0], box[1]; f = F(FIRA_B, 32); w = d.textlength(t, font=f)
        d.rounded_rectangle((x0 + 44, y0 + 44, x0 + 74 + w, y0 + 100), 16, fill=s.p["light"])
        d.text((x0 + 59, y0 + 54), t, font=f, fill=s.p["dark"])
        return x0 + 74 + w

    def ring(s, d, cx, cy, r, num, frac, col=None):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(222, 222, 228), width=12)
        if frac > 0: d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=col or s.p["acc"], width=12)
        d.text((cx, cy), str(num), font=F(BEBAS, int(r * 1.25)), fill=s.p["dark"], anchor="mm")

    def big_chip(s, img, cy, text, lt, bgc=(214, 40, 50), size=96):
        """kapanış/çağrı hapı (KAÇINI BİLDİN?, CEVABI YORUMA YAZ): pop + hafif nabız"""
        k = max(0.05, back(lt / 0.3)) * (1 + 0.025 * math.sin(lt * 7))
        f = F(BEBAS, size); d0 = ImageDraw.Draw(img); w = d0.textlength(text, font=f)
        L = Image.new("RGBA", (int(w + 90), size + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 30, fill=bgc); d.text((45, 10), text, font=f, fill=WHITE)
        L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.LANCZOS)
        TS.shadow(img, (W / 2 - L.width / 2, cy - L.height / 2, W / 2 + L.width / 2, cy + L.height / 2), 30, op=40)
        img.alpha_composite(L, (int(W / 2 - L.width / 2), int(cy - L.height / 2)))

    # --- giriş: hoca + kanca balonu
    def giris(s, img, t, t_exit, kanca, alt, mouth):
        """t < t_exit + EXIT iken çizer; True dönerse içerik henüz gösterilmez (giriş sürüyor)."""
        if t >= t_exit + EXIT: return False
        k = smooth((t - t_exit) / EXIT) if t > t_exit else 0.0
        code, _, _, st = s.hoca
        if st == "mevcut": G = AN.mevcut_hoca(t, mouth, t)
        elif code == "K5":
            G = AN.badge(st, t, mouth)
            if k > 0:
                sc = 1 - 0.85 * k; G2 = G.crop((210, 820, 870, 1480)); G2 = G2.resize((max(1, int(660 * sc)), max(1, int(660 * sc))), Image.LANCZOS)
                G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); G.alpha_composite(G2, (int(210 + 600 * k), int(820 - 760 * k)))
                G.putalpha(G.getchannel("A").point(lambda a: int(a * (1 - k))))
        else:
            G = AN.flat_girl(st, t, mouth, t); sc = 1.32
            G = G.resize((int(W * sc), int(H * sc)), Image.LANCZOS).crop((int(540 * sc - 540), int(600 * sc - 660), int(540 * sc - 540) + W, int(600 * sc - 660) + H))
        if k > 0 and code != "K5":
            G = G.transform(G.size, Image.AFFINE, (1, 0, 0, 0, 1, -900 * k)); G.putalpha(G.getchannel("A").point(lambda a: int(a * (1 - k) ** 2)))
        img.alpha_composite(G)
        B = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        AN.hook_bubble(B, kanca, alt or "", s.p["main"], 230 if code != "K5" else 300, tail_x=300 if code == "K4" else 540)
        kb = back(t / 0.3)
        if kb < 1 or k > 0:
            sc = max(0.05, min(1, kb)); a = 1 - k
            B2 = B.resize((max(1, int(W * sc)), max(1, int(H * sc))), Image.LANCZOS)
            B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); B.alpha_composite(B2, (int(W / 2 * (1 - sc)), int(330 * (1 - sc))))
            if a < 1: B.putalpha(B.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(B)
        return t < t_exit + EXIT * 0.6


def env_of(audio_p, fps):
    import subprocess, numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // fps
    E = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(E) or 1
    return [min(1, v / (m * .55)) for v in E] + [0] * 400


def fit(text, path, size, maxw, mn=24):
    while size > mn and F(path, size).getlength(text) > maxw: size -= 2
    return F(path, size)


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def reveal_text(img, xy, txt, font, col, rv=1.0, anchor="la"):
    """soldan sağa açılan yazı; sağ ucu döner"""
    x, y = xy; tw = font.getlength(txt)
    if anchor == "ma": x -= tw / 2
    if rv >= 1:
        ImageDraw.Draw(img).text((x, y), txt, font=font, fill=col); return x + tw
    if rv <= 0: return x
    L = Image.new("RGBA", (int(tw + 20), int(font.size * 1.5)), (0, 0, 0, 0)); ImageDraw.Draw(L).text((0, 0), txt, font=font, fill=col)
    M = Image.new("L", L.size, 0); ImageDraw.Draw(M).rectangle((0, 0, int(tw * rv), L.height), fill=255)
    import numpy as np
    L.putalpha(Image.fromarray((np.asarray(L.getchannel("A")).astype(np.float32) * np.asarray(M) / 255).astype(np.uint8)))
    img.alpha_composite(L, (int(x), int(y))); return x + tw * rv


def fade_layer(L, a):
    if a < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * max(0, a))))
    return L
