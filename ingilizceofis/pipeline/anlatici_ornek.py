"""İngilizceofis ANLATICI KIZ giriş varyantları (Enes, 27 Aralık: "her videonun başında anlatıcı kız figürü gözüksün, video başlayınca
gitsin; görsel çeşitlerini ver, ben seçeyim"). Her varyant: ilk kare (kız + kanca balonu) ve 2,4 sn'lik giriş animasyonu
(0-1,4 sn kız el sallar/konuşur, 1,4-1,9 sn aşağı kayarak çıkar, içerik gelir).
Çıktı: ingilizceofis/tasarim/K<n>_<ad>.jpg, K<n>_<ad>.mp4, ANLATICI_VARYANTLAR.jpg. Kullanım: python3 anlatici_ornek.py"""
import math, os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFilter
import tasarim_ornek as TS
from tasarim_ornek import W, H, F, BEBAS, FIRA_B, FIRA, HAND, INK, WHITE, ctext
import tahta as TH

OUT = TS.OUT
SKIN = (242, 200, 166); OUTL = (44, 32, 30); CHEEK = (240, 160, 150); MOUTH = (176, 64, 74)


def flat_girl(style, t=0.0, mouth=0.3, wave=0.0):
    """style: dict(hair, hair_col, top, top2, glasses, outline, prop). Bel üstü, merkez x=540, kafa üstü y=560. 2x çizer."""
    K = 2; L = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    ol = OUTL if style.get("outline", True) else None; lw = 5 * K if ol else 0
    def E(x0, y0, x1, y1, **kw): d.ellipse((x0 * K, y0 * K, x1 * K, y1 * K), **kw)
    def RR(x0, y0, x1, y1, r, **kw): d.rounded_rectangle((x0 * K, y0 * K, x1 * K, y1 * K), r * K, **kw)
    def P(x, y): return (x * K, y * K)
    cx = 540; top = 560 + math.sin(t * 3) * 4
    hc = style["hair_col"]; tc = style["top"]; tc2 = style["top2"]
    # arka saç
    if style["hair"] == "long": RR(cx - 150, top - 10, cx + 150, top + 430, 130, fill=hc)
    if style["hair"] == "bob": RR(cx - 160, top - 20, cx + 160, top + 300, 120, fill=hc)
    if style["hair"] == "pony":
        d.polygon([P(cx + 110, top + 40), P(cx + 230, top + 160 + math.sin(t * 4) * 10), P(cx + 190, top + 380), P(cx + 120, top + 200)], fill=hc)
    # gövde
    d.polygon([P(cx - 200, top + 420), P(cx + 200, top + 420), P(cx + 250, H), P(cx - 250, H)], fill=tc)
    E(cx - 240, top + 370, cx - 100, top + 520, fill=tc); E(cx + 100, top + 370, cx + 240, top + 520, fill=tc)
    if style.get("collar") == "shirt":
        d.polygon([P(cx - 70, top + 380), P(cx + 70, top + 380), P(cx + 40, H), P(cx - 40, H)], fill=(250, 246, 238))
        d.line([P(cx - 70, top + 380), P(cx - 26, H)], fill=tc2, width=10 * K); d.line([P(cx + 70, top + 380), P(cx + 26, H)], fill=tc2, width=10 * K)
    elif style.get("collar") == "round":
        d.chord((P(cx - 80, top + 340)[0], P(cx - 80, top + 340)[1], P(cx + 80, top + 450)[0], P(cx + 80, top + 450)[1]), 0, 180, fill=tc2)
    elif style.get("collar") == "blazer":
        d.polygon([P(cx - 60, top + 390), P(cx + 60, top + 390), P(cx, top + 560)], fill=(250, 246, 238))
        d.polygon([P(cx - 90, top + 400), P(cx - 20, top + 560), P(cx - 110, top + 520)], fill=tc2)
        d.polygon([P(cx + 90, top + 400), P(cx + 20, top + 560), P(cx + 110, top + 520)], fill=tc2)
    # boyun + kafa
    RR(cx - 38, top + 270, cx + 38, top + 400, 18, fill=SKIN)
    E(cx - 130, top + 20, cx + 130, top + 330, fill=SKIN, outline=ol, width=lw)
    E(cx - 146, top + 160, cx - 106, top + 220, fill=SKIN, outline=ol, width=lw); E(cx + 106, top + 160, cx + 146, top + 220, fill=SKIN, outline=ol, width=lw)
    # ön saç
    if style["hair"] in ("long", "bob", "pony"):
        d.chord((P(cx - 142, top - 10)[0], P(cx - 142, top - 10)[1], P(cx + 142, top + 210)[0], P(cx + 142, top + 210)[1]), 180, 360, fill=hc)
        d.pieslice((P(cx - 142, top - 10)[0], P(cx - 142, top - 10)[1], P(cx + 30, top + 240)[0], P(cx + 30, top + 240)[1]), 160, 270, fill=hc)
    if style["hair"] == "bun":
        E(cx - 70, top - 110, cx + 70, top + 20, fill=hc)
        d.chord((P(cx - 138, top - 6)[0], P(cx - 138, top - 6)[1], P(cx + 138, top + 190)[0], P(cx + 138, top + 190)[1]), 180, 360, fill=hc)
        E(cx - 146, top + 60, cx - 110, top + 170, fill=hc); E(cx + 110, top + 60, cx + 146, top + 170, fill=hc)
    if style["hair"] == "pony":
        RR(cx + 96, top + 46, cx + 130, top + 76, 8, fill=style.get("tie", (230, 80, 90)))
    # yanaklar, gözler
    E(cx - 104, top + 210, cx - 64, top + 240, fill=CHEEK); E(cx + 64, top + 210, cx + 104, top + 240, fill=CHEEK)
    blink = (t % 2.6) > 2.45
    for ex in (-52, 52):
        ey = top + 175
        if blink: d.line([P(cx + ex - 14, ey), P(cx + ex + 14, ey)], fill=OUTL, width=5 * K)
        else: E(cx + ex - 13, ey - 14, cx + ex + 13, ey + 14, fill=OUTL); E(cx + ex - 6, ey - 9, cx + ex + 1, ey - 2, fill=WHITE)
        if style.get("glasses"): E(cx + ex - 36, ey - 32, cx + ex + 36, ey + 32, outline=OUTL, width=5 * K)
        d.arc((P(cx + ex - 26, ey - 52)[0], P(cx + ex - 26, ey - 52)[1], P(cx + ex + 26, ey - 32)[0], P(cx + ex + 26, ey - 32)[1]), 200, 340, fill=OUTL, width=5 * K)
    if style.get("glasses"): d.line([P(cx - 16, top + 175), P(cx + 16, top + 175)], fill=OUTL, width=5 * K)
    d.line([P(cx, top + 200), P(cx - 8, top + 232), P(cx + 6, top + 234)], fill=(206, 146, 116), width=4 * K)
    mh = 8 + 34 * mouth
    E(cx - 30, top + 268 - mh / 2, cx + 30, top + 268 + mh / 2, fill=MOUTH, outline=ol, width=2 * K if ol else 0)
    if style.get("earring"): E(cx + 118, top + 222, cx + 138, top + 246, fill=(250, 210, 90))
    # kol / el / sahne aksesuarı
    prop = style.get("prop")
    if prop == "wave":
        sx, sy = cx + 190, top + 470; hx, hy = cx + 330 + math.sin(wave * 9) * 30, top + 180
        d.line([P(sx, sy), P(cx + 300, top + 380)], fill=ol or tc2, width=84 * K); d.line([P(sx, sy), P(cx + 300, top + 380)], fill=tc, width=70 * K)
        d.line([P(cx + 300, top + 380), P(hx, hy + 40)], fill=ol or tc2, width=78 * K); d.line([P(cx + 300, top + 380), P(hx, hy + 40)], fill=tc, width=64 * K)
        E(cx + 267, top + 347, cx + 333, top + 413, fill=tc)  # dirsek boşluğu
        E(hx - 40, hy - 40, hx + 40, hy + 40, fill=SKIN, outline=ol, width=lw)
    if prop == "book":
        RR(cx - 230, top + 560, cx + 230, top + 820, 14, fill=style.get("book", (60, 110, 200)))
        d.polygon([P(cx - 210, top + 540), P(cx, top + 575), P(cx, top + 800), P(cx - 210, top + 770)], fill=(252, 250, 244))
        d.polygon([P(cx + 210, top + 540), P(cx, top + 575), P(cx, top + 800), P(cx + 210, top + 770)], fill=(244, 240, 230))
        for i in range(4):
            d.line([P(cx - 180, top + 600 + i * 40), P(cx - 30, top + 620 + i * 40)], fill=(190, 190, 200), width=4 * K)
            d.line([P(cx + 30, top + 620 + i * 40), P(cx + 180, top + 600 + i * 40)], fill=(190, 190, 200), width=4 * K)
        E(cx - 260, top + 620, cx - 190, top + 700, fill=SKIN, outline=ol, width=lw); E(cx + 190, top + 620, cx + 260, top + 700, fill=SKIN, outline=ol, width=lw)
    if prop == "pointer":
        hx, hy = cx - 300, top + 420
        d.line([P(cx - 190, top + 470), P(hx, hy)], fill=tc2, width=76 * K); d.line([P(cx - 190, top + 470), P(hx, hy)], fill=tc, width=66 * K)
        d.line([P(hx, hy), P(hx - 120, hy - 330 + math.sin(wave * 6) * 12)], fill=(150, 100, 60), width=14 * K)
        E(hx - 120 - 12, hy - 342, hx - 120 + 12, hy - 318, fill=(230, 80, 90))
        E(hx - 40, hy - 40, hx + 40, hy + 40, fill=SKIN, outline=ol, width=lw)
    return L.resize((W, H), Image.LANCZOS)


