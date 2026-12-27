"""PASAPAROLA – AYDINLIK KART standardı (kart.py). Ses/zamanlama pasaparola.py ile aynı (timeline + build_audio).
Kullanım: python3 kart_pasaparola.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=0.5,6,30 önizleme)"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw
import pasaparola as PP
import kart as K
from kart import W, H, F, BEBAS, FIRA_B, CARD, INK, WHITE

FPS = 30
CX, CY, RING, RC = 540, 905, 385, 32


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    HF = c["harfler"]; n = len(HF)
    place, LET, OUT_T, TT = PP.timeline(folder, n)
    audio_p = PP.build_audio(folder, place, TT); ENV = K.env_of(audio_p, FPS)
    S = K.Stil("pasaparola"); p = S.p
    t_exit = max(0.9, LET[0][0] - K.EXIT - 0.1); t_in = t_exit + K.EXIT * 0.6
    chip = f"SEVİYE {c['seviye']} · {n} HARF"
    fr = "/tmp/kart_pasaparola_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    for i in ([int(x * FPS) for x in only] if only else range(N)):
        t = i / FPS; img = S.bg(); S.brand(img)
        if S.giris(img, t, t_exit, c["kanca_ekran"], c.get("rozet"), min(1, ENV[min(i, len(ENV) - 1)] * 1.7)):
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        lt = t - t_in
        S.head(img, "PASAPAROLA", chip, lt); S.card(img, lt)
        if lt < 0.25:
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        d = ImageDraw.Draw(img)
        cur = max([j for j, (t0, ta, tb) in enumerate(LET) if t >= t0] or [-1])
        S.counter(d, f"{max(1, cur + 1)} / {n}")
        for j, h in enumerate(HF):
            a = -math.pi / 2 + j * 2 * math.pi / n; x, y = CX + RING * math.cos(a), CY + RING * math.sin(a)
            t0, ta, tb = LET[j]; r = RC
            if j == cur and t < tb + 0.05: col, tc = p["acc"], INK; r = RC + 10 + 3 * math.sin(t * 10)
            elif t >= tb: col, tc = p["ok"], WHITE; r = RC * (1 + 0.25 * (1 - K.ease((t - tb) / 0.25)))
            else: col, tc = p["main"], WHITE
            d.ellipse((x - r, y - r, x + r, y + r), fill=col)
            d.text((x, y), h["harf"], font=F(BEBAS, int(r * 1.2)), fill=tc, anchor="mm")
        if 0 <= cur and t < OUT_T:
            h = HF[cur]; t0, ta, tb = LET[cur]; ka = K.ease((t - t0) / 0.25)
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
            top = f"İÇİNDE {h['harf']} VAR" if h.get("icinde") else f"{h['harf']} İLE BAŞLAR"
            ld.text((CX, CY - 185 - (1 - ka) * 16), top, font=F(BEBAS, 54), fill=p["main"] + (int(255 * ka),), anchor="ma")
            clue = h["tr"].replace("i", "İ").upper(); fc = K.fit(clue, BEBAS, 116, 520, 50)
            ld.text((CX, CY - 110 + (1 - ka) * 16), clue, font=fc, fill=p["dark"] + (int(255 * ka),), anchor="ma")
            word = h["kelime"].upper(); Ln = len(word); bw = min(60, 500 // Ln); gap = 8
            x0 = CX - (Ln * bw + (Ln - 1) * gap) / 2; yb = CY + 40
            for q in range(Ln):
                bx = x0 + q * (bw + gap)
                if word[q] == "-":
                    ld.rounded_rectangle((bx + bw * .2, yb + bw * .6, bx + bw * .8, yb + bw * .75), 3, fill=p["dark"]); continue
                rv = (t - ta) / max(0.3, tb - ta) * Ln - q if t >= ta else -1
                if rv >= 0: ld.rounded_rectangle((bx, yb, bx + bw, yb + bw * 1.3), 10, fill=p["ok"])
                else: ld.rounded_rectangle((bx, yb, bx + bw, yb + bw * 1.3), 10, fill=p["light"], outline=p["main"], width=4)
                if rv >= 0:
                    s = min(1, rv * 2 + 0.3)
                    ld.text((bx + bw / 2, yb + bw * 0.65), word[q], font=F(BEBAS, max(8, int(bw * 1.1 * s))), fill=WHITE, anchor="mm")
            if t < ta:
                frac = 1 - (t - t0) / (ta - t0); num = int(math.ceil(ta - t - 1e-3))
                S.ring(ld, CX, CY + 205, 58, max(1, num), frac)
            elif t >= tb - 0.05:
                kk = K.ease((t - tb + 0.05) / 0.25); cap = h["kelime"].upper(); fw = K.fit(cap, BEBAS, 110, 520)
                ld.text((CX, CY + 160), cap, font=F(BEBAS, int(fw.size * (0.6 + 0.4 * kk))), fill=p["main"] + (int(255 * kk),), anchor="ma")
            img.alpha_composite(L)
        elif t >= OUT_T:
            lo = t - OUT_T
            S.big_chip(img, CY - 40, "KAÇINI BİLDİN?", lo + 0.3, size=96)
            if lo > 0.25: ImageDraw.Draw(img).text((CX, CY + 50), "KAYDET, TEKRAR ET", font=F(BEBAS, 56), fill=p["dark"], anchor="ma")
        else:
            ImageDraw.Draw(img).text((CX, CY), "A'DAN Z'YE", font=F(BEBAS, 110), fill=p["dark"], anchor="mm")
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", round(t_exit, 2), [round(x, 2) for x in (LET[0][0], OUT_T, TT)]); return
    vid = "/tmp/kart_pasaparola_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    sfx = []
    for (t0, ta, tb) in LET:
        sfx += [(t0 + s_, "tick.mp3", .26) for s_ in range(int(PP.THINK))] + [(ta - 0.05, "marker.mp3", .30)]
    import karistir; karistir.mix(vid, audio_p, sfx, PP.SFX, muzik, TT, out)
    print("ok", out, round(TT, 2), "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
