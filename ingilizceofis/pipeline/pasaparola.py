"""İngilizceofis PASAPAROLA formatı (Enes, 14 Aralık: "her harften bir kelime, pasaparola animasyonu").
Ortada harf çemberi (A-Z): sıradaki harf sarı ve büyür, bilinen yeşile döner. Ortadaki panelde "A İLE BAŞLAR" (X/Z gibi
harflerde "İÇİNDE X VAR"), Türkçe ipucu ve kelimenin harf sayısı kadar kutu; geri sayım halkası boyunca izleyici tahmin eder,
sonra hoca İngilizcesini söyler, harfler kutulara dolar. Seviye rozeti (A1/A2/B1/B2) üstte.
icerik.json: harfler=[{harf,kelime,tr,icinde}], satirlar = [giriş, 26 kelime ("Accident."), kapanış]; ses.py uret ile TEK istek.
Kullanım: python3 pasaparola.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=1,6,30 önizleme)"""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import tahta as T
from tahta import KX, W, H, FPS, F, ease

THINK = float(os.environ.get("THINK", 3.0))   # ipucu ile cevap arası (izleyici tahmini)
HOLD = 0.25                                    # cevaptan sonra bir sonraki harfe geçiş
CX, CY, RING, RC = 540, 900, 405, 44
BLUE, YEL, GRNC, NAVY = (37, 99, 235), (250, 204, 21), (34, 197, 94), (14, 22, 52)
CREAM = (246, 234, 214); SFX = T.SFX


def chunks(src):
    r = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-38dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    out, cur = [], 0.0
    for a, b in zip(st, en):
        if a > cur + 0.05: out.append((cur, a))
        cur = b
    total = T.dur(src)
    if total > cur + 0.05: out.append((cur, total))
    return out


def timeline(folder, n):
    ch = chunks(os.path.join(folder, "ses.mp3"))
    n_intro = len(ch) - n - 2
    assert n_intro >= 1, (len(ch), n)
    place = []  # (kaynak, kaynak_a, kaynak_b, hedef_t); kaynak 0 = ses.mp3, 1 = ses_giris.mp3
    t = 0.0
    gp = os.path.join(folder, "ses_giris.mp3")
    if os.path.exists(gp):  # Enes 14 Ara: giriş sadece "İngilizce pasaparola" (ayrı kısa kayıt)
        gch = chunks(gp); a, b = gch[0][0], gch[-1][1]
        place.append((1, a, b, 0.0)); t = b - a
    else:
        for a, b in ch[:n_intro]:
            if place: t += min(0.25, a - prev_b)
            place.append((0, a, b, t)); t += b - a; prev_b = b
    letters = []
    t += 0.35
    for i in range(n):
        a, b = ch[n_intro + i]; T0 = t; TA = T0 + THINK
        place.append((0, a, b, TA)); letters.append((T0, TA, TA + (b - a)))
        t = TA + (b - a) + HOLD
    outro_t = t + 0.1; t = outro_t
    for a, b in ch[n_intro + n:]:
        place.append((0, a, b, t)); t += (b - a) + 0.15
    return place, letters, outro_t, t + 0.9


def build_audio(folder, place, total):
    src = os.path.join(folder, "ses.mp3"); out = os.path.join(folder, "ses_pasaparola.wav")
    gp = os.path.join(folder, "ses_giris.mp3"); srcs = [src] + ([gp] if os.path.exists(gp) else [])
    cnt = [sum(1 for p in place if p[0] == j) for j in range(len(srcs))]
    flt, lab, it = [], [], [iter(range(10 ** 6)) for _ in srcs]
    for j in range(len(srcs)):
        flt.append(f"[{j}:a]asplit={cnt[j]}" + "".join(f"[x{j}_{q}]" for q in range(cnt[j])))
    for k, (j, a, b, tt) in enumerate(place):
        d = int(tt * 1000); q = next(it[j])
        flt.append(f"[x{j}_{q}]atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.04):.3f}:d=0.04,adelay={d}|{d}[p{k}]")
        lab.append(f"[p{k}]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{total:.3f}[a]")
    ins = sum([["-i", x] for x in srcs], [])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "[a]", "-ac", "1", "-ar", "44100", out], check=True)
    return out


