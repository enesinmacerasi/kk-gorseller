"""Reels 68 (25 Aralık 21:00, Kalabalığa Kokteyl): 'FRANSIZLAR BEYAZ ŞARABA FRENK ÜZÜMÜ LİKÖRÜ KATAR!' ('X ülkesi Y katar' kalıbı; Kir)
Kaynak: en.wikipedia.org/wiki/Kir_(cocktail) (eski adı blanc-cassis; Dijon belediye başkanı Félix Kir, ziyaretçi heyetlere resepsiyonlarda
ikram ederek bölgenin iki ürününü tanıttı; aslı Bourgogne Aligoté; likör kadehin dibine, üstüne şarap; buzsuz, soğuk; Fransa'da mûre/
framboise/pêche seçenekleri; Kir royal köpüklüyle), diffordsguide.com/encyclopedia/460 (resmi davetlerde bölge ürünlerini tanıtma; Aligoté
hafif ve asitli; iyice soğutulmuş şarap ve kadeh; Kir Impérial ahududu likörü; köpüklüyle Kir Royale), saveur.com/article/wine-and-drink/kir
(soğuk sek beyaz şarap; kir royale için şampanya). Ölçü YOK, marka YOK. Ses r68 (atempo 1.208)."""
from reel_base import *
from bold import art_bottle
from reel_party import wglass
from reel_bar import flute
from reel_glass import ice
from kk4 import art_invite
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel68.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (60, 20, 56); DISC = (88, 34, 80); ACC = (255, 206, 110); CAS = (90, 10, 50); KIR = (214, 70, 110); WHITE_W = (244, 226, 150)
WB = down(art_bottle(WHITE_W, glass=(80, 120, 70), label="BEYAZ ŞARAP", cap=(200, 170, 90), h=470))
CB = down(art_bottle(CAS, glass=(120, 60, 100), label="FRENK ÜZÜMÜ", cap=(70, 20, 60), h=400, round_=True))
BB = down(art_bottle((60, 20, 50), glass=(90, 50, 90), label="BÖĞÜRTLEN", cap=(40, 10, 40), h=380, round_=True))
RB = down(art_bottle((200, 30, 70), glass=(200, 120, 150), label="AHUDUDU", cap=(170, 20, 60), h=380, round_=True))
INV = down(art_invite("DİJON BELEDİYESİ", "RESMİ DAVET", "FÉLIX KİR")).resize((920, 814))


def currants(s=1.0):
    L = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((80, 10, 80, 140), fill=(80, 120, 50), width=5)
    for k in range(7): y = 30 + k * 17; x = 80 + (18 if k % 2 else -18); d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(40, 10, 50)); d.ellipse((x - 8, y - 9, x - 2, y - 3), fill=(150, 110, 170))
    return L.resize((int(160 * s), int(160 * s)), Image.LANCZOS)


CUR = currants(.8); FL = floaters(68, 16, .45, .8)
SC = load_sc([(0, 2.86), (2.86, 5.2), (5.2, 7.3), (7.3, 9.23), (9.23, 27.83), (27.83, 35.75)])


def lerp(a, b, u): return tuple(int(x + (y - x) * max(0, min(1, u))) for x, y in zip(a, b))