def mevcut_hoca(t, mouth, wave):
    """Şu an kullanılan tahta hocası (tahta.girl), ortaya alınıp büyütülür, eli havada."""
    hand = (700 + math.sin(wave * 9) * 25, 860)
    G = TH.girl(mouth, (t % 2.6) > 2.45, hand, t)
    bb = G.getbbox(); G = G.crop(bb); s = 1.55; G = G.resize((int(G.width * s), int(G.height * s)), Image.LANCZOS)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.alpha_composite(G, (int(540 - (905 - bb[0]) * s), int(620 - (700 - bb[1]) * s)))
    return L


def badge(style, t, mouth):
    """yuvarlak çerçevede portre (avatar rozeti)."""
    G = flat_girl(style, t, mouth).crop((240, 420, 840, 1020))
    M = Image.new("L", G.size, 0); ImageDraw.Draw(M).ellipse((0, 0, 599, 599), fill=255)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((W / 2 - 330, 820, W / 2 + 330, 1480), fill=style["ring"]); d.ellipse((W / 2 - 300, 850, W / 2 + 300, 1450), fill=style["bgc"])
    L.paste(G, (int(W / 2 - 300), 850), M)
    return L


def hook_bubble(img, text, sub, col, y=300, tail_x=540):
    d = ImageDraw.Draw(img); f = TS.fit(d, text, BEBAS, 96, 860); w = d.textlength(text, font=f)
    x0, x1 = W / 2 - w / 2 - 50, W / 2 + w / 2 + 50
    TS.shadow(img, (x0, y, x1, y + 210), 40, op=50); d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y, x1, y + 210), 40, fill=WHITE, outline=col, width=8)
    d.polygon([(tail_x - 40, y + 204), (tail_x + 40, y + 204), (tail_x + 10, y + 280)], fill=WHITE)
    d.line([(tail_x - 40, y + 207), (tail_x + 10, y + 280), (tail_x + 40, y + 207)], fill=col, width=8)
    ctext(d, W / 2, y + 30, text, f, INK); ctext(d, W / 2, y + 140, sub, F(FIRA_B, 38), col)


