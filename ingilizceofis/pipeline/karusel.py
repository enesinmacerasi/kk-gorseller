"""İngilizceofis KARUSEL motoru – Reels ile AYNI mesajlaşma düzeni (Enes, 11 Aralık: "mesajlaşma gibi olan"):
kraft klasör zemini, üstte ataşlı ifade kartı (+ YANLIŞ/DOĞRU mühür), altta öğrenci (sarı not) ↔ hoca (daktilo notu) konuşması.
Okunuş YAZILMAZ. 1080x1350, 5 sayfa: 1-4 konuşma sayfaları, 5 özet kartı + hocanın sorusu.
Kullanım: python3 karusel.py <klasör>   (icerik.json → 01-05.jpg)"""
import json, os, sys, random, math
from PIL import Image, ImageDraw
import reel as R
from reel import F, TYPE, TYPE_B, HAND, TEAL, COR, RED, GRN, INK, MUTE, grain, paper, jline, shadowed, stamp, wrap

CW, CH, TOTAL = 1080, 1350, 5


def kraft(seed):
    B = Image.new("RGBA", (CW, CH), R.BG + (255,)); B = grain(B, 14, seed); d = ImageDraw.Draw(B); rr = random.Random(seed)
    for _ in range(360):
        x, y = rr.uniform(0, CW), rr.uniform(0, CH); L_ = rr.uniform(8, 30); a = rr.uniform(0, 3.14)
        d.line((x, y, x + L_ * math.cos(a), y + L_ * math.sin(a)), fill=(196, 166, 120), width=2)
    return B


def header(B, c, idx):
    lab = paper(560, 96, (252, 250, 244), 9); ld = ImageDraw.Draw(lab)
    ld.text((22, 10), "İNGİLİZCEOFİS", font=F(TYPE_B, 46), fill=TEAL)
    ld.text((22, 60), f"DOSYA NO: {c['dosya_no']:03d} · KONU: {c['konu']}", font=F(TYPE, 24), fill=MUTE)
    B.alpha_composite(lab, (40, 30))
    d = ImageDraw.Draw(B); t = f"{idx}/{TOTAL}"; f = F(TYPE_B, 44)
    d.text((CW - 60 - d.textlength(t, font=f), 52), t, font=f, fill=(90, 66, 36))


def arrow(d, x, y, L, col, w=6):
    d.line((x, y, x + L, y), fill=col, width=w); d.polygon([(x + L + 4, y), (x + L - 16, y - 13), (x + L - 16, y + 13)], fill=col)


def scale(L, k): return L.resize((int(L.width * k), int(L.height * k)), Image.LANCZOS)


def konusma(B, lines, top):
    y = top
    for kind, text in lines:

        L, left = R.bubble(kind, text); L = scale(L, 0.92)
        if y + L.height > CH - 60: L = scale(L, (CH - 60 - y) / L.height)
        x = 10 if left else CW - 10 - L.width
        B.alpha_composite(L, (x, int(y))); y += L.height - 14
    return y


def sayfa(c, s, idx, out):
    B = kraft(20 + idx); header(B, c, idx)
    main, tr, good = s["kart"][:3]; et = s["kart"][3] if len(s["kart"]) > 3 else None
    cd = scale(R.card(main, "", tr, good, et), 0.86)
    B.alpha_composite(cd, (int(CW / 2 - cd.width / 2), 120))
    if good is not None:
        st = stamp("DOĞRU" if good else "YANLIŞ", GRN if good else RED); st = scale(st, .85)
        B.alpha_composite(st, (CW - st.width - 10, 420))
    konusma(B, s["konusma"], 600)
    if idx == 1:
        d = ImageDraw.Draw(B); fk = F(TYPE_B, 34); t = "kaydır"
        d.text((CW - 120 - d.textlength(t, font=fk), CH - 70), t, font=fk, fill=(90, 66, 36)); arrow(d, CW - 105, CH - 50, 50, (90, 66, 36))
    B.convert("RGB").save(out, quality=93)


def ozet(c, out):
    B = kraft(55); header(B, c, TOTAL)
    w, h = 960, 110 + 96 * len(c["ozet"])
    P = paper(w, h, (253, 251, 245), 77); d = ImageDraw.Draw(P)
    d.line((80, 0, 80, h), fill=(232, 160, 150), width=3)
    for yy in range(100, h, 64): d.line((0, yy, w, yy), fill=(214, 226, 232), width=2)
    d.text((110, 26), "ÖZET DOSYASI", font=F(TYPE_B, 52), fill=TEAL)
    y = 116
    for sol, sag in c["ozet"]:
        d.text((110, y), sol, font=F(TYPE, 40), fill=(60, 60, 60)); arrow(d, 440, y + 24, 56, COR)
        fs = 48
        while d.textlength(sag, font=F(TYPE_B, fs)) > 400: fs -= 2
        d.text((530, y - 4), sag, font=F(TYPE_B, fs), fill=INK); y += 96
    P = shadowed(P.rotate(-0.8, expand=True, resample=Image.BICUBIC), 12, 16, 14, 80)
    B.alpha_composite(P, (int(CW / 2 - P.width / 2), 120))
    st = scale(stamp("ONAYLANDI", GRN), .7); B.alpha_composite(st, (30, 110 + P.height))
    konusma(B, [("hoca", c["soru"])], 150 + P.height)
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
