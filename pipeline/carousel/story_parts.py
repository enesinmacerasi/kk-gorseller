"""Story pieces (transparent PNG stickers) to place around a feed post shared to story.
python3 story_parts.py <outdir>  -> logo.png, yeni-gonderi.png, indirim.png, link-burada.png, hepsi-bir-arada.png, onizleme.jpg"""
import sys, os, math
from kk import *

P = PALETTES["komur"]; BG = P["bg"]; LIME = P["emph_text"]; CREAM = P["text"]; INK_ = (34, 24, 20); RED_ = (178, 22, 32)
out = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(out, exist_ok=True)
S2 = 2

def save_png(L, name):
    L = L.resize((L.width // S2, L.height // S2), Image.LANCZOS); L.save(os.path.join(out, name)); return L

def logo_piece():
    h = 150 * S2; w = int(LN.width * h / LN.height); pad = 40 * S2
    L = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 50 * S2, fill=BG + (255,))
    n, r = LN.resize((w, h), Image.LANCZOS), LR.resize((w, h), Image.LANCZOS)
    L.paste(CREAM, (pad, pad), n); L.paste(LIME, (pad, pad), r)
    return L

def tag_piece(t="YENİ GÖNDERİ"):
    f = ImageFont.truetype(BEBAS, 80 * S2); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = d0.textlength(t, font=f)
    L = Image.new("RGBA", (int(tw + 90 * S2), 130 * S2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 65 * S2, fill=LIME + (255,))
    d.text((45 * S2, 22 * S2), t, font=f, fill=INK_)
    return L

def band_piece():
    W_ = 940 * S2; L = Image.new("RGBA", (W_, 210 * S2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, W_ - 1, L.height - 1), 36 * S2, fill=LIME + (255,))
    f1 = ImageFont.truetype(BEBAS, 76 * S2); f2 = ImageFont.truetype(BEBAS, 46 * S2)
    t1 = "E-KİTAPLAR %20 İNDİRİMDE"
    d.text(((W_ - d.textlength(t1, font=f1)) / 2, 28 * S2), t1, font=f1, fill=INK_)
    a, b = "LANSMANA ÖZEL · ", "YILBAŞINA KADAR"
    wa, wb = d.textlength(a, font=f2), d.textlength(b, font=f2); x0 = (W_ - wa - wb) / 2
    d.text((x0, 120 * S2), a, font=f2, fill=INK_); d.text((x0 + wa, 120 * S2), b, font=f2, fill=RED_)
    return L

def link_piece():
    f = ImageFont.truetype(BEBAS, 64 * S2); t = "LİNK BURADA"
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d0.textlength(t, font=f)
    W_ = int(tw + 100 * S2); L = Image.new("RGBA", (W_, 150 * S2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, W_ - 1, L.height - 1), 75 * S2, fill=BG + (255,), outline=CREAM + (255,), width=5 * S2)
    d.text((50 * S2, 34 * S2), t, font=f, fill=CREAM)
    return L

pieces = {"logo.png": logo_piece(), "yeni-gonderi.png": tag_piece(), "indirim.png": band_piece(), "link-burada.png": link_piece()}
small = {k: save_png(v, k) for k, v in pieces.items()}

# all-in-one transparent overlay (1080x1920): pieces placed around an empty 4:5 centre
A = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
lg = small["logo.png"]; A.alpha_composite(lg, (40, 60))
tg = small["yeni-gonderi.png"]; A.alpha_composite(tg, (1080 - 40 - tg.width, 60 + (lg.height - tg.height) // 2))
bd = small["indirim.png"]; A.alpha_composite(bd, ((1080 - bd.width) // 2, 1420))
lk = small["link-burada.png"]; A.alpha_composite(lk, ((1080 - lk.width) // 2, 1680))
A.save(os.path.join(out, "hepsi-bir-arada.png"))

# preview: black IG background + placeholder post + overlay
pv = Image.new("RGBA", (1080, 1920), BG + (255,)); d = ImageDraw.Draw(pv)
d.rounded_rectangle((140, 330, 940, 1330), 24, fill=(70, 66, 62))
f = ImageFont.truetype(BEBAS, 60); t = "GÖNDERİ BURADA"
d.text(((1080 - d.textlength(t, font=f)) / 2, 800), t, font=f, fill=(150, 145, 140))
pv.alpha_composite(A)
pv.convert("RGB").save(os.path.join(out, "onizleme.jpg"), quality=92)
print("ok")