def kir(level, t, scale=1.3, col=KIR, frost=False):
    G = wglass(level, t, scale, col=col)
    if frost:
        d = ImageDraw.Draw(G); rr = random.Random(8)
        for _ in range(30): x, y = rr.uniform(G.width * .25, G.width * .75), rr.uniform(G.height * .1, G.height * .55); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 170))
    return G


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [CUR]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(kir(.65, t, 1.5), 2 * math.sin(t * 2.5)), PX, 1230 + bob)
        paste_c(img, rot(WB, 14 + 6 * math.sin(t * 3)), PX - 380, 1150 - bob); paste_c(img, rot(CB, -14 - 6 * math.sin(t * 3)), PX + 380, 1180 + bob)
        title(img, "FRANSIZLAR BEYAZ ŞARABA", size=130); hook_box(img, 340, "FRENK ÜZÜMÜ LİKÖRÜ!", t, size=150)
        if t > 1.5: pop(img, 1800, "ADI: KİR", B(110), INK, t, 1.5, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KADEHİN DİBİNE BİRAZ", "FRENK ÜZÜMÜ LİKÖRÜ.", ACC, -1, 150); u = ease((lt - .3) / 1.2)
        paste_c(img, kir(.14 * u, t, 1.6, CAS), PX, 1320)
        bottle_pour(img, CB, (PX + 20, 860), lt, t_in=0, t_tilt=.15, t_back=1.4, t_out=1.8, stream=((PX, 1180), CAS))
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE SOĞUK, SEK", "BEYAZ ŞARAP DOLDUR.", ACC, 1, 160); u = ease((lt - .2) / 1.4)
        paste_c(img, kir(.14 + .51 * u, t, 1.6, lerp(CAS, KIR, u)), PX, 1320)
        bottle_pour(img, WB, (PX + 20, 840), lt, t_in=0, t_tilt=.15, t_back=1.6, t_out=1.95, stream=((PX, 1150), WHITE_W))
    elif sc == 3:
        steps(img, lt, "3. BUZ ATMA,", "SOĞUK SERVİS ET.", ACC, -1, 200)
        paste_c(img, kir(.65, t, 1.6, frost=True), PX, 1320 + bob * .4)
        if lt > .5: pop(img, 1800, "BUZSUZ, BUZ GİBİ", B(110), INK, lt, .5, box=CREAM)
    elif sc == 4:
        if lt < 1.0:
            pop(img, 700, "ADI:", B(160), CREAM, lt, 0); pop(img, 960, "KİR", B(320), ACC, lt, .15, rot=-3)
            paste_c(img, kir(.65, t, 1.0), PX, 1500 + bob)
            return punch(img, lt)
        if lt < 4.6:
            slide(img, 170, "DİJON BELEDİYE BAŞKANI", B(130), CREAM, lt, 1.0, -1); pop(img, 425, "FÉLIX KİR", B(170), ACC, lt, 1.3, rot=-2, pulse=.02)
            paste_c(img, rot(INV, 3 * math.sin(t * 2)), PX, 1150 + bob)
            return punch(img, lt)
        if lt < 8.24:
            slide(img, 170, "RESMİ DAVETLERDE", B(150), CREAM, lt, 4.6, -1); pop(img, 425, "MİSAFİRLERE İKRAM EDERDİ", B(104), ACC, lt, 4.9, rot=-2, pulse=.02)
            d = ImageDraw.Draw(img); d.ellipse((PX - 460, 1250, PX + 460, 1400), fill=(200, 200, 210)); d.ellipse((PX - 430, 1262, PX + 430, 1380), fill=(226, 226, 234))
            for i in range(5):
                k = ease((lt - 5.0 - i * .2) / .4); paste_c(img, kir(.65, t + i, .62), PX - 340 + i * 170, 1180 + 30 * (1 - k) + 4 * math.sin(t * 4 + i))
            if lt > 6.4: pop(img, 1640, "BÖLGENİN ŞARABINI VE", B(84), INK, lt, 6.4, box=CREAM)
            if lt > 6.6: pop(img, 1760, "LİKÖRÜNÜ TANITIRDI", B(84), INK, lt, 6.6, box=CREAM)
            return punch(img, lt)
        if lt < 11.63:
            slide(img, 170, "FRENK ÜZÜMÜ YOKSA", B(150), CREAM, lt, 8.24, -1); pop(img, 425, "BÖĞÜRTLEN YA DA AHUDUDU", B(110), ACC, lt, 8.5, rot=-2, pulse=.02)
            paste_c(img, rot(BB, 8 * math.sin(t * 3)), PX - 230, 1150 + bob); paste_c(img, rot(RB, -8 * math.sin(t * 3)), PX + 230, 1150 - bob)
            if lt > 9.2: pop(img, 1720, "LİKÖRÜ DE OLUR", B(100), INK, lt, 9.2, box=CREAM)
            return punch(img, lt)
        if lt < 14.85:
            slide(img, 170, "KÖPÜKLÜ ŞARAPLA", B(160), CREAM, lt, 11.63, -1); pop(img, 425, "ADI: KİR ROYALE", B(150), ACC, lt, 11.9, rot=-2, pulse=.02)
            paste_c(img, flute(.8, t, 1.6, KIR, foam=.6), PX, 1200 + bob)
            d = ImageDraw.Draw(img); rr = random.Random(int(t * 12))
            for _ in range(10): x = PX + rr.uniform(-60, 60); y = 900 + rr.uniform(0, 400); d.ellipse((x - 5, y - 5, x + 5, y + 5), outline=(255, 240, 220), width=2)
            return punch(img, lt)
        slide(img, 170, "KALABALIKTA LİKÖRÜ", B(140), CREAM, lt, 14.85, -1); pop(img, 425, "KADEHLERE ÖNCEDEN KOY", B(120), ACC, lt, 15.1, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1420, RW - 40, 1480), 20, fill=(120, 76, 40))
        fill = ease((lt - 16.3) / 1.4)
        for i in range(5):
            k = ease((lt - 15.2 - i * .2) / .4); lv = .14 + .51 * max(0, min(1, fill * 5 - i))
            paste_c(img, kir(lv, t + i, .6, lerp(CAS, KIR, (lv - .14) / .51)), 130 + i * 205, 1250 + 40 * (1 - k) + 4 * math.sin(t * 5 + i))
        if lt > 16.3: pop(img, 1720, "ŞARAP MİSAFİR GELİNCE", B(90), INK, lt, 16.3, box=CREAM)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, kir(.65, t, .45))
    return punch(img, lt)


go(frame, SC, "reel68_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.5, .3, .5), ("dokme", 1, .3, 1.2, .5), ("dokme", 2, .2, 1.5, .5),
   ("kadeh", 3, .3, .3, .4), ("pop", 4, .15, .3, .5), ("kadeh", 4, 5.0, .3, .4), ("kadeh", 4, 5.4, .3, .4), ("plop", 4, 11.9, .3, .5),
   ("kopuk_dokme", 4, 12.0, 1.5, .35), ("dokme", 4, 16.3, 1.4, .4), ("serefe", 4, 17.8, .8, .4)], "muzik_yilbasi")
