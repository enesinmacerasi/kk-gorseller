"""Print cover spreads: back + spine + front, 3 mm bleed, 300 dpi."""
import sys
sys.path.insert(0, "/home/claude/carousel")
from PIL import Image, ImageDraw, ImageFont
import covers

DPI = 300; MM = DPI / 25.4
BEBAS = "/home/claude/fonts/bebas-neue.ttf"
FIRA = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Regular.ttf"
FIRAM = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Medium.ttf"
CREAM = (246, 234, 214)


def px(mm): return int(round(mm * MM))
def F(p, mm): return ImageFont.truetype(p, px(mm))


def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out


def spread(front, bg, acc, spine_mm, spine_text, head, blurb, bullets, name):
    W = px(3 + 148 + spine_mm + 148 + 3); H = px(3 + 210 + 3)
    img = Image.new("RGB", (W, H), bg)
    # grain like the front
    noise = Image.effect_noise((W // 2, H // 2), 18).resize((W, H)).convert("L")
    img = Image.blend(img, Image.merge("RGB", [noise] * 3), 0.03)
    # front: scale the 148x210 art to 300 dpi and extend bleed with flat bg
    fw, fh = px(148), px(210)
    fr = front.resize((fw, fh), Image.LANCZOS)
    fx = px(3 + 148 + spine_mm)
    img.paste(fr, (fx, px(3)))
    d = ImageDraw.Draw(img)
    # spine
    sx0 = px(3 + 148); sx1 = sx0 + px(spine_mm)
    if spine_mm >= 6:
        sp = Image.new("RGBA", (H, px(spine_mm)), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
        fs = F(BEBAS, min(7.5, spine_mm * .6))
        tw = sd.textlength(spine_text, font=fs)
        sd.text(((H - tw) / 2, (px(spine_mm) - fs.size) / 2 - px(.4)), spine_text, font=fs, fill=CREAM)
        sp = sp.rotate(-90, expand=True)
        img.paste(sp, (sx0, 0), sp)
    # back cover (safe area: 12 mm from trim)
    bx0 = px(3 + 14); bx1 = px(3 + 148 - 14); y = px(3 + 22)
    logo = Image.open("/home/claude/book/assets/wm_light_coral.png" if acc != (150, 196, 70) else "/home/claude/book/assets/wm_light.png").convert("RGBA")
    lw = px(34); logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    img.paste(logo, (bx0, y), logo); y += logo.height + px(12)
    fh_ = F(BEBAS, 15)
    for ln in head:
        d.text((bx0, y), ln, font=fh_, fill=acc if ln is head[-1] else CREAM); y += int(fh_.size * .95)
    y += px(7)
    fb = F(FIRA, 3.6)
    for ln in wrap(d, blurb, fb, bx1 - bx0):
        d.text((bx0, y), ln, font=fb, fill=(236, 222, 204)); y += int(fb.size * 1.55)
    y += px(6)
    fbl = F(FIRAM, 3.6)
    for b in bullets:
        d.ellipse((bx0, y + px(1.2), bx0 + px(2), y + px(3.2)), fill=acc)
        d.text((bx0 + px(5), y), b, font=fbl, fill=CREAM); y += int(fbl.size * 1.9)
    # barcode area + handle
    bw, bh = px(42), px(26)
    d.rectangle((bx1 - bw, px(3 + 210 - 14) - bh, bx1, px(3 + 210 - 14)), fill=(255, 255, 255))
    fsm = F(FIRA, 2.6)
    t = "ISBN barkodu"; d.text((bx1 - bw / 2 - d.textlength(t, font=fsm) / 2, px(3 + 210 - 14) - bh / 2 - fsm.size / 2), t, font=fsm, fill=(150, 150, 150))
    fh2 = F(BEBAS, 5)
    d.text((bx0, px(3 + 210 - 14) - fh2.size), "@KONUSANKOKTEYLLER", font=fh2, fill=acc)
    img.save(f"/home/claude/book/print/{name}.pdf", "PDF", resolution=DPI)
    img.save(f"/home/claude/book/print/{name}.jpg", quality=92, dpi=(DPI, DPI))
    return img


if __name__ == "__main__":
    a = spread(covers.cover_klasik(tag="KONUŞAN KOKTEYLLER"[0:0] or " "), (110, 28, 38), (242, 160, 130), 12, "100 KLASİK KOKTEYL   ·   KONUŞAN KOKTEYLLER",
               ["BAR ARKASINDAN,", "EVİNE."],
               "On yılım bar arkasında geçti. O yıllarda en çok duyduğum soru hep aynıydı: “Bunu evde nasıl yaparım?” Bu kitap o sorunun cevabı. Negroni'den Mai Tai'ye dünyanın en bilinen 100 kokteyli; tam ölçüleri, adım adım yapılışı ve tezgâhın arkasından bar sırlarıyla. Her tarifin karşı sayfasında da kokteylin kendisi.",
               ["100 klasik tarif, tam ölçüleriyle", "Her kokteyl için bir bar sırrı", "100 tam sayfa illüstrasyon"], "100_Klasik_Kokteyl_BASKI_kapak")
    b = spread(covers.cover_evde(tag=" "), (22, 23, 26), (150, 196, 70), 4, "EVDE KOKTEYL",
               ["SHAKER YOK MU?", "SORUN YOK."],
               "Kokteyl yapmak için pahalı bar ekipmanı gerekmez. Bir kavanoz, bir shot bardağı, bir çay kaşığı ve bol buz yeter. Bu kitap mutfağındaki eşyalarla nasıl ölçeceğini, sallayacağını, karıştıracağını ve süzeceğini adım adım anlatıyor. Sonunda da Türkiye'de kolay bulunan malzemelerle 20 bonus tarif seni bekliyor.",
               ["Kavanozla, kaşıkla kokteyl rehberi", "Ev yapımı şuruplar ve denge formülleri", "20 resimli bonus tarif"], "Evde_Kokteyl_BASKI_kapak")
    s = Image.new("RGB", (a.width // 6, a.height // 6 * 2 + 20), "white")
    s.paste(a.resize((a.width // 6, a.height // 6)), (0, 0))
    bb = b.resize((b.width // 6, b.height // 6)); s.paste(bb, (0, a.height // 6 + 20))
    s.save("/tmp/covers_chk.jpg", quality=85)
    print("ok", a.size, b.size)
