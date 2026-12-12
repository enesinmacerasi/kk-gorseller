"""KONUŞAN KOKTEYL Reels yardımcıları (Enes, 13 Aralık: eski tutan Reels'lerin üslubu; bkz. pipeline/eski_reels/OZET.md).
- words_from_align(align.json): ElevenLabs karakter zamanlarından kelime listesi [(başla, bitir, KELİME)]
- word_caption(img, t, words): o an söylenen TEK kelime, büyük sarı, kalın siyah kenarlı, alt üçte birde (y≈1330), hafif pop
- Envelope(mp3): sesin yüksekliği 0..1 (ağız açıklığı için)
- face(img, cx, cy, w, t, talk, mood): bardağa/nesneye yüz: kaş, göz (kırpar), ağız (konuşurken açılıp kapanır)
Kullanım: W = words_from_align(".../r24_align.json"); ENV = Envelope(".../r24.mp3")
  frame içinde: face(img, gx, gy, 260, t, ENV(t) if konuşan_bu else 0, "smug"); word_caption(img, t, W)"""
import json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kk import BEBAS

YEL = (255, 226, 40); BLK = (12, 10, 10)
LEAD = 0.15  # tek.py ile aynı: ses videonun 0,15. saniyesinde başlar


def words_from_align(path, lead=LEAD, atempo=1.0):
    a = json.load(open(path))
    ch, st, en = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
    out, cur, s0 = [], "", None
    for c, s, e in zip(ch, st, en):
        if c.isspace():
            if cur: out.append([s0, pe, cur])
            cur, s0 = "", None; continue
        if s0 is None: s0 = s
        cur += c; pe = e
    if cur: out.append([s0, pe, cur])
    res = []
    for s, e, w in out:
        w = w.strip(".,;:!?\"'()…").replace("'", "’")
        if not w: continue
        res.append((s / atempo + lead, e / atempo + lead, w))
    return res


def _tr_upper(w):
    return w.replace("i", "İ").replace("ı", "I").upper()


def word_caption(img, t, words, y=1460, size=170):
    cur = None
    for i, (s, e, w) in enumerate(words):
        nxt = words[i + 1][0] if i + 1 < len(words) else e + .3
        if s <= t < max(e, min(nxt, e + .35)):
            cur = (s, w); break
    if not cur: return
    s, w = cur
    w = _tr_upper(w)
    k = min(1, (t - s) / .08); sc = .85 + .15 * k
    f = ImageFont.truetype(BEBAS, int(size * sc))
    d = ImageDraw.Draw(img)
    while d.textlength(w, font=f) > 1000: f = ImageFont.truetype(BEBAS, f.size - 6)
    tw = d.textlength(w, font=f)
    d.text((540 - tw / 2, y - f.size / 2), w, font=f, fill=YEL, stroke_width=max(6, f.size // 14), stroke_fill=BLK)


class Envelope:
    def __init__(self, mp3, lead=LEAD, fps=60):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
        x = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
        n = 16000 // fps
        r = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "same"))[::n]
        self.v = np.clip(r / (np.percentile(r, 95) + 1e-6), 0, 1); self.fps = fps; self.lead = lead

    def __call__(self, t):
        i = int((t - self.lead) * self.fps)
        return float(self.v[i]) if 0 <= i < len(self.v) else 0.0


def face(img, cx, cy, w, t, talk=0.0, mood="smile", look=0.0):
    """w = yüz genişliği (px). mood: smile, smug, shock, laugh, angry"""
    d = ImageDraw.Draw(img)
    ew, eh = w * .2, w * .24
    blink = (t % 3.7) < .12
    for sx in (-1, 1):
        ex = cx + sx * w * .22; ey = cy
        if mood == "laugh":
            d.arc((ex - ew, ey - eh * .6, ex + ew, ey + eh * .6), 200, 340, fill=BLK, width=max(4, int(w * .035)))
        elif blink:
            d.line((ex - ew, ey, ex + ew, ey), fill=BLK, width=max(4, int(w * .03)))
        else:
            sh = 1.25 if mood == "shock" else 1.0
            d.ellipse((ex - ew, ey - eh * sh, ex + ew, ey + eh * sh), fill=(255, 255, 255), outline=BLK, width=max(3, int(w * .02)))
            px = ex + look * ew * .4; pr = ew * .5
            d.ellipse((px - pr, ey - pr + eh * .1, px + pr, ey + pr + eh * .1), fill=(40, 30, 26))
            d.ellipse((px - pr * .35 + pr * .3, ey - pr * .5, px + pr * .25 + pr * .3, ey - pr * .5 + pr * .6), fill=(255, 255, 255))
        # kaş
        by = cy - eh * 1.5
        tilt = {"angry": .25, "smug": -.15 * sx, "shock": -.2}.get(mood, -.08)
        d.line((ex - ew, by + sx * tilt * w * .2, ex + ew, by - sx * tilt * w * .2), fill=BLK, width=max(5, int(w * .045)))
    my = cy + w * .33
    mw = w * (.3 if mood != "laugh" else .4)
    op = max(talk, .55 if mood in ("laugh", "shock") else 0)
    if op < .08:
        d.arc((cx - mw, my - w * .12, cx + mw, my + w * .08), 20, 160, fill=BLK, width=max(5, int(w * .04)))
    else:
        mh = w * (.05 + .22 * op)
        d.ellipse((cx - mw * (.7 + .3 * op), my - mh * .5, cx + mw * (.7 + .3 * op), my + mh), fill=(120, 24, 30), outline=BLK, width=max(4, int(w * .03)))
        d.ellipse((cx - mw * .35, my + mh * .25, cx + mw * .35, my + mh * .85), fill=(226, 96, 96))
