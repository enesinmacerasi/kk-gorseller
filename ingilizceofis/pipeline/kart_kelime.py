"""KELİME TESTİ – AYDINLIK KART standardı (kart.py). Ses/zamanlama kelime.py ile aynı (kelime.audio), sadece görünüm yeni.
Kullanım: python3 kart_kelime.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=1,9,40 önizleme)"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
import kelime as KL
import kart as K
from kart import W, H, F, BEBAS, FIRA, FIRA_B, CARD

FPS = 30


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    WD = c["kelimeler"]; n = len(WD); sira = c.get("sira")
    if sira: WD = [WD[i] for i in sira]
    SR = float(c.get("sure", KL.SAYIM))
    audio_p, intro, words, outro, AT = KL.audio(folder, n, SR, c.get("giris_atla"), sira, int(c.get("soru_parca", 1)))
    TT = round(AT + 1.2, 2); ENV = K.env_of(audio_p, FPS)
    S = K.Stil("kelime"); p = S.p
    t_exit = max(0.8, words[0][0][0] - K.EXIT - 0.1); t_in = t_exit + K.EXIT * 0.6
    x0, y0, x1, y1 = CARD; cx = W / 2
    SORU = c.get("soru", "Türkçesi ne?")
    NC = 1 if n <= 10 else 2; colw = (x1 - x0 - 100) / NC; LY0, LH = y0 + 560, 44
    fL = F(FIRA_B, 32)
    while max(fL.getlength(w[0] + "  " + w[1]) for w in WD) > colw - 10: fL = F(FIRA_B, fL.size - 1)
    chip = f"SEVİYE {c['seviye']} · {int(SR)} SANİYE" if c.get("seviye") else f"{int(SR)} SANİYE"
    fr = "/tmp/kart_kelime_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    sfx = []
    for (e0, e1), (t0, t1) in words:
        for k in range(int(SR)): sfx.append((e1 + k, "tick.mp3", .45))
        sfx.append((t0, "marker.mp3", .3))
    for i in ([int(x * FPS) for x in only] if only else range(N)):
        t = i / FPS; img = S.bg(); S.brand(img)
        if S.giris(img, t, t_exit, c["kanca_ekran"], c.get("rozet"), min(1, ENV[min(i, len(ENV) - 1)] * 1.7)):
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        lt = t - t_in
        S.head(img, c["ust"], chip, lt); S.card(img, lt)
        if lt < 0.25:  # kart gelirken içerik bekler
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        d = ImageDraw.Draw(img)
        cur = max([k for k, ((e0, e1), _) in enumerate(words) if t >= e0 - 0.05], default=-1)
        done = sum(1 for (_, (t0, t1)) in words if t >= t1 + 0.6)
        bx = S.counter(d, f"{max(1, cur + 1)} / {n}") + 24
        d.rounded_rectangle((bx, y0 + 64, x1 - 44, y0 + 80), 8, fill=(226, 226, 232))
        if done: d.rounded_rectangle((bx, y0 + 64, bx + (x1 - 44 - bx) * done / n, y0 + 80), 8, fill=p["acc"])
        out_on = outro and t >= outro[0][0] - 0.3
        if 0 <= cur < n and not out_on:
            en, tr = WD[cur][:2]; (e0, e1), (t0, t1) = words[cur]; vis_end = t1 + 0.6
            if t < vis_end + 0.25:
                fade = 1 - K.ease((t - vis_end) / .25) if t > vis_end else 1
                L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                k = max(0.05, K.back((t - e0 + .05) / .3)); fw = K.fit(en.upper(), BEBAS, 150, 840)
                fw = F(BEBAS, max(8, int(fw.size * k)))
                ld.text((cx, y0 + 150 + 150 * (1 - k) / 2), en.upper(), font=fw, fill=p["main"], anchor="ma")
                ld.text((cx, y0 + 330), SORU, font=F(FIRA_B, 40), fill=K.GREY, anchor="ma")
                if e1 <= t < t0:
                    q = t - e1; num = int(SR) - int(min(SR - .001, q)); S.ring(ld, cx, y0 + 455, 62, num, 1 - (q % 1))
                elif t >= t0:
                    rv = min(1, (t - t0 + .05) / max(.35, (t1 - t0) * .9))
                    K.reveal_text(L, (cx, y0 + 395), tr, K.fit(tr, FIRA_B, 96, 840), p["ok"], rv, anchor="ma")
                img.alpha_composite(K.fade_layer(L, fade)); d = ImageDraw.Draw(img)
        if out_on:
            lo = t - outro[0][0] + 0.3
            S.big_chip(img, y0 + 220, "KAÇINI BİLDİN?", lo, size=110)
            if lo > 0.25: ImageDraw.Draw(img).text((cx, y0 + 330), f"SKORUN: __ / {n}", font=F(BEBAS, 76), fill=p["dark"], anchor="ma")
            d = ImageDraw.Draw(img)
        d.line((x0 + 50, LY0 - 26, x1 - 50, LY0 - 26), fill=(226, 226, 232), width=3)
        for j in range(max(0, done - 20), done):
            en, tr = WD[j][:2]; col, row = divmod(j - max(0, done - 20), 10)
            x = x0 + 60 + col * (colw + 20); y = LY0 + row * LH
            ka = K.ease((t - words[j][1][1] - .6) / .3)
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
            ld.text((x, y + (1 - ka) * 16), en, font=fL, fill=p["dark"] + (int(255 * ka),))
            ld.text((x + ld.textlength(en + "  ", font=fL), y + (1 - ka) * 16), tr, font=fL, fill=p["ok"] + (int(255 * ka),))
            img.alpha_composite(L)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", round(t_exit, 2), TT); return
    vid = "/tmp/kart_kelime_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    import karistir; karistir.mix(vid, audio_p, sfx, KL.SFX, muzik, TT, out)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