VARIANTS = [
    ("K1", "MEVCUT HOCA", "şu anki tahta hocası (uzun saç, gözlük, teal hırka), ortada el sallar", "mevcut"),
    ("K2", "TOPUZLU HOCA", "topuz, yuvarlak gözlük, mercan hırka (ilk konseptteki tarif), bel üstü",
     dict(hair="bun", hair_col=(70, 42, 32), top=(236, 104, 88), top2=(200, 80, 66), glasses=True, collar="round", prop="wave", earring=True)),
    ("K3", "KİTAPLI HOCA", "kısa küt saç, hardal kazak, elinde açık kitap; çizgisiz, düz renk",
     dict(hair="bob", hair_col=(40, 30, 30), top=(232, 176, 52), top2=(200, 146, 30), glasses=False, collar="round", prop="book", outline=False, book=(16, 128, 130))),
    ("K4", "ÇUBUKLU HOCA", "at kuyruğu, lacivert ceket, işaret çubuğuyla kancayı gösterir",
     dict(hair="pony", hair_col=(120, 66, 40), top=(40, 56, 110), top2=(28, 40, 84), glasses=False, collar="blazer", prop="pointer", earring=True)),
    ("K5", "ROZET HOCA", "yuvarlak çerçevede portre (avatar rozeti); kanca balonu üstte, rozet küçülüp köşeye gider",
     dict(hair="long", hair_col=(60, 36, 28), top=(16, 108, 110), top2=(12, 88, 90), glasses=True, collar="shirt", prop=None, earring=True,
          ring=(255, 196, 70), bgc=(226, 244, 242))),
]


