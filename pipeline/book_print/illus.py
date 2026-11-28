"""Full-page flat illustrations for the printed books (154x216 mm with bleed @300dpi)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PW, PH = 1819, 2551          # 154 x 216 mm @ 300 dpi
BLEED = 35                   # 3 mm
BEBAS = "/home/claude/fonts/bebas-neue.ttf"
BRUSH = "/home/claude/fonts/caveat-brush.ttf"
FIRA = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Medium.ttf"
CREAM = (246, 234, 214)
INK = (34, 24, 20)
GLASSLINE = (250, 244, 232)
LIME = (150, 196, 70); LIME_L = (205, 228, 140); LIME_D = (70, 110, 35)
LEMON = (246, 206, 60); LEMON_L = (252, 236, 150); LEMON_D = (200, 150, 30)
ORANGE = (246, 140, 40); ORANGE_L = (252, 196, 120); ORANGE_D = (200, 90, 20)
GRAPE = (240, 120, 110); GRAPE_L = (252, 180, 170); GRAPE_D = (200, 110, 60)
MINT = (88, 170, 96); MINT_L = (150, 210, 140); MINT_D = (40, 104, 56)
CHERRY = (176, 20, 40)
BORDO = (110, 28, 38); KOMUR = (28, 26, 24)
CORAL = (242, 140, 110)


def F(path, px): return ImageFont.truetype(path, int(px))


def lighten(c, k=30): return tuple(min(255, x + k) for x in c[:3])
def darken(c, k=30): return tuple(max(0, x - k) for x in c[:3])


# ---------------- garnish primitives ----------------
def wheel(d, cx, cy, r, rind, flesh, flesh_l, seg=10, seed=1, pith=(242, 238, 214)):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rind)
    d.ellipse((cx - r * .9, cy - r * .9, cx + r * .9, cy + r * .9), fill=pith)
    rr = random.Random(seed)
    for i in range(seg):
        a0 = i * 2 * math.pi / seg + .07; a1 = (i + 1) * 2 * math.pi / seg - .07
        pts = [(cx + r * .08 * math.cos((a0 + a1) / 2), cy + r * .08 * math.sin((a0 + a1) / 2))]
        pts += [(cx + r * .82 * math.cos(a0 + (a1 - a0) * j / 12), cy + r * .82 * math.sin(a0 + (a1 - a0) * j / 12)) for j in range(13)]
        d.polygon(pts, fill=flesh)
        for _ in range(10):
            a = rr.uniform(a0 + .05, a1 - .05); r0 = rr.uniform(r * .2, r * .7); r1 = min(r * .8, r0 + rr.uniform(.08, .2) * r)
            d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a)), fill=flesh_l, width=max(2, int(r / 40)))


def citrus(kind):
    return {"lime": (LIME_D, LIME, LIME_L), "lemon": (LEMON_D, LEMON, LEMON_L), "orange": (ORANGE_D, ORANGE, ORANGE_L),
            "grapefruit": (GRAPE_D, GRAPE, GRAPE_L), "mandarin": (ORANGE_D, (250, 160, 50), ORANGE_L)}[kind]


def half_wheel_layer(r, kind, seed=1):
    L = Image.new("RGBA", (int(2 * r + 4), int(2 * r + 4)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    wheel(d, r + 2, r + 2, r, *citrus(kind), seed=seed)
    return L.crop((0, 0, L.width, int(r + 2 + r * .08)))


def leaf_poly(cx, cy, L, Wd, ang):
    pts = []
    for i in range(21):
        t = i / 20; pts.append((-L / 2 + L * t, -Wd * math.sin(math.pi * t) ** .85))
    for i in range(20, -1, -1):
        t = i / 20; pts.append((-L / 2 + L * t, Wd * math.sin(math.pi * t) ** .85))
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


def leaf(d, cx, cy, L, Wd, ang, col=MINT, vein=MINT_L):
    d.polygon(leaf_poly(cx, cy, L, Wd, ang), fill=col)
    ca, sa = math.cos(ang), math.sin(ang)
    d.line((cx - L * .42 * ca, cy - L * .42 * sa, cx + L * .42 * ca, cy + L * .42 * sa), fill=vein, width=max(2, int(L / 50)))


def mint_sprig(d, cx, cy, s, ang=-1.57):
    ca, sa = math.cos(ang), math.sin(ang)
    d.line((cx, cy, cx + s * ca, cy + s * sa), fill=MINT_D, width=int(s / 18))
    for k, side in [(.35, 1), (.55, -1), (.75, 1), (.95, 0)]:
        bx, by = cx + s * k * ca, cy + s * k * sa
        a2 = ang + side * 0.9
        leaf(d, bx + s * .22 * math.cos(a2), by + s * .22 * math.sin(a2), s * .48, s * .13, a2)


def cherry(d, cx, cy, r, stem=True):
    if stem:
        d.line((cx, cy - r * .6, cx + r * .9, cy - r * 2.6), fill=(90, 50, 30), width=max(3, int(r / 7)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CHERRY)
    d.ellipse((cx - r * .55, cy - r * .55, cx - r * .15, cy - r * .15), fill=(240, 120, 120))


def olive(d, cx, cy, r):
    d.ellipse((cx - r * 1.2, cy - r, cx + r * 1.2, cy + r), fill=(120, 150, 50))
    d.ellipse((cx + r * .5, cy - r * .3, cx + r * 1.05, cy + r * .3), fill=(200, 60, 50))


def peel(d, cx, cy, L, col, ang=-.4):
    pts = []
    for i in range(30):
        t = i / 29
        x = -L / 2 + L * t; y = math.sin(t * math.pi * 1.5) * L * .12
        pts.append((x, y))
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    d.line(P, fill=darken(col, 25), width=int(L * .2), joint="curve")
    d.line(P, fill=col, width=int(L * .15), joint="curve")
    d.line(P, fill=lighten(col, 40), width=int(L * .05), joint="curve")


def bean(d, cx, cy, r, ang=0):
    d.ellipse((cx - r * 1.3, cy - r, cx + r * 1.3, cy + r), fill=(70, 40, 25))
    d.line((cx - r * .9, cy, cx + r * .9, cy), fill=(40, 22, 14), width=max(2, int(r / 4)))


def pineapple(d, cx, cy, r):
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(250, 210, 80))
    d.pieslice((cx - r * .84, cy - r * .84, cx + r * .84, cy + r * .84), 180, 360, fill=(252, 230, 130))
    d.rectangle((cx - r, cy - r * .02, cx + r, cy + r * .1), fill=(200, 150, 40))
    for a in (-1.9, -1.57, -1.2):
        leaf(d, cx + math.cos(a) * r * 1.2, cy + math.sin(a) * r * 1.2, r * .9, r * .16, a, col=MINT_D, vein=MINT)


def strawberry(d, cx, cy, r):
    d.polygon([(cx - r, cy - r * .5), (cx + r, cy - r * .5), (cx, cy + r * 1.2)], fill=(220, 40, 50))
    d.ellipse((cx - r, cy - r, cx + r, cy + r * .2), fill=(220, 40, 50))
    rr = random.Random(int(cx))
    for _ in range(12):
        x = cx + rr.uniform(-r * .7, r * .7); y = cy + rr.uniform(-r * .6, r * .6)
        d.ellipse((x - 4, y - 6, x + 4, y + 6), fill=(255, 220, 120))
    for a in (-2.4, -1.57, -.7):
        leaf(d, cx + math.cos(a) * r * .6, cy - r * .7 + math.sin(a) * r * .3, r * .7, r * .2, a, col=MINT, vein=MINT_L)


def berry(d, cx, cy, r, col=(60, 30, 70)):
    for (dx, dy) in [(0, 0), (-.5, -.4), (.5, -.4), (-.5, .4), (.5, .4), (0, -.8), (0, .8)]:
        x, y = cx + dx * r, cy + dy * r
        d.ellipse((x - r * .42, y - r * .42, x + r * .42, y + r * .42), fill=col)
        d.ellipse((x - r * .2, y - r * .25, x - r * .02, y - r * .07), fill=lighten(col, 60))


def cucumber(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(60, 120, 50))
    d.ellipse((cx - r * .88, cy - r * .88, cx + r * .88, cy + r * .88), fill=(210, 236, 170))
    for a in range(0, 360, 60):
        x = cx + math.cos(math.radians(a)) * r * .4; y = cy + math.sin(math.radians(a)) * r * .4
        d.ellipse((x - r * .08, y - r * .14, x + r * .08, y + r * .14), fill=(240, 248, 220))


def jalapeno(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(50, 120, 40))
    d.ellipse((cx - r * .75, cy - r * .75, cx + r * .75, cy + r * .75), fill=(170, 210, 110))
    for a in range(0, 360, 72):
        x = cx + math.cos(math.radians(a)) * r * .35; y = cy + math.sin(math.radians(a)) * r * .35
        d.ellipse((x - r * .1, y - r * .1, x + r * .1, y + r * .1), fill=(245, 240, 200))


def watermelon(d, cx, cy, r):
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 200, 340, fill=(60, 130, 50))
    d.pieslice((cx - r * .9, cy - r * .9, cx + r * .9, cy + r * .9), 200, 340, fill=(240, 80, 90))
    for a in (230, 255, 285, 310):
        x = cx + math.cos(math.radians(a)) * r * .55; y = cy + math.sin(math.radians(a)) * r * .55
        d.ellipse((x - 6, y - 10, x + 6, y + 10), fill=(30, 20, 20))


def passion(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(110, 50, 90))
    d.ellipse((cx - r * .82, cy - r * .82, cx + r * .82, cy + r * .82), fill=(250, 200, 60))
    rr = random.Random(5)
    for _ in range(14):
        x = cx + rr.uniform(-r * .5, r * .5); y = cy + rr.uniform(-r * .5, r * .5)
        d.ellipse((x - r * .07, y - r * .07, x + r * .07, y + r * .07), fill=(40, 30, 20))


def pomegranate(d, cx, cy, r):
    rr = random.Random(int(cx + cy))
    for _ in range(9):
        x = cx + rr.uniform(-r, r); y = cy + rr.uniform(-r * .6, r * .6); s = r * .22
        d.ellipse((x - s, y - s * 1.2, x + s, y + s * 1.2), fill=(190, 20, 50))
        d.ellipse((x - s * .4, y - s * .7, x, y - s * .2), fill=(250, 150, 160))


def cinnamon(d, cx, cy, L, ang=-1.1):
    ca, sa = math.cos(ang), math.sin(ang)
    d.line((cx - L / 2 * ca, cy - L / 2 * sa, cx + L / 2 * ca, cy + L / 2 * sa), fill=(140, 80, 40), width=int(L * .12))
    d.line((cx - L / 2 * ca, cy - L / 2 * sa, cx + L / 2 * ca, cy + L / 2 * sa), fill=(110, 60, 30), width=int(L * .04))


def sugar_cube(d, cx, cy, s):
    d.polygon([(cx, cy - s * .35), (cx + s * .5, cy - s * .1), (cx, cy + s * .15), (cx - s * .5, cy - s * .1)], fill=(255, 253, 248))
    d.polygon([(cx - s * .5, cy - s * .1), (cx, cy + s * .15), (cx, cy + s * .7), (cx - s * .5, cy + s * .45)], fill=(226, 220, 208))
    d.polygon([(cx + s * .5, cy - s * .1), (cx, cy + s * .15), (cx, cy + s * .7), (cx + s * .5, cy + s * .45)], fill=(205, 198, 186))


def apple(d, cx, cy, r):
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(200, 40, 40))
    d.pieslice((cx - r * .9, cy - r * .9, cx + r * .9, cy + r * .9), 180, 360, fill=(250, 240, 200))
    d.ellipse((cx - r * .2, cy - r * .45, cx - r * .05, cy - r * .2), fill=(90, 50, 30))
    d.ellipse((cx + r * .05, cy - r * .45, cx + r * .2, cy - r * .2), fill=(90, 50, 30))


def peach(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 170, 110))
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 200, 320, fill=(240, 110, 90))
    d.line((cx, cy - r, cx, cy + r * .2), fill=(220, 120, 80), width=int(r * .06))
    leaf(d, cx + r * .4, cy - r * 1.05, r * .9, r * .22, -.5, col=MINT, vein=MINT_L)


def pear(d, cx, cy, r):
    d.ellipse((cx - r, cy - r * .2, cx + r, cy + r * 1.4), fill=(200, 210, 90))
    d.ellipse((cx - r * .6, cy - r * 1.1, cx + r * .6, cy + r * .3), fill=(200, 210, 90))
    d.line((cx, cy - r * 1.05, cx + r * .2, cy - r * 1.5), fill=(90, 60, 30), width=int(r * .1))


def ginger(d, cx, cy, r):
    for (dx, dy, s) in [(0, 0, 1), (.9, -.3, .7), (-.8, .2, .65)]:
        x, y = cx + dx * r, cy + dy * r
        d.ellipse((x - r * s, y - r * s * .6, x + r * s, y + r * s * .6), fill=(220, 180, 120))
        d.ellipse((x - r * s * .7, y - r * s * .35, x + r * s * .7, y + r * s * .35), fill=(240, 214, 160))


def chili(d, cx, cy, r):
    d.polygon([(cx - r * 1.4, cy - r * .3), (cx + r, cy - r * .4), (cx + r * 1.2, cy), (cx + r, cy + r * .35), (cx - r * 1.4, cy + r * .1)], fill=(210, 40, 30))
    d.line((cx + r * 1.1, cy - r * .1, cx + r * 1.5, cy - r * .5), fill=MINT_D, width=int(r * .2))


def juniper(d, cx, cy, r):
    for (dx, dy) in [(0, 0), (1.5, .4), (.6, 1.3)]:
        x, y = cx + dx * r, cy + dy * r
        d.ellipse((x - r * .6, y - r * .6, x + r * .6, y + r * .6), fill=(60, 70, 110))
        d.ellipse((x - r * .3, y - r * .35, x - r * .05, y - r * .1), fill=(150, 160, 200))


def plane(d, cx, cy, s):
    d.polygon([(cx - s, cy), (cx + s, cy - s * .45), (cx - s * .2, cy + s * .15)], fill=(250, 248, 240))
    d.polygon([(cx - s * .2, cy + s * .15), (cx + s, cy - s * .45), (cx - s * .05, cy + s * .45)], fill=(215, 210, 200))


def herb(d, cx, cy, s):
    d.line((cx, cy, cx, cy - s), fill=(60, 120, 50), width=int(s / 20))
    for k in (.3, .55, .8):
        for side in (-1, 1):
            leaf(d, cx + side * s * .18, cy - s * k, s * .34, s * .12, -1.57 + side * .8, col=(90, 160, 70), vein=(160, 210, 130))


# ---------------- glasses ----------------
def mix(a, b, t): return tuple(int(x + (y - x) * t) for x, y in zip(a[:3], b[:3]))


CUR_LIQ = [(230, 236, 230)]


def ice_cube(d, cx, cy, s, a=0.2, col=None):
    pts = [(cx + s * math.cos(a + i * math.pi / 2), cy + s * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=mix(CUR_LIQ[0], (250, 252, 250), .62)); d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=max(3, int(s / 12)))


def bubbles(d, box, n, seed=3, r=(5, 12)):
    rr = random.Random(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x = rr.uniform(x0, x1); y = rr.uniform(y0, y1); rad = rr.uniform(*r)
        d.ellipse((x - rad, y - rad, x + rad, y + rad), outline=(255, 255, 255, 220), width=3)


def draw_glass(L, kind, liq, o):
    """Draw into RGBA layer L (1400x1700). Returns rim anchor dict for garnish."""
    d = ImageDraw.Draw(L)
    CUR_LIQ[0] = liq
    W, H = L.size; cx = W / 2
    lw = 14
    top_col = lighten(liq, 28)
    layer2 = o.get("layer")
    foam = o.get("foam"); ice = o.get("ice", 0); crushed = o.get("crushed"); fizz = o.get("fizz")
    A = {}
    if kind in ("coupe", "martini"):
        top = 380; rim = 470 if kind == "coupe" else 520
        if kind == "coupe":
            bowl = [(cx - rim, top), (cx - 330, top + 190), (cx - 120, top + 280), (cx - 20, top + 300), (cx + 20, top + 300), (cx + 120, top + 280), (cx + 330, top + 190), (cx + rim, top)]
            sb = top + 295
        else:
            bowl = [(cx - rim, top), (cx - 30, top + 470), (cx + 30, top + 470), (cx + rim, top)]
            sb = top + 465
        if o.get("frozen"):
            d.ellipse((cx - rim * .92, top - 170, cx + rim * .92, top + 60), fill=lighten(liq, 40))
        d.polygon(bowl, fill=liq)
        d.ellipse((cx - rim, top - 45, cx + rim, top + 45), fill=top_col)
        if foam:
            d.ellipse((cx - rim * .97, top - 42, cx + rim * .97, top + 42), fill=(250, 246, 232))
            if o.get("dots"):
                for dx in (-120, 0, 120): d.ellipse((cx + dx - 16, top - 10, cx + dx + 16, top + 14), fill=(150, 40, 30))
        if o.get("rim"):
            d.arc((cx - rim, top - 45, cx + rim, top + 45), 0, 360, fill=o["rim"], width=34)
        if o.get("frozen"):
            rr = random.Random(2)
            for _ in range(120):
                x = rr.uniform(cx - rim * .8, cx + rim * .8); y = rr.uniform(top - 150, top + 20)
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 255, 250))
        d.line(bowl, fill=GLASSLINE, width=lw)
        d.ellipse((cx - rim, top - 45, cx + rim, top + 45), outline=GLASSLINE, width=lw - 4)
        d.rectangle((cx - 16, sb, cx + 16, sb + 560), fill=GLASSLINE)
        d.ellipse((cx - 250, sb + 540, cx + 250, sb + 610), fill=GLASSLINE)
        d.line((cx - rim * .7, top + 60, cx - rim * .45, top + 170), fill=(255, 255, 255), width=18)
        A = dict(rim_l=(cx - rim, top), rim_r=(cx + rim, top), top=top, cx=cx, inside=(cx, top + 120))
    elif kind in ("rocks", "highball", "tumbler", "pint", "tea"):
        if kind == "rocks": x0, x1, top, bot = cx - 380, cx + 380, 720, 1460
        elif kind == "tumbler": x0, x1, top, bot = cx - 330, cx + 330, 560, 1460
        elif kind == "pint": x0, x1, top, bot = cx - 360, cx + 360, 300, 1460
        elif kind == "tea": x0, x1, top, bot = cx - 260, cx + 260, 700, 1460
        else: x0, x1, top, bot = cx - 300, cx + 300, 260, 1460
        taper = 40 if kind in ("rocks", "highball", "tumbler") else (110 if kind == "pint" else 0)
        lt = top + (110 if kind != "rocks" else 150)
        if kind == "tea":
            body = [(x0, top), (cx - 160, top + 380), (x0 + 40, bot - 20), (x1 - 40, bot - 20), (cx + 160, top + 380), (x1, top)]
            inner = [(x0 + 30, lt), (cx - 140, top + 380), (x0 + 60, bot - 40), (x1 - 60, bot - 40), (cx + 140, top + 380), (x1 - 30, lt)]
            d.polygon(inner, fill=liq)
        else:
            inner = [(x0 + 20, lt), (x0 + taper + 20, bot - 50), (x1 - taper - 20, bot - 50), (x1 - 20, lt)]
            d.polygon(inner, fill=liq)
            body = [(x0, top), (x0 + taper, bot), (x1 - taper, bot), (x1, top)]
        if layer2:
            yy = lt + (bot - lt) * (1 - layer2[1])
            dl = [(x0 + 20 + taper * (yy - lt) / (bot - lt), yy), (x0 + taper + 20, bot - 50), (x1 - taper - 20, bot - 50), (x1 - 20 - taper * (yy - lt) / (bot - lt), yy)]
            d.polygon(dl, fill=layer2[0])
        if o.get("float"):
            d.polygon([(x0 + 20, lt), (x0 + 20 + taper * .2, lt + 260), (x1 - 20 - taper * .2, lt + 260), (x1 - 20, lt)], fill=o["float"])
            top_col = lighten(o["float"], 20)
        d.ellipse((x0 + 20, lt - 34, x1 - 20, lt + 34), fill=top_col)
        if foam:
            d.rectangle((x0 + 22, lt - 10, x1 - 22, lt + 90), fill=(250, 246, 232))
            d.ellipse((x0 + 22, lt - 40, x1 - 22, lt + 30), fill=(255, 252, 240))
            if o.get("dots"):
                for dx in (-90, 0, 90): d.ellipse((cx + dx - 14, lt - 14, cx + dx + 14, lt + 8), fill=(150, 40, 30))
        if o.get("cream"):
            d.rectangle((x0 + 22, lt - 10, x1 - 22, lt + 150), fill=(248, 242, 226))
            d.ellipse((x0 + 22, lt - 44, x1 - 22, lt + 30), fill=(255, 250, 238))
        rr = random.Random(int(liq[0] + liq[1]))
        if crushed:
            for _ in range(70):
                x = rr.uniform(x0 + 70, x1 - 70); y = rr.uniform(lt - 20, bot - 100); s = rr.uniform(24, 44)
                d.polygon([(x, y - s), (x + s, y), (x, y + s * .8), (x - s * .9, y)], fill=mix(liq, (252, 252, 250), .55))
        for i in range(ice):
            ice_cube(d, rr.uniform(x0 + 170, x1 - 170), lt + 40 + i * (bot - lt - 260) / max(1, ice) + rr.uniform(0, 60), rr.uniform(120, 150) if kind != "rocks" else 210, rr.uniform(-.4, .4))
        if fizz: bubbles(d, (x0 + 60, lt + 40, x1 - 60, bot - 80), 60)
        if o.get("big_cube"):
            ice_cube(d, cx - 20, lt + 260, 250, .15)
        if o.get("rim"):
            d.line((x0, top, x1, top), fill=o["rim"], width=44)
        d.line(body, fill=GLASSLINE, width=lw)
        d.ellipse((x0, top - 34, x1, top + 34), outline=GLASSLINE, width=lw - 4)
        d.rectangle((x0 + taper + 6, bot - 52, x1 - taper - 6, bot), fill=(240, 232, 216))
        d.line((x0 + 60, top + 80, x0 + 80, bot - 160), fill=(255, 255, 255), width=20)
        A = dict(rim_l=(x0, top), rim_r=(x1, top), top=top, cx=cx, inside=(cx, lt + 120))
    elif kind in ("flute", "wine"):
        if kind == "flute":
            top, bt = 160, 1010; hw = 170
            body = [(cx - hw, top), (cx - hw - 10, top + 500), (cx - 70, bt), (cx + 70, bt), (cx + hw + 10, top + 500), (cx + hw, top)]
            lt = top + 120
            inner = [(cx - hw + 14, lt), (cx - hw + 4, top + 500), (cx - 60, bt - 16), (cx + 60, bt - 16), (cx + hw - 4, top + 500), (cx + hw - 14, lt)]
        else:
            top, bt = 260, 1020; hw = 430
            body = [(cx - hw + 40, top), (cx - hw, top + 300), (cx - hw + 60, top + 600), (cx - 150, bt - 30), (cx, bt), (cx + 150, bt - 30), (cx + hw - 60, top + 600), (cx + hw, top + 300), (cx + hw - 40, top), ]
            lt = top + 250
            inner = [(cx - hw + 10, lt), (cx - hw + 20, top + 300), (cx - hw + 75, top + 590), (cx - 140, bt - 44), (cx, bt - 16), (cx + 140, bt - 44), (cx + hw - 75, top + 590), (cx + hw - 20, top + 300), (cx + hw - 10, lt)]
        d.polygon(inner, fill=liq)
        d.ellipse((inner[0][0], lt - 30, inner[-1][0], lt + 30), fill=top_col)
        if layer2:
            d.polygon([(p[0], max(p[1], lt + (bt - lt) * (1 - layer2[1]))) for p in inner], fill=layer2[0])
        if fizz: bubbles(d, (cx - hw * .6, lt + 40, cx + hw * .6, bt - 60), 50, r=(4, 10))
        rr = random.Random(9)
        for i in range(ice):
            ice_cube(d, cx + rr.uniform(-hw * .4, hw * .4), lt + 120 + i * 140, 110, rr.uniform(-.4, .4))
        d.line(body, fill=GLASSLINE, width=lw)
        d.ellipse((body[0][0], top - 30, body[-1][0], top + 30), outline=GLASSLINE, width=lw - 4)
        d.rectangle((cx - 15, bt, cx + 15, 1560), fill=GLASSLINE)
        d.ellipse((cx - 240, 1530, cx + 240, 1600), fill=GLASSLINE)
        d.line((body[0][0] + 50, top + 80, body[0][0] + 40, top + 420), fill=(255, 255, 255), width=18)
        A = dict(rim_l=(body[0][0], top), rim_r=(body[-1][0], top), top=top, cx=cx, inside=(cx, lt + 100))
    elif kind in ("mug", "irish", "cup"):
        if kind == "mug":
            x0, x1, top, bot = cx - 350, cx + 350, 560, 1460
            d.rounded_rectangle((x0, top, x1, bot), 40, fill=(196, 110, 60))
            d.rectangle((x0 + 80, top + 30, x0 + 140, bot - 40), fill=(232, 160, 110))
            d.rectangle((x0 + 200, top + 30, x0 + 230, bot - 40), fill=(220, 140, 90))
            d.arc((x1 - 110, top + 160, x1 + 230, top + 620), -90, 90, fill=(170, 90, 45), width=60)
            d.ellipse((x0, top - 40, x1, top + 40), fill=(170, 90, 45))
            d.ellipse((x0 + 20, top - 26, x1 - 20, top + 26), fill=liq)
            for i in range(o.get("ice", 3)):
                ice_cube(d, cx - 200 + i * 190, top - 40, 95, .3 + i * .4)
        elif kind == "cup":
            x0, x1, top, bot = cx - 330, cx + 330, 640, 1460
            mc = o.get("cupcol", (60, 90, 110))
            d.rounded_rectangle((x0, top, x1, bot), 70, fill=mc)
            d.arc((x1 - 110, top + 160, x1 + 230, top + 560), -90, 90, fill=darken(mc, 20), width=60)
            d.ellipse((x0, top - 40, x1, top + 40), fill=darken(mc, 25))
            d.ellipse((x0 + 24, top - 26, x1 - 24, top + 26), fill=liq)
            if ice:
                for i in range(2): ice_cube(d, cx - 120 + i * 220, top - 30, 90, .3 + i * .5)
            if o.get("steam"):
                for k in (-120, 0, 120):
                    d.line([(cx + k + 30 * math.sin(t / 3), top - 80 - t * 22) for t in range(16)], fill=(255, 255, 255, 170), width=16, joint="curve")
        else:
            x0, x1, top, bot = cx - 300, cx + 300, 380, 1260
            inner = [(x0 + 20, top + 60), (x0 + 50, bot - 30), (x1 - 50, bot - 30), (x1 - 20, top + 60)]
            d.polygon(inner, fill=liq)
            if o.get("cream"):
                d.rectangle((x0 + 22, top + 30, x1 - 22, top + 230), fill=(248, 242, 226))
            d.ellipse((x0 + 20, top + 30, x1 - 20, top + 90), fill=(255, 250, 238) if o.get("cream") else top_col)
            d.line([(x0, top), (x0 + 40, bot), (x1 - 40, bot), (x1, top)], fill=GLASSLINE, width=lw)
            d.ellipse((x0, top - 30, x1, top + 30), outline=GLASSLINE, width=lw - 4)
            d.arc((x1 - 100, top + 140, x1 + 200, top + 600), -90, 90, fill=GLASSLINE, width=26)
            d.rectangle((cx - 40, bot, cx + 40, bot + 160), fill=GLASSLINE)
            d.ellipse((cx - 230, bot + 140, cx + 230, bot + 210), fill=GLASSLINE)
            d.line((x0 + 60, top + 120, x0 + 80, bot - 120), fill=(255, 255, 255), width=18)
            if o.get("steam"):
                for k in (-120, 0, 120):
                    d.line([(cx + k + 30 * math.sin(t / 3), top - 60 - t * 22) for t in range(14)], fill=(255, 255, 255, 170), width=16, joint="curve")
        A = dict(rim_l=(x0, top), rim_r=(x1, top), top=top, cx=cx, inside=(cx, top + 60))
    elif kind == "jar":
        x0, x1, top, bot = cx - 330, cx + 330, 540, 1460
        d.rounded_rectangle((x0 + 20, top + 60, x1 - 20, bot - 20), 70, fill=liq)
        d.ellipse((x0 + 20, top + 30, x1 - 20, top + 100), fill=top_col)
        if foam: d.rounded_rectangle((x0 + 24, top + 50, x1 - 24, top + 160), 30, fill=(250, 246, 232))
        rr = random.Random(4)
        for i in range(ice): ice_cube(d, rr.uniform(x0 + 160, x1 - 160), top + 260 + i * 200, 130, rr.uniform(-.4, .4))
        d.rounded_rectangle((x0, top, x1, bot), 80, outline=GLASSLINE, width=lw)
        for yy in (top + 30, top + 60): d.line((x0 + 40, yy, x1 - 40, yy), fill=GLASSLINE, width=8)
        # lid set aside
        d.rounded_rectangle((x1 - 40, top - 230, x1 + 260, top - 140), 20, fill=(200, 160, 60))
        for i in range(1, 7): d.line((x1 - 40 + i * 43, top - 226, x1 - 40 + i * 43, top - 144), fill=(170, 130, 40), width=6)
        d.line((x0 + 70, top + 140, x0 + 70, bot - 140), fill=(255, 255, 255), width=20)
        A = dict(rim_l=(x0, top), rim_r=(x1, top), top=top, cx=cx, inside=(cx, top + 200))
    elif kind == "tiki":
        top, bot = 260, 1500
        prof = [(0, 330), (.25, 270), (.45, 330), (.7, 380), (.88, 300), (1, 230)]
        def xat(t):
            for (a, wa), (b, wb) in zip(prof, prof[1:]):
                if a <= t <= b: return wa + (wb - wa) * (t - a) / (b - a)
        ys = [top + (bot - top) * i / 40 for i in range(41)]
        left = [(cx - xat((y - top) / (bot - top)), y) for y in ys]; right = [(cx + xat((y - top) / (bot - top)), y) for y in ys[::-1]]
        lt = top + 90
        inner = [(x + 22, y) for x, y in left if y >= lt] + [(x - 22, y) for x, y in right if y >= lt]
        d.polygon(inner, fill=liq)
        if layer2:
            yy = lt + (bot - lt) * (1 - layer2[1])
            d.polygon([(x, max(y, yy)) for x, y in inner], fill=layer2[0])
        if crushed:
            rr = random.Random(7)
            for _ in range(70):
                x = cx + rr.uniform(-230, 230); y = rr.uniform(lt, bot - 130); s = rr.uniform(24, 42)
                d.polygon([(x, y - s), (x + s, y), (x, y + s * .8), (x - s * .9, y)], fill=mix(liq, (252, 252, 250), .55))
        if o.get("white"):
            d.polygon(inner, fill=(250, 246, 232))
        d.line(left + right + [left[0]], fill=GLASSLINE, width=lw)
        d.ellipse((cx - 330, top - 34, cx + 330, top + 34), outline=GLASSLINE, width=lw - 4)
        d.line((cx - 240, top + 120, cx - 200, bot - 160), fill=(255, 255, 255), width=18)
        A = dict(rim_l=(cx - 330, top), rim_r=(cx + 330, top), top=top, cx=cx, inside=(cx, lt + 120))
    elif kind == "pitcher":
        x0, x1, top, bot = cx - 380, cx + 330, 420, 1480
        d.polygon([(x0 + 30, top + 120), (x0 + 60, bot - 30), (x1 - 40, bot - 30), (x1 - 20, top + 120)], fill=liq)
        rr = random.Random(3)
        for _ in range(5):
            x = rr.uniform(x0 + 140, x1 - 140); y = rr.uniform(top + 260, bot - 200)
            wheel(d, x, y, 90, *citrus("orange"), seed=int(x))
        for _ in range(4):
            x = rr.uniform(x0 + 140, x1 - 140); y = rr.uniform(top + 260, bot - 200)
            d.rectangle((x - 50, y - 50, x + 50, y + 50), fill=(250, 240, 200)); d.rectangle((x - 50, y - 60, x + 50, y - 40), fill=(200, 40, 40))
        d.line([(x0 - 60, top - 40), (x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top), (x0 + 40, top)], fill=GLASSLINE, width=lw)
        d.arc((x1 - 80, top + 150, x1 + 240, top + 700), -90, 90, fill=GLASSLINE, width=30)
        d.line((x0 + 90, top + 150, x0 + 110, bot - 140), fill=(255, 255, 255), width=20)
        A = dict(rim_l=(x0, top), rim_r=(x1, top), top=top, cx=cx, inside=(cx, top + 200))
    return A


def garnish(L, A, items):
    d = ImageDraw.Draw(L)
    rx, ry = A["rim_r"]; lx, ly = A["rim_l"]; cx = A["cx"]; top = A["top"]
    for g in items:
        if g in ("lime", "lemon", "orange", "grapefruit", "mandarin"):
            hw = half_wheel_layer(150, g, seed=len(g))
            hw = hw.rotate(-28, expand=True, resample=Image.BICUBIC)
            L.alpha_composite(hw, (int(rx - hw.width * .55), int(ry - hw.height * .75)))
        elif g in ("lime_in", "lemon_in", "orange_in"):
            for i in range(2):
                wheel(d, cx - 120 + i * 220, A["inside"][1] + 160 + i * 180, 120, *citrus(g[:-3]), seed=i)
        elif g == "peel": peel(d, rx - 80, ry - 90, 340, ORANGE, -.5)
        elif g == "lemonpeel": peel(d, rx - 80, ry - 90, 320, LEMON, -.5)
        elif g == "grapepeel": peel(d, rx - 80, ry - 90, 320, GRAPE, -.5)
        elif g == "cherry": d.line((rx - 260, ry - 60, rx - 120, ry - 200), fill=(90, 50, 30), width=10); cherry(d, rx - 280, ry - 40, 70, stem=False)
        elif g == "cherry_drop": cherry(d, A["inside"][0] + 60, A["inside"][1] + 60, 70)
        elif g == "olive":
            d.line((lx + 60, ly - 300, cx + 180, A["inside"][1] + 140), fill=(200, 170, 120), width=12)
            for k in range(3 if "olive3" in items else 1): olive(d, cx + 40 + k * 60, A["inside"][1] + 40 + k * 46, 48)
        elif g == "mint": mint_sprig(d, cx - 140, top + 40, 420, -1.9)
        elif g == "beans":
            for k in (-90, 0, 90): bean(d, cx + k, top - 4, 34)
        elif g == "straw":
            d.line((cx + 120, top - 330, cx + 40, A["inside"][1] + 600), fill=CORAL, width=30)
        elif g == "pineapple": pineapple(d, lx + 80, ly - 20, 170)
        elif g == "strawberry": strawberry(d, rx - 60, ry - 80, 110)
        elif g == "berry": berry(d, rx - 120, ry - 60, 70)
        elif g == "raspberry": berry(d, rx - 140, ry - 60, 60, (210, 40, 80))
        elif g == "cucumber": cucumber(d, rx - 70, ry - 50, 120)
        elif g == "jalapeno": jalapeno(d, rx - 80, ry - 50, 90)
        elif g == "watermelon": watermelon(d, rx - 40, ry + 40, 230)
        elif g == "passion": passion(d, cx + 40, top - 10, 120)
        elif g == "pear": pear(d, rx - 60, ry - 100, 80)
        elif g == "ginger": ginger(d, rx - 60, ry - 50, 70)
        elif g == "cinnamon": cinnamon(d, rx - 160, ry - 160, 420)
        elif g == "pomegranate": pomegranate(d, rx - 80, ry - 40, 100)
        elif g == "apple": apple(d, rx - 60, ry - 20, 140)
        elif g == "peach": peach(d, rx - 60, ry - 70, 110)
        elif g == "plane": plane(d, rx - 40, ry - 220, 170)
        elif g == "herb": herb(d, cx - 160, top + 40, 380)
        elif g == "juniper": juniper(d, rx - 200, ry - 60, 36)
        elif g == "sugar": sugar_cube(d, A["inside"][0] - 30, A["inside"][1] + 480, 150)
        elif g == "chili": chili(d, rx - 60, ry - 40, 80)


# ---------------- page ----------------
BG = {"bordo": BORDO, "komur": KOMUR, "cream": (240, 230, 212)}


def grain(img, seed, amt=7):
    rr = random.Random(seed)
    n = Image.effect_noise((img.width // 2, img.height // 2), 18).resize(img.size).convert("L")
    return Image.blend(img, Image.merge("RGB", [n, n, n]), 0.035)


def page(n_label, name, kind, liq, gar, o, theme, disc_col, num_col, seed, sub=None, gutter="right"):
    bg = BG[theme]
    img = Image.new("RGB", (PW, PH), bg)
    img = grain(img, seed)
    d = ImageDraw.Draw(img)
    text_col = CREAM if theme != "cream" else INK
    # safe area: bleed 35 + 12mm (142px) outside; inner (gutter) side +5mm more
    sx0 = BLEED + 142 + (0 if gutter == "right" else 60)
    sx1 = PW - BLEED - 142 - (60 if gutter == "right" else 0)
    # big disc bleeding off outer edge
    dcx = sx0 + 760 if gutter == "right" else sx1 - 760
    dcy = 1230; R = 700
    d.ellipse((dcx - R, dcy - R, dcx + R, dcy + R), fill=disc_col)
    # glass layer
    L = Image.new("RGBA", (1400, 1700), (0, 0, 0, 0))
    A = draw_glass(L, kind, liq, o)
    garnish(L, A, gar)
    k = 1.0
    bb = L.getbbox(); L = L.crop(bb)
    k = min(1.25, 1150 / L.width, 1500 / L.height)
    L = L.resize((int(L.width * k), int(L.height * k)), Image.LANCZOS)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (0, 0), L)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    gx = int((sx0 + sx1) / 2 - L.width / 2); gy = int(dcy + 60 - L.height / 2)
    img.paste(sh, (gx + 26, gy + 34), sh)
    img.paste(L, (gx, gy), L)
    d = ImageDraw.Draw(img)
    # number top
    fn = F(BEBAS, 300)
    d.text((sx0, BLEED + 110), n_label, font=fn, fill=num_col)
    # name bottom
    fname = F(BEBAS, 190)
    nm = name.upper().replace("İ", "İ")
    lines = [nm]
    while d.textlength(nm, font=fname) > sx1 - sx0 and fname.size > 150: fname = F(BEBAS, fname.size - 8)
    if d.textlength(nm, font=fname) > sx1 - sx0:
        w = nm.split(); best = None
        for i in range(1, len(w)):
            a, b = " ".join(w[:i]), " ".join(w[i:]); m = max(d.textlength(a, font=fname), d.textlength(b, font=fname))
            if best is None or m < best[0]: best = (m, [a, b])
        lines = best[1]
        while max(d.textlength(x, font=fname) for x in lines) > sx1 - sx0: fname = F(BEBAS, fname.size - 6)
    y = PH - BLEED - 150 - fname.size * len(lines) * .92
    for ln in lines:
        d.text((sx0, y), ln, font=fname, fill=text_col); y += fname.size * .92
    if sub:
        d.text((sx0, PH - BLEED - 140), sub, font=F(BRUSH, 70), fill=num_col)
    return img
