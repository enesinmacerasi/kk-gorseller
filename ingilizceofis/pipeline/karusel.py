"""İngilizceofis KARUSEL motoru – Reels ile AYNI mesajlaşma düzeni (Enes, 11 Aralık: "mesajlaşma gibi olan"):
krem zemin, üstte ifade kartı (+ YANLIŞ/DOĞRU mühür), altta öğrenci ↔ hoca mesajlaşma balonları.
Okunuş YAZILMAZ. 1080x1350, 5 sayfa: 1-4 konuşma sayfaları, 5 özet kartı + hocanın sorusu.
Kullanım: python3 karusel.py <klasör>   (icerik.json → 01-05.jpg)"""
import json, os, sys, random, math
from PIL import Image, ImageDraw
import reel as R
from reel import F, TYPE, TYPE_B, HAND, TEAL, COR, RED, GRN, INK, MUTE, grain, paper, jline, shadowed, stamp, wrap

CW, CH, TOTAL = 1080, 1350, 5


def kraft(seed):
    B = Image.new("RGBA", (CW, CH), R.CREAM + (255,)); d = ImageDraw.Draw(B)
    for y in range(0, CH, 60):
        for x in range(0, CW, 60): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=R.DOT)
    return B


def header(B, c, idx):
    d = ImageDraw.Draw(B); d.rectangle((0, 0, CW, 130), fill=TEAL)
    d.text((55, 32), "İNGİLİZCEOFİS", font=F(R.BEBAS, 70), fill=(250, 246, 238))
    t = f"DOSYA #{c['dosya_no']} · {idx}/{TOTAL}"; f = F(R.BEBAS, 46)
    d.text((CW - 55 - d.textlength(t, font=f), 46), t, font=f, fill=(255, 210, 190))
    d.rectangle((0, 130, int(CW * idx / TOTAL), 140), fill=COR)


def arrow(d, x, y, L, col, w=6):
    d.line((x, y, x + L, y), fill=col, width=w); d.polygon([(x + L + 4, y), (x + L - 16, y - 13), (x + L - 16, y + 13)], fill=col)


def scale(L, k): return L.resize((int(L.width * k), int(L.height * k)), Image.LANCZOS)


def konusma(B, lines, top):
    y = top
    for kind, text in lines:

        L, left = R.bubble(kind, text)
        if y + L.height > CH - 40: L = scale(L, (CH - 40 - y) / L.height)
        x = 40 if left else CW - 40 - L.width
        B.alpha_composite(L, (x, int(y))); y += L.height + 6
    return y


def sayfa(c, s, idx, out):
    B = kraft(20 + idx); header(B, c, idx)
    main, tr, good = s["kart"][:3]; et = s["kart"][3] if len(s["kart"]) > 3 else None
    cd = R.card(main, "", tr, good, et)
    B.alpha_composite(cd, (int(CW / 2 - cd.width / 2), 230))
    if good is not None:
        st = stamp("DOĞRU" if good else "YANLIŞ", GRN if good else RED)
        B.alpha_composite(st, (CW - st.width - 15, 600))
    konusma(B, s["konusma"], 830)
    if idx == 1:
        d = ImageDraw.Draw(B); fk = F(R.FIRA, 34); t = "kaydır"
        d.text((CW - 120 - d.textlength(t, font=fk), CH - 70), t, font=fk, fill=TEAL); arrow(d, CW - 105, CH - 50, 50, TEAL)
    B.convert("RGB").save(out, quality=93)


def ozet(c, out):
    B = kraft(55); header(B, c, TOTAL)
    w, h = 960, 120 + 92 * len(c["ozet"])
    L = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 10, w, h + 10), 40, fill=(0, 0, 0, 28))
    d.rounded_rectangle((0, 0, w - 10, h), 40, fill=(255, 252, 246), outline=TEAL, width=8)
    d.text((50, 30), "ÖZET", font=F(R.BEBAS, 76), fill=TEAL)
    y = 125
    for sol, sag in c["ozet"]:
        fl = 42
        while d.textlength(sol, font=F(R.FIRA, fl)) > 325 and fl > 30: fl -= 2
        d.text((50, y + (42 - fl) // 2), sol, font=F(R.FIRA, fl), fill=MUTE); arrow(d, 390, y + 28, 56, COR)
        fs = 64
        while d.textlength(sag, font=F(R.BEBAS, fs)) > 440: fs -= 2
        d.text((480, y - 6), sag, font=F(R.BEBAS, fs), fill=INK); y += 92
    B.alpha_composite(L, (60, 200))
    st = stamp("ONAYLANDI", GRN); st = scale(st, .8); B.alpha_composite(st, (30, 150 + h))
    konusma(B, [("hoca", c["soru"])], 330 + h)
    B.convert("RGB").save(out, quality=93)


def build(folder):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    for i, s in enumerate(c["sayfalar"]): sayfa(c, s, i + 1, os.path.join(folder, f"0{i + 1}.jpg"))
    ozet(c, os.path.join(folder, "05.jpg"))
    ims = [Image.open(os.path.join(folder, f"0{i}.jpg")).resize((432, 540)) for i in range(1, 6)]
    S = Image.new("RGB", (2160, 540)); [S.paste(im, (i * 432, 0)) for i, im in enumerate(ims)]
    S.save("/tmp/onizleme.jpg"); print("ok", folder)


if __name__ == "__main__":
    build(sys.argv[1])