def frame(v, t, design=TS.D2):
    code, name, desc, st = v
    pal = TS.PAL["kelime"]; T = design(pal); img = T.bg()
    T.brand(img)
    # çıkış: 1,4-1,9 sn arası kız aşağı kayar, kanca balonu yukarı küçülür; sonra içerik kartı gelir
    k = TS_ease((t - 1.4) / 0.5)
    mouth = 0.25 + 0.35 * abs(math.sin(t * 11)) if t < 1.3 else 0.15
    if st == "mevcut": G = mevcut_hoca(t, mouth, t)
    elif code == "K5":
        G = badge(st, t, mouth)
        if k > 0:  # rozet sağ üst köşeye küçülür
            s = 1 - 0.8 * k; G2 = G.crop((210, 820, 870, 1480)); G2 = G2.resize((max(1, int(660 * s)), max(1, int(660 * s))), Image.LANCZOS)
            G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); G.alpha_composite(G2, (int(210 + (790 - 210) * k), int(820 + (60 - 820) * k)))
    else:
        G = flat_girl(st, t, mouth, t); sc = 1.32
        G = G.resize((int(W * sc), int(H * sc)), Image.LANCZOS).crop((int(540 * sc - 540), int(600 * sc - 660), int(540 * sc - 540) + W, int(600 * sc - 660) + H))
    if k > 0 and code != "K5":
        G = G.transform(G.size, Image.AFFINE, (1, 0, 0, 0, 1, -900 * k)); G.putalpha(G.getchannel("A").point(lambda a: int(a * (1 - k) ** 2)))
    k2 = TS_ease((t - 1.6) / 0.45)
    if k2 > 0:  # içerik kartı alttan gelir (kız çıkarken)
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0)); T.card(C, TS.CARD); cd = ImageDraw.Draw(C)
        ctext(cd, W / 2, TS.CARD[1] + 200, "Painkiller".upper(), F(BEBAS, 150), pal["main"])
        ctext(cd, W / 2, TS.CARD[1] + 380, "Türkçesi ne?", F(FIRA_B, 40), (90, 90, 96))
        C.putalpha(C.getchannel("A").point(lambda a: int(a * k2)))
        img.alpha_composite(C.transform(C.size, Image.AFFINE, (1, 0, 0, 0, 1, -200 * (1 - k2))))
    img.alpha_composite(G)
    hy = 230 if code != "K5" else 300
    if k < 1:
        B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hook_bubble(B, "DOKTORA DERDİNİ ANLATABİLİR MİSİN?", "20 KELİME · 2 SANİYE", pal["main"], hy,
                                                                   tail_x=540 if code != "K4" else 300)
        if k > 0: B.putalpha(B.getchannel("A").point(lambda a: int(a * (1 - k))))
        img.alpha_composite(B)
    return img


def TS_ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)


if __name__ == "__main__":
    thumbs = []
    for v in VARIANTS:
        code, name, desc, st = v
        f0 = frame(v, 0.35); fn = f"{code}_{name.replace(' ', '_')}"
        f0.convert("RGB").save(os.path.join(OUT, fn + ".jpg"), quality=90); thumbs.append((v, f0))
        tmp = f"/tmp/anlatici_{code}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        for i in range(72):  # 2,4 sn @30
            frame(v, i / 30).convert("RGB").save(f"{tmp}/{i:04d}.jpg", quality=88)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", f"{tmp}/%04d.jpg", "-c:v", "libx264", "-preset", "veryfast",
                        "-pix_fmt", "yuv420p", "-crf", "23", os.path.join(OUT, fn + ".mp4")], check=True)
        print("ok", code, name)
    # karşılaştırma sayfası
    sc = 0.33; w, h = int(W * sc), int(H * sc); pad = 24
    S = Image.new("RGB", (pad + len(thumbs) * (w + pad), h + 260), (246, 244, 240)); d = ImageDraw.Draw(S)
    d.text((pad, 20), "ANLATICI KIZ · GİRİŞ VARYANTLARI", font=F(BEBAS, 62), fill=INK)
    d.text((pad, 90), "Videonun ilk ~1,5 sn'si: kız + kanca balonu; sonra kız aşağı kayarak çıkar, içerik gelir (K5'te rozet köşeye küçülür).", font=F(FIRA, 26), fill=(90, 90, 96))
    for i, (v, im) in enumerate(thumbs):
        x = pad + i * (w + pad); S.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (x, 140))
        d.text((x, 150 + h), f"{v[0]} · {v[1]}", font=F(BEBAS, 40), fill=INK)
        words, line, yy = v[2].split(), "", 198 + h
        for wd in words:
            if d.textlength(line + " " + wd, font=F(FIRA, 20)) > w: d.text((x, yy), line.strip(), font=F(FIRA, 20), fill=(90, 90, 96)); yy += 24; line = ""
            line += " " + wd
        d.text((x, yy), line.strip(), font=F(FIRA, 20), fill=(90, 90, 96))
    S.save(os.path.join(OUT, "ANLATICI_VARYANTLAR.jpg"), quality=90)
