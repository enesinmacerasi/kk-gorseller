"""Reels 75 (27 Aralık 18:30, e-kitaplar %20, barmen notu): 'CİNE BAL VE LİMON KAT! ADI BEE'S KNEES.'
Kaynak: en.wikipedia.org/wiki/Bee%27s_knees (cin, limon, bal; 'The honey may be diluted ... with warm water to thin the consistency';
çalkalanır, buzsuz soğuk servis; adı içki yasağı dönemi argosunda 'en iyisi'), punchdrink.com/recipes/bees-knees (bal şurubu: bal + sıcak su;
buzla çalkala, soğuk kadehe süz; 'questionable bootlegged spirits needed masking'), vinepair.com/cocktail-recipe/the-bees-knees-recipe
(Volstead Yasası sonrası 'bathtub gin' tadını kapatmak için tatlandırıcı ve güçlü tatlar). Ölçü YOK, marka YOK. Ses r75 (atempo 1.15)."""
from reel_base import *
from bold import art_bottle
from reel_bar import coupe, jar
from reel_party import squeeze_scene, LEMON, half
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel75.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (44, 36, 18); DISC = (78, 62, 26); ACC = (255, 196, 50)
GIN = (232, 240, 244); HONEY = (226, 150, 24); MIX = (240, 222, 140); SYR = (240, 184, 70)
CB = down(art_bottle(GIN, glass=(200, 226, 230), label="CİN", cap=(40, 90, 130), h=450))
KB = down(art_bottle((150, 150, 140), glass=(150, 140, 120), label="KAÇAK CİN", cap=(90, 60, 40), h=420))


def honey_jar(scale=1.0, level=.8):
    L = Image.new("RGBA", (300, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 80, 260, 340), 50, fill=(236, 244, 246, 70)); d.rounded_rectangle((50, 340 - 250 * level, 250, 330), 44, fill=HONEY)
    d.rounded_rectangle((40, 80, 260, 340), 50, outline=CREAM, width=8); d.rounded_rectangle((60, 30, 240, 90), 16, fill=(180, 110, 40))
    d.rounded_rectangle((70, 170, 230, 250), 14, fill=CREAM); f = B(56); w = d.textlength("BAL", font=f); d.text((150 - w / 2, 180), "BAL", font=f, fill=(120, 70, 20))
    d.line((62, 120, 66, 300), fill=(255, 255, 255, 140), width=9)
    return L.resize((int(300 * scale), int(360 * scale)), Image.LANCZOS)


