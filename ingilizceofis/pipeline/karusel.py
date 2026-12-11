"""İngilizceofis KARUSEL motoru – DOSYA stili (reel.py ile aynı dünya). 1080x1350, 5 sayfa:
1 kapak (kanca + YANLIŞ mühürlü form) · 2-4 madde sayfaları (ifade, okunuş, anlam, örnek cümle yapışkan notta) · 5 özet + soru.
Kullanım: python3 karusel.py <klasör>   (klasörde icerik.json; çıktı 01-05.jpg + onizleme.jpg)"""
import json, os, sys, random
from PIL import Image, ImageDraw
import reel as R
from reel import F, TYPE, TYPE_B, HAND, BEBAS, TEAL, COR, RED, GRN, INK, MUTE, grain, paper, jline, shadowed, stamp, tape, wrap

CW, CH = 1080, 1350
TOTAL = 5
YELLOW = (255, 230, 120)


def kraft(seed):
    B = Image.new("RGBA", (CW, CH), R.BG + (255,)); B = grain(B, 14, seed); d = ImageDraw.Draw(B); rr = random.Random(seed)
    for _ in range(360):
        x, y = rr.uniform(0, CW), rr.uniform(0, CH); L_ = rr.uniform(8, 30); a = rr.uniform(0, 3.14)
        d.line((x, y, x + L_ * __import__("math").cos(a), y + L_ * __import__("math").sin(a)), fill=(196, 166, 120), width=2)
    return B


def header(B, c, idx):
    lab = paper(560, 96, (252, 250, 244), 9); ld = ImageDraw.Draw(lab)
    ld.text((22, 10), "İNGİLİZCEOFİS", font=F(TYPE_B, 46), fill=TEAL)
    ld.text((22, 60), f"DOSYA NO: {c['dosya_no']:03d} · KONU: {c['konu']}", font=F(TYPE, 24), fill=MUTE)
    B.alpha_composite(lab, (50, 36))
    d = ImageDraw.Draw(B); t = f"{idx}/{TOTAL}"; f = F(TYPE_B, 44)
    d.text((CW - 60 - d.textlength(t, font=f), 60), t, font=f, fill=(90, 66, 36))


def sheet(w, h, seed, rot=0.0, margin=True):
    P = paper(w, h, (253, 251, 245), seed); d = ImageDraw.Draw(P)
    if margin: d.line((80, 0, 80, h), fill=(232, 160, 150), width=3)
    for y in range(100, h, 64): d.line((0, y, w, y), fill=(214, 226, 232), width=2)
    return P, d


def finish(B, P, x, y, rot):
    P = shadowed(P.rotate(rot, expand=True, resample=Image.BICUBIC), 12, 16, 14, 80); B.alpha_composite(P, (int(x), int(y)))


def note(text_lines, w=880, seed=1, rot=-1.2):
    """sarı yapışkan not: [(metin, font, renk), ...]"""
    h = 40 + sum(f.size + 18 for _, f, _ in text_lines)
    P = paper(w, h, YELLOW, seed); d = ImageDraw.Draw(P); y = 22
    for t, f, col in text_lines:
        d.text((34, y), t, font=f, fill=col); y += f.size + 18
    return shadowed(P.rotate(rot, expand=True, resample=Image.BICUBIC), 8, 10, 10, 60)


def arrow(d, x, y, L, col, w=6):
    d.line((x, y, x + L, y), fill=col, width=w); d.polygon([(x + L + 4, y), (x + L - 16, y - 13), (x + L - 16, y + 13)], fill=col)


def fit(d, t, path, size, maxw):
    while d.textlength(t, font=F(path, size)) > maxw and size > 24: size -= 2
    return F(path, size)


def kapak(c, out):
    B = kraft(11); header(B, c, 1); k = c["kapak"]
    P, d = sheet(960, 640, 3)
    y = 40
    d.text((110, y), k.get("etiket", "SÖYLEDİĞİN:"), font=F(TYPE, 34), fill=MUTE)
    fm = fit(d, k["yanlis"], TYPE_B, 96, 760); d.text((110, y + 70), k["yanlis"], font=fm, fill=INK)
    tw = d.textlength(k["yanlis"], font=fm); yy = y + 70 + fm.size * .55
    jline(d, [(100, yy + 6), (110 + tw + 20, yy - 8)], RED, 10, 3, 3); jline(d, [(105, yy + 22), (110 + tw + 10, yy + 4)], RED, 7, 7, 3)
    if k.get("okunus"): d.text((110, y + 90 + fm.size), k["okunus"], font=F(HAND, 54), fill=COR)
    fk = F(TYPE_B, 66)
    for i, ln in enumerate(k["kanca"]):
        d.text((110, 330 + i * 92), ln, font=fit(d, ln, TYPE_B, 66, 800), fill=TEAL if i == 0 else INK)
    finish(B, P, 40, 200, 1.2)
    st = stamp("YANLIŞ", RED); B.alpha_composite(st, (CW - st.width - 30, 790))
    if k.get("not"):
        n = note([("Öğrenci:", F(HAND, 34), (150, 110, 40)), (k["not"], F(HAND, 48), (40, 40, 70))], 760, 5, -2)
        B.alpha_composite(n, (40, 1000))
    d = ImageDraw.Draw(B); fk = F(TYPE_B, 36); t = "kaydır"
    x = CW - 120 - d.textlength(t, font=fk); d.text((x, CH - 80), t, font=fk, fill=(90, 66, 36)); arrow(d, CW - 105, CH - 58, 50, (90, 66, 36))
    B.convert("RGB").save(out, quality=93)


