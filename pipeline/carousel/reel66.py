"""Reels 66 (25 Aralık 15:30, e-kitaplar %20): 'VOTKAYI DONDURUCUDA SAKLA! DONMAZ, DAHA YUMUŞAK İÇİLİR.'
Kaynak: vinepair.com/articles/freeze-vodka-not-whiskey-explainer (%40 votka ev dondurucusunda donmaz; 'softer, more viscous mouthfeel',
shot'lar daha yumuşak; viskide soğuk aroma ve tadı köreltir), thekitchn.com/why-doesnt-alcohol-freeze-weve-got-chemistry-217962 (ev
dondurucusu -23/-18 °C, votka donmaz, biraz koyulaşır; bira ve şarap donar, kapalı şişe patlayabilir). Ölçü YOK, marka YOK. Ses r66 (atempo 1.02)."""
from reel_base import *
from bold import art_bottle
from reel_party import freezer, pint, wglass
from reel_bar import xmark, check
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel66.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (16, 44, 74); DISC = (30, 70, 108); ACC = (140, 220, 255); GOLD = (255, 214, 100)
VOD = (232, 240, 246)
VB = down(art_bottle(VOD, glass=(214, 228, 238), label="VOTKA", cap=(190, 30, 40), h=470))
WB = down(art_bottle((206, 126, 44), glass=(190, 140, 80), label="VİSKİ", cap=(60, 40, 30), h=420))


def flake(s=60):
    L = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for a in range(3):
        an = a * math.pi / 3; d.line((s - s * .9 * math.cos(an), s - s * .9 * math.sin(an), s + s * .9 * math.cos(an), s + s * .9 * math.sin(an)), fill=(236, 248, 255), width=7)
    return L


FLK = flake(); FL = floaters(66, 18, .45, .8)
SC = load_sc([(0, 3.74), (3.74, 6.78), (6.78, 8.95), (8.95, 12.05), (12.05, 26.62), (26.62, 34.76)])