def cup(level=.5, col=SYR, t=0.0, scale=1.0, steam=True, spoon=None):
    L = Image.new("RGBA", (420, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((60, 140, 300, 400), 30, fill=(236, 226, 206)); d.arc((260, 190, 380, 330), 270, 90, fill=(236, 226, 206), width=26)
    d.ellipse((72, 128, 288, 170), fill=col if level > .1 else (200, 190, 170))
    if steam:
        for k in range(3):
            x = 120 + k * 60; ph = t * 3 + k; d.line([(x + 14 * math.sin(ph + j * .6), 110 - j * 14) for j in range(6)], fill=(255, 255, 255, 170), width=8)
    if spoon is not None:
        x = 180 + 70 * math.cos(spoon); y = 150 + 12 * math.sin(spoon); d.line((x, y, x + 40, y - 170), fill=(210, 214, 220), width=14)
    return L.resize((int(420 * scale), int(440 * scale)), Image.LANCZOS)


def bee(s=1.0, t=0.0):
    L = Image.new("RGBA", (220, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(L); w = 20 * math.sin(t * 30)
    d.ellipse((70, 10 - w, 130, 80), fill=(230, 240, 250, 200)); d.ellipse((110, 10 + w, 170, 80), fill=(230, 240, 250, 200))
    d.ellipse((40, 60, 180, 150), fill=(250, 196, 30))
    for x in (80, 115, 150): d.rectangle((x, 62, x + 16, 148), fill=(40, 30, 20))
    d.ellipse((20, 80, 70, 130), fill=(40, 30, 20)); d.ellipse((34, 94, 46, 106), fill=CREAM)
    return L.resize((int(220 * s), int(180 * s)), Image.LANCZOS)


def blob(d, cx, cy, r, col=HONEY):
    d.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=col); d.ellipse((cx - r * .5, cy - r * .5, cx - r * .1, cy - r * .2), fill=(250, 200, 110))


HJ = honey_jar(1.0); BEEs = bee(.5); FL = floaters(75, 24, .55, .95)
SC = load_sc([(0, 3.19), (3.19, 7.28), (7.28, 12.1), (12.1, 13.7), (13.7, 27.5), (27.5, 35.0)])


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [BEEs, down(__import__('bold').art_wheel(*LEMON, r=80, seg=10, seed=4))]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(coupe(.8, MIX, t, 1.7, frost=True), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        paste_c(img, rot(CB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(HJ, -10 - 6 * math.sin(t * 3)), PX + 360, 1300 + bob)
        paste_c(img, bee(.8, t), PX + 120 + 80 * math.sin(t * 2), 900 + 40 * math.sin(t * 3))
        title(img, "CİNE", size=200); hook_box(img, 340, "BAL VE LİMON KAT!", t, size=170)
        if t > 1.6: pop(img, 1790, "ADI: BEE'S KNEES", B(110), INK, t, 1.6, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BALI BİRAZ SICAK SUYLA", "KARIŞTIR, ŞURUP YAP.", ACC, -1, 160)
        u = ease(lt / 2.0); paste_c(img, cup(.3 + .5 * u, SYR, t, 1.5, spoon=t * 9 if lt > 2.2 else None), PX, 1300 + bob * .5)
        bottle_pour(img, HJ, (PX + 10, 880), lt, t_in=0, t_tilt=.15, t_back=1.8, t_out=2.1, ang_max=135, stream=((PX - 10, 1130), HONEY), width=30)
        if lt > 2.4: label(img, PX, 1720, "AKIŞKAN BAL ŞURUBU", 80)
    elif sc == 2:
        steps(img, lt, "2. KAVANOZA CİN, LİMON,", "BAL ŞURUBU. BUZLA ÇALKALA!", ACC, 1, 150)
        if lt < 3.0:
            lv = .18 * ease((lt - .2) / .8) + .08 * ease((lt - 1.2) / .6) + .1 * ease((lt - 2.0) / .8)
            paste_c(img, jar(lv, MIX, 6 if lt > 2.6 else 0, False, t, 1.8), PX, 1300 + bob * .3)
            bottle_pour(img, CB, (PX + 20, 880), lt, t_in=0, t_tilt=.12, t_back=.9, t_out=1.1, stream=((PX, 1060), GIN))
            if 1.0 < lt < 2.0: squeeze_scene(img, lt - 1.0, PX, 700, LEMON, paste_c, target_y=1060)
            if lt > 1.9: bottle_pour(img, cup(.6, SYR, t, .7, steam=False), (PX + 20, 880), lt - 1.9, t_in=0, t_tilt=.1, t_back=.6, t_out=.75, ang_max=100, stream=((PX, 1060), SYR))
            for k, (nm, t0) in enumerate((("CİN", .2), ("LİMON", 1.1), ("BAL ŞURUBU", 2.0))):
                if lt > t0 and k == min(2, int((lt - .2) // .9)): label(img, PX, 1720, nm, 80)
        else:
            a = 28 * math.sin((lt - 3.0) * 18); paste_c(img, rot(jar(.38, MIX, 6, True, t, 1.8, lidcol=(200, 140, 40)), a), PX + 60 * math.sin((lt - 3) * 18), 1250 - 50 * abs(math.sin((lt - 3) * 18)))
            pop(img, 1760, "SERT ÇALKALA", B(100), INK, lt, 3.1, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. SOĞUK BİR", "KADEHE SÜZ.", ACC, -1, 210); u = ease((lt - .3) / 1.2)
        paste_c(img, coupe(.8 * u, MIX, t, 1.5, frost=True), PX - 120, 1340)
        a = 120 * ease(lt / .35); paste_c(img, rot(jar(.38 * (1 - u), MIX, 6, True, t, 1.3, lidcol=(200, 140, 40)), a), PX + 220, 880)
        if .35 < lt: ImageDraw.Draw(img).line([(PX + 30, 960), (PX - 70, 1050), (PX - 110, 1260)], fill=MIX, width=20, joint="curve")
    elif sc == 4:
        if lt < 2.44:
            slide(img, 170, "BARMEN NOTU:", B(150), CREAM, lt, 0, -1); pop(img, 425, "BALI DİREKT KOYMA!", B(150), ACC, lt, .4, rot=-2, pulse=.02)
            paste_c(img, rot(HJ, 6 * math.sin(t * 3)), PX - 220, 1200 + bob); paste_c(img, rot(jar(.4, GIN, 4, False, t, 1.3), -3 * math.sin(t * 3)), PX + 230, 1200 - bob)
            if lt > 1.0: xmark(ImageDraw.Draw(img), PX, 1200, 110 * ease((lt - 1.0) / .25))
            return punch(img, lt)
        if lt < 6.48:
            slide(img, 170, "BAL KOYUDUR, SOĞUKTA", B(130), CREAM, lt, 2.44, -1); pop(img, 425, "KARIŞMAZ, DİBE ÇÖKER", B(130), ACC, lt, 2.8, rot=-2, pulse=.02)
            J = jar(.45, GIN, 4, False, t, 1.8); paste_c(img, rot(J, 2 * math.sin(t * 2)), PX, 1250 + bob)
            k = ease((lt - 2.6) / 1.6); d = ImageDraw.Draw(img); blob(d, PX + 10 * math.sin(t * 2), 1000 + 440 * k + bob, 70 - 10 * k)
            if lt > 4.6: label(img, PX, 1720, "ŞURUP YAPARSAN KARIŞIR", 72)
            return punch(img, lt - 2.44)
        if lt < 11.28:
            slide(img, 170, "İÇKİ YASAĞI YILLARI", B(140), CREAM, lt, 6.48, -1); pop(img, 425, "KAÇAK CİNİN TADINI KAPATIR", B(108), ACC, lt, 6.8, rot=-2, pulse=.02)
            paste_c(img, rot(KB, 8 * math.sin(t * 2)), PX - 260, 1150 + bob); d = ImageDraw.Draw(img); d.text((PX - 30, 1060), "+", font=B(150), fill=ACC)
            paste_c(img, rot(HJ.resize((240, 288)), -6 * math.sin(t * 3)), PX + 200, 1050 - bob); paste_c(img, rot(half(LEMON, 80), t * 20), PX + 260, 1350 + bob)
            if lt > 8.0: label(img, PX, 1640, "AMERİKA, 1920'LER", 80)
            return punch(img, lt - 6.48)
        slide(img, 170, "BEE'S KNEES:", B(170), CREAM, lt, 11.28, -1); pop(img, 425, "O YILLARIN ARGOSUNDA 'EN İYİSİ'", B(96), ACC, lt, 11.6, rot=-2, pulse=.02)
        paste_c(img, rot(coupe(.8, MIX, t, 1.4, frost=True), 3 * math.sin(t * 3)), PX, 1250 + bob)
        for k in range(3): paste_c(img, bee(.6, t + k), PX - 300 + 300 * k + 40 * math.sin(t * 2 + k), 950 + 60 * math.sin(t * 3 + k * 2))
        return punch(img, lt - 11.28)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, coupe(.8, MIX, t, .42, frost=True))
    return punch(img, lt)


go(frame, SC, "reel75_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.6, .3, .5), ("dokme", 1, .4, 1.4, .5), ("kapak", 1, 2.3, .6, .3),
   ("dokme", 2, .3, .7, .6), ("dokme", 2, 2.0, .6, .5)] + [("buz", 2, 2.4 + k * .1, .2, .45) for k in range(3)] +
   [("calkalama", 2, 3.0, 1.8, .7), ("dokme", 3, .3, 1.2, .55), ("plop", 4, 2.8, .5, .45), ("kadeh", 4, 11.6, .3, .4), ("serefe", 4, 12.4, .8, .45)])