def madde_sayfa(c, s, idx, out):
    B = kraft(20 + idx); header(B, c, idx)
    P, d = sheet(980, 1120, 30 + idx)
    d.text((110, 28), s["baslik"], font=fit(d, s["baslik"], TYPE_B, 52, 820), fill=TEAL)
    y = 130; notes = []
    n = len(s["maddeler"])
    for m in s["maddeler"]:
        fm = fit(d, m["ifade"], TYPE_B, 92 if n == 1 else 80, 780)
        d.text((110, y), m["ifade"], font=fm, fill=INK)
        d.text((110, y + fm.size + 6), m["okunus"], font=F(HAND, 50), fill=COR)
        fa = F(TYPE, 42)
        for i, ln in enumerate(wrap(d, "= " + m["anlam"], fa, 800)[:2]):
            d.text((110, y + fm.size + 76 + i * 52), ln, font=fa, fill=(60, 60, 60))
        notes.append(y + fm.size + 76 + 52 * min(2, len(wrap(d, "= " + m["anlam"], fa, 800))) + 10)
        y = notes[-1] + (300 if n > 1 else 260)
        if m.get("dogru") is not None:
            pass
    finish(B, P, 40, 160, -0.8 if idx % 2 else 0.8)
    # örnek cümleler: sarı not, maddenin altına
    for (m, ny) in zip(s["maddeler"], notes):
        lines = [("Örnek:", F(HAND, 32), (150, 110, 40)), (m["ornek"], F(TYPE_B, 38), INK),
                 (m["ornek_okunus"], F(HAND, 36), COR), (m["ornek_tr"], F(TYPE, 34), (70, 70, 70))]
        nt = note(lines, 880, len(m["ornek"]), random.Random(len(m["ornek"])).uniform(-1.6, 1.2))
        B.alpha_composite(nt, (70, int(205 + ny)))
    if s.get("hoca_not"):
        dd = ImageDraw.Draw(Image.new("RGB", (10, 10))); fl = F(TYPE, 36)
        ls = wrap(dd, s["hoca_not"], fl, 760); h = 90 + 48 * len(ls)
        P2 = paper(840, h, (252, 250, 244), 4, torn=True); d2 = ImageDraw.Draw(P2)
        d2.text((36, 22), "HOCANIN NOTU:", font=F(TYPE_B, 32), fill=TEAL)
        for i, l in enumerate(ls): d2.text((36, 70 + i * 48), l, font=fl, fill=INK)
        P2 = P2.rotate(1.4, expand=True, resample=Image.BICUBIC); t_ = tape(140, 44, -8)
        P3 = Image.new("RGBA", (P2.width, P2.height + 24), (0, 0, 0, 0)); P3.alpha_composite(P2, (0, 24)); P3.alpha_composite(t_, (P2.width // 2 - 70, 0))
        P3 = shadowed(P3, 8, 10, 10, 60); B.alpha_composite(P3, (CW - P3.width - 10, CH - P3.height - 20))
    if s.get("muhur"):
        st = stamp(s["muhur"], GRN if s["muhur"] == "DOĞRU" else RED); B.alpha_composite(st, (CW - st.width - 40, 150))
    B.convert("RGB").save(out, quality=93)


def ozet(c, out):
    B = kraft(55); header(B, c, TOTAL)
    P, d = sheet(980, 820, 77)
    d.text((110, 28), "ÖZET DOSYASI", font=F(TYPE_B, 56), fill=TEAL)
    y = 140
    for sol, sag in c["ozet"]:
        d.text((110, y), sol, font=fit(d, sol, TYPE, 42, 360), fill=(60, 60, 60))
        arrow(d, 470, y + 26, 60, COR)
        d.text((560, y - 6), sag, font=fit(d, sag, TYPE_B, 50, 360), fill=INK)
        y += 110
    finish(B, P, 40, 160, -0.6)
    st = stamp("ONAYLANDI", GRN); st = st.resize((int(st.width * .7), int(st.height * .7))); B.alpha_composite(st, (CW - st.width - 10, 1010))
    dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    ls = [("Hoca:", F(TYPE_B, 30), TEAL)] + [(l, F(HAND, 44), (40, 40, 70)) for l in wrap(dd, c["soru"], F(HAND, 44), 600)] + [("Kaydet, lazım olunca bak.", F(HAND, 38), (110, 90, 50))]
    n = note(ls, 680, 8, -1.5)
    B.alpha_composite(n, (30, 975))
    B.convert("RGB").save(out, quality=93)


def build(folder):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    kapak(c, os.path.join(folder, "01.jpg"))
    for i, s in enumerate(c["sayfalar"]): madde_sayfa(c, s, i + 2, os.path.join(folder, f"0{i + 2}.jpg"))
    ozet(c, os.path.join(folder, "05.jpg"))
    ims = [Image.open(os.path.join(folder, f"0{i}.jpg")).resize((432, 540)) for i in range(1, 6)]
    S = Image.new("RGB", (2160, 540)); [S.paste(im, (i * 432, 0)) for i, im in enumerate(ims)]
    S.save("/tmp/onizleme.jpg"); print("ok", folder)


if __name__ == "__main__":
    build(sys.argv[1])