def backdrop():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt((x - CX) ** 2 + ((y - CY) * 0.8) ** 2) / 1100
    base = np.array(NAVY, np.float32); glow = np.array((40, 70, 150), np.float32)
    k = np.clip(1 - r, 0, 1)[..., None] ** 1.6
    A = base * (1 - k) + glow * k
    img = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("RGBA")
    return img


def rays(t):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for j in range(14):
        ang = t * 0.25 + j * (2 * math.pi / 14)
        p = [(CX, CY), (CX + 1600 * math.cos(ang - 0.07), CY + 1600 * math.sin(ang - 0.07)), (CX + 1600 * math.cos(ang + 0.07), CY + 1600 * math.sin(ang + 0.07))]
        d.polygon(p, fill=(255, 255, 255, 10))
    return L


def circle_letter(img, x, y, r, ch, fill, txtcol=(255, 255, 255), ring=None):
    d = ImageDraw.Draw(img)
    if ring: d.ellipse((x - r - 7, y - r - 7, x + r + 7, y + r + 7), fill=ring)
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=(255, 255, 255), width=4)
    f = KX.B(int(r * 1.3)); w = d.textlength(ch, font=f)
    d.text((x - w / 2, y - r * 0.68), ch, font=f, fill=txtcol)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    HF = c["harfler"]; n = len(HF)
    place, LET, OUT_T, TT = timeline(folder, n)
    audio_p = build_audio(folder, place, TT)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    BG = backdrop()
    fClue = lambda s: KX.B(s); fSmall = F(T.FIRA_B, 36)
    fr = "/tmp/pasaparola_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(N)
    for i in idxs:
        t = i / FPS; img = BG.copy(); img.alpha_composite(rays(t)); d = ImageDraw.Draw(img)
        cur = max([j for j, (t0, ta, tb) in enumerate(LET) if t >= t0] or [-1])
        # çember
        for j, h in enumerate(HF):
            ang = -math.pi / 2 + j * 2 * math.pi / n
            x, y = CX + RING * math.cos(ang), CY + RING * math.sin(ang)
            t0, ta, tb = LET[j]
            if j == cur and t < tb + 0.05:
                pr = 1 + 0.18 + 0.06 * math.sin(t * 10)
                circle_letter(img, x, y, RC * pr, h["harf"], YEL, (30, 30, 30), ring=(255, 255, 255, 90))
            elif t >= tb:
                k = ease((t - tb) / 0.25); r = RC * (1 + 0.25 * (1 - k))
                circle_letter(img, x, y, r, h["harf"], GRNC)
            else:
                circle_letter(img, x, y, RC, h["harf"], BLUE)
        # orta panel
        PR = 300
        d.ellipse((CX - PR, CY - PR, CX + PR, CY + PR), fill=(10, 16, 40), outline=(90, 120, 200), width=5)
        if 0 <= cur and t < OUT_T:
            h = HF[cur]; t0, ta, tb = LET[cur]; lt = t - t0
            # geri sayım halkası
            if t < ta:
                frac = 1 - (t - t0) / (ta - t0)
                d.arc((CX - PR - 16, CY - PR - 16, CX + PR + 16, CY + PR + 16), -90, -90 + 360 * frac, fill=YEL, width=12)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); ka = ease(lt / 0.25)
            top = (f"İÇİNDE {h['harf']} VAR" if h.get("icinde") else f"{h['harf']} İLE BAŞLAR")
            ft = KX.B(64); ld.text((CX - ld.textlength(top, font=ft) / 2, CY - 205 - (1 - ka) * 20), top, font=ft, fill=YEL + (int(255 * ka),))
            clue = h["tr"].replace("i", "İ").upper(); fs = 112
            while KX.B(fs).getlength(clue) > 500 and fs > 50: fs -= 4
            fc = KX.B(fs); ld.text((CX - ld.textlength(clue, font=fc) / 2, CY - 120 + (1 - ka) * 20), clue, font=fc, fill=CREAM + (int(255 * ka),))
            # harf kutuları
            word = h["kelime"].upper(); L = len(word); bw = min(52, 470 // L); gap = 6
            x0 = CX - (L * bw + (L - 1) * gap) / 2; yb = CY + 50
            fl = KX.B(int(bw * 1.2))
            for q in range(L):
                bx = x0 + q * (bw + gap)
                if word[q] == "-":   # tire kutusuz, baştan görünür (X-RAY)
                    ld.rounded_rectangle((bx + bw * .2, yb + bw * .6, bx + bw * .8, yb + bw * .75), 3, fill=(255, 255, 255, 255)); continue
                rv = (t - ta) / max(0.3, tb - ta) * L - q if t >= ta else -1
                fill = (34, 197, 94, 255) if rv >= 0 else (30, 40, 80, 255)
                ld.rounded_rectangle((bx, yb, bx + bw, yb + bw * 1.35), 8, fill=fill, outline=(255, 255, 255, 200), width=3)
                if rv >= 0:
                    s = min(1, rv * 2 + 0.3); ff = KX.B(max(8, int(bw * 1.2 * s)))
                    ld.text((bx + bw / 2 - ld.textlength(word[q], font=ff) / 2, yb + bw * 0.675 - ff.size * 0.48), word[q], font=ff, fill=(255, 255, 255, 255))
            # cevap kelimesi büyük
            if t >= tb - 0.05:
                kk = ease((t - tb + 0.05) / 0.25); cap = h["kelime"].upper()
                fw = 120
                while KX.B(fw).getlength(cap) > 520: fw -= 4
                fa = KX.B(int(fw * (0.6 + 0.4 * kk)))
                ld.text((CX - ld.textlength(cap, font=fa) / 2, CY + 150), cap, font=fa, fill=(255, 255, 255, int(255 * kk)))
            img.alpha_composite(lay); d = ImageDraw.Draw(img)
            prog = f"{cur + 1}/{n}" if t < tb - 0.05 else ""; d.text((CX - d.textlength(prog, font=fSmall) / 2, CY + PR - 70), prog, font=fSmall, fill=(160, 175, 220))
        else:
            g = "A'DAN Z'YE" if cur < 0 else f"{n} KELİME"; f = KX.B(110); d.text((CX - d.textlength(g, font=f) / 2, CY - 70), g, font=f, fill=CREAM)
        # başlık + seviye
        if t < 3.0:
            KX.slide(img, 40, f"SEVİYE {c['seviye']}", KX.B(118), KX.CREAM, t, 0, 1)
            KX.hook_box(img, 175, c["kanca_ekran"], t, size=104, shake=(0.5, 0.8))
            if c.get("rozet"): KX.rozet(img, 330, c["rozet"], t)
        else:
            KX.slide(img, 60, c["seri"], KX.B(110), KX.CREAM, t - 3.0, 0, -1)
            lb = f"SEVİYE {c['seviye']}"; fb = KX.B(58); w = d.textlength(lb, font=fb)
            d.rounded_rectangle((CX - w / 2 - 26, 190, CX + w / 2 + 26, 268), 20, fill=YEL); d.text((CX - w / 2, 198), lb, font=fb, fill=(25, 25, 25))
        if t >= OUT_T:
            lo = t - OUT_T
            KX.hook_box(img, 1370, "KAÇINI BİLDİN?", lo + 1.0, size=120, shake=(1.1, 1.4))
            KX.slide(img, 1570, "KAYDET, SONRA TEKRAR ET", KX.B(70), KX.CREAM, lo, .25, 1)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", [round(x, 2) for x in (LET[0][0], OUT_T, TT)]); return
    vid = "/tmp/pasaparola_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    sfx = []
    for (t0, ta, tb) in LET:
        sfx += [(t0 + s_, "tick.mp3", .26) for s_ in range(int(THINK))] + [(ta - 0.05, "marker.mp3", .30)]
    ins = ["-i", vid, "-i", audio_p]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for (tt, f, vol) in sfx:
        ins += ["-i", SFX + f]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]atrim=0:0.6,adelay={dd}|{dd},volume={vol}[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]aloop=loop=-1:size=2e9,atrim=0:{TT},asetpts=N/SR/TB,volume=0.26,afade=t=out:st={TT - 1.0}:d=1.0[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{TT},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    print("ok", out, round(TT, 2), "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
