"""Story image 1080x1920 from a carousel cover: python3 story.py <cover.jpg> <palette> <out.jpg>"""
import sys
from kk import *
from PIL import ImageFilter

SW, SH = 1080 * S, 1920 * S


def story(cover_path, pal, out):
    P = PALETTES[pal]
    img = Image.new("RGB", (SW, SH), P["bg"])
    grain(img, [gr(P["bg"], -7), gr(P["bg"], 7)], seed=91)
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)
    # header
    wordmark(img, 70 * S, 90 * S, 150 * S, *P["logo"])
    f = F(BEBAS, 64)
    t = "YENİ HİKÂYE"
    d.text((SW - 70 * S - d.textlength(t, font=f), 110 * S), t, font=f, fill=P["num"])
    # cover card, tilted with shadow
    cv = Image.open(cover_path).convert("RGBA")
    cw = 840 * S; cv = cv.resize((cw, int(cv.height * cw / cv.width)), Image.LANCZOS)
    pad = 40 * S
    card = Image.new("RGBA", (cv.width + 2 * pad, cv.height + 2 * pad), (0, 0, 0, 0))
    card.paste(cv, (pad, pad))
    card = card.rotate(-3, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), card)
    sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
    x = (SW - card.width) // 2; y = 230 * S
    img.alpha_composite(sh, (x + 18 * S, y + 30 * S)); img.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(img)
    # offer band
    by = 1350 * S
    d.rounded_rectangle((70 * S, by, SW - 70 * S, by + 210 * S), 36 * S, fill=P["emph_text"])
    f1 = F(BEBAS, 76); f2 = F(BEBAS, 46)
    t1 = "E-KİTAPLAR %20 İNDİRİMDE"
    d.text(((SW - d.textlength(t1, font=f1)) / 2, by + 28 * S), t1, font=f1, fill=(34, 24, 20))
    a, b = "LANSMANA ÖZEL · ", "YILBAŞINA KADAR"
    wa, wb = d.textlength(a, font=f2), d.textlength(b, font=f2)
    x0 = (SW - wa - wb) / 2
    d.text((x0, by + 120 * S), a, font=f2, fill=(34, 24, 20))
    d.text((x0 + wa, by + 120 * S), b, font=f2, fill=(178, 22, 32))
    # link sticker spot
    ly = 1600 * S
    d.rounded_rectangle((270 * S, ly, SW - 270 * S, ly + 120 * S), 60 * S, outline=P["text"], width=4 * S)
    f3 = F(BEBAS, 48); t = "LİNKE DOKUN ↓"
    t = "LİNK BURADA"
    d.text(((SW - d.textlength(t, font=f3)) / 2, ly + 34 * S), t, font=f3, fill=P["text"])
    img.convert("RGB").resize((1080, 1920), Image.LANCZOS).save(out, quality=92)


if __name__ == "__main__":
    story(sys.argv[1], sys.argv[2], sys.argv[3])
    print("ok")
