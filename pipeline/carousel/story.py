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
    for txt, ff, yy, col in (("E-KİTAPLAR %20 İNDİRİMDE", f1, 28, (34, 24, 20)), ("LANSMANA ÖZEL · YILBAŞINA KADAR", f2, 120, (34, 24, 20))):
        d.text(((SW - d.textlength(txt, font=ff)) / 2, by + yy * S), txt, font=ff, fill=col)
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