def shot(level, t, col=(232, 240, 246), scale=1.0):
    """küçük, kalın dipli bardak (caballito)"""
    L = Image.new("RGBA", (260, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0, x1, top, bot = 30, 230, 40, 370
    d.polygon([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        y = bot - 50 - 250 * level; w = 3 * math.sin(t * 7); k = (y - top) / (bot - top) * 30
        d.polygon([(x0 + k + 7, y + w), (x0 + 32, bot - 48), (x1 - 32, bot - 48), (x1 - k - 7, y - w)], fill=col); d.line([(x0 + k + 10, y + w), (x1 - k - 10, y - w)], fill=tuple(min(255, c + 40) for c in col), width=7)
    d.polygon([(x0 + 26, bot - 46), (x0 + 30, bot), (x1 - 30, bot), (x1 - 26, bot - 46)], fill=(240, 232, 216))
    d.line([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=CREAM, width=9); d.ellipse((x0, top - 13, x1, top + 13), outline=CREAM, width=7); d.line((x0 + 34, top + 34, x0 + 50, bot - 90), fill=(255, 255, 255, 160), width=9)
    return L.resize((int(260 * scale), int(400 * scale)), Image.LANCZOS)


def frost_bottle(B_, k):
    """şişeye buğu: k 0..1"""
    if k <= 0: return B_
    L = B_.copy(); a = L.split()[3]; w = Image.new("RGBA", L.size, (240, 250, 255, 0)); w.putalpha(a.point(lambda v: int(v * .45 * k)))
    L.alpha_composite(w); d = ImageDraw.Draw(L); rr = random.Random(5)
    for _ in range(int(40 * k)):
        x, y = rr.uniform(L.width * .25, L.width * .75), rr.uniform(L.height * .4, L.height * .95)
        if a.getpixel((int(x), int(y))) > 0: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 200))
    return L


def thick_pour(img, x, y0, y1, lt, t):
    """yağ gibi, kalın ve yavaş akan votka"""
    d = ImageDraw.Draw(img); w = 26 + 4 * math.sin(t * 6)
    d.rounded_rectangle((x - w / 2, y0, x + w / 2, y1), 14, fill=VOD + (235,)); d.line((x - 4, y0, x - 4, y1), fill=(255, 255, 255), width=5)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [FLK]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, freezer(t, 1.25, (VB,), 1.0), PX, 1240 + bob * .4)
        paste_c(img, rot(frost_bottle(VB, 1), 8 * math.sin(t * 2.4)), PX + 330, 1050 - bob)
        title(img, "VOTKAYI DONDURUCUDA", size=150); hook_box(img, 340, "SAKLA!", t, size=220)
        if t > 1.7: pop(img, 1790, "DONMAZ, DAHA YUMUŞAK İÇİLİR", B(84), INK, t, 1.7, box=GOLD)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ŞİŞEYİ", "DONDURUCUYA KOY.", GOLD, -1, 180); k = ease((lt - .2) / 1.0)
        paste_c(img, freezer(t, 1.4, (VB,) if lt > 1.2 else (), 1.0), PX, 1330)
        if lt < 1.2: paste_c(img, rot(VB, 90 * k), PX, 700 + 520 * k)
        if lt > 1.5: pop(img, 1790, "BİRKAÇ SAAT BEKLESİN", B(96), INK, lt, 1.5, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. DONMAZ, SADECE", "BİRAZ KOYULAŞIR.", GOLD, 1, 180); k = ease(lt / 1.2)
        paste_c(img, rot(frost_bottle(VB, k), 6 * math.sin(t * 2)), PX - 230, 1220 + bob)
        d = ImageDraw.Draw(img); x0 = PX + 250; d.rounded_rectangle((x0 - 30, 800, x0 + 30, 1420), 30, fill=CREAM)
        h = 520 * (1 - .75 * k); d.rounded_rectangle((x0 - 14, 1380 - h, x0 + 14, 1400), 14, fill=(90, 170, 240)); d.ellipse((x0 - 52, 1370, x0 + 52, 1474), fill=(90, 170, 240))
        check(d, PX - 230, 1620, 60); label(img, PX + 250, 1520, "DONMAZ", 64)
    elif sc == 3:
        steps(img, lt, "3. BUZ ATMADAN", "KÜÇÜK KADEHE DÖK.", GOLD, -1, 170); u = ease((lt - .4) / 1.6)
        paste_c(img, shot(.8 * u, t, VOD, 1.15), PX, 1420)
        bottle_pour(img, frost_bottle(VB, 1), (PX + 30, 820), lt, t_in=0, t_tilt=.2, t_back=2.0, t_out=2.4, stream=((PX, 1250), VOD), width=24)
        if lt > 2.3: pop(img, 1800, "YUDUM YUDUM İÇ", B(110), INK, lt, 2.3, box=CREAM)
    elif sc == 4:
        if lt < 3.4:
            slide(img, 170, "VOTKANIN ALKOLÜ", B(160), CREAM, lt, 0, -1); pop(img, 425, "EV DONDURUCUSUNDA DONMAZ", B(104), GOLD, lt, .3, rot=-2, pulse=.02)
            paste_c(img, freezer(t, 1.35, (VB, VB), 1.0), PX, 1200 + bob * .4)
            return punch(img, lt)
        if lt < 6.3:
            slide(img, 170, "SOĞUYUNCA KOYULAŞIR", B(140), CREAM, lt, 3.4, -1); pop(img, 425, "DAHA YUMUŞAK İÇİLİR", B(130), GOLD, lt, 3.7, rot=-2, pulse=.02)
            paste_c(img, rot(frost_bottle(VB, 1), -100), PX + 120, 860); thick_pour(img, PX - 60, 980, 1330, lt, t)
            paste_c(img, shot(.75, t, VOD, 1.05), PX - 60, 1440)
            return punch(img, lt)
        if lt < 10.7:
            slide(img, 170, "BİRA VE ŞARAPLA", B(160), CREAM, lt, 6.3, -1); pop(img, 425, "BUNU YAPMA!", B(170), (255, 120, 100), lt, 6.6, rot=-2, pulse=.02)
            sh = 0 if lt < 8.6 else 10 * math.sin(t * 40)
            paste_c(img, rot(pint(.8, .8, t, 1.0), sh), PX - 230, 1180 + bob); paste_c(img, rot(wglass(.6, t, 1.0), -sh), PX + 230, 1180 - bob)
            d = ImageDraw.Draw(img); xmark(d, PX - 230, 1520, 60); xmark(d, PX + 230, 1520, 60)
            if lt > 8.4: pop(img, 1720, "DONAR, ŞİŞE PATLAYABİLİR", B(84), INK, lt, 8.4, box=CREAM)
            return punch(img, lt)
        slide(img, 170, "VİSKİYİ DE", B(170), CREAM, lt, 10.7, -1); pop(img, 425, "DONDURUCUYA KOYMA", B(130), GOLD, lt, 11.0, rot=-2, pulse=.02)
        paste_c(img, rot(WB, 6 * math.sin(t * 2)), PX, 1150 + bob); d = ImageDraw.Draw(img); xmark(d, PX + 240, 900, 70)
        if lt > 11.6: pop(img, 1720, "SOĞUK, AROMASINI KAPATIR", B(84), INK, lt, 11.6, box=CREAM)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, shot(.75, t, VOD, .6))
    return punch(img, lt)


go(frame, SC, "reel66_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.7, .3, .5), ("kapak", 1, 1.1, .3, .5), ("buz", 2, .3, .3, .3),
   ("dokme", 3, .4, 1.6, .5), ("kadeh", 3, 2.3, .3, .4), ("kapak", 4, .2, .3, .4), ("dokme", 4, 3.6, 1.2, .4), ("pop", 4, 8.6, .3, .6),
   ("kadeh", 4, 10.9, .3, .4)], "muzik_kis")
