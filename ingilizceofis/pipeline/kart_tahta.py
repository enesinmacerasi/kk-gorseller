"""TABLO (tahta formatı: iki İngilizce sütun, sağ sütun canlı yazılır) – AYDINLIK KART standardı (kart.py).
Ses/zamanlama tahta.py ile aynı (audio / audio_anlatim). Kullanım: python3 kart_tahta.py <klasör> <cikti.mp4> [muzik.mp3]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
import tahta as TH
import kart as K
from kart import W, H, F, BEBAS, FIRA, FIRA_B, CARD, WHITE

FPS = 30
INK = (30, 30, 36)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    rows = [r[3] for r in c["satirlar"] if len(r) > 3]; n = len(rows)
    if c.get("anlatim"): audio_p, intro, pairs, outro, AT = TH.audio_anlatim(folder, n)
    else: audio_p, intro, pairs, outro, AT = TH.audio(folder, n)
    TT = round(AT + 0.6, 2); ENV = K.env_of(audio_p, FPS)
    S = K.Stil("tahta"); p = S.p
    t_exit = max(0.9, pairs[0][0][0] - K.EXIT - 0.1); t_in = t_exit + K.EXIT * 0.6
    x0, y0, x1, y1 = CARD; mid = (x0 + x1) / 2; CW = mid - x0 - 70
    RY0 = y0 + 175; rh = (y1 - 60 - RY0) / n
    fs = 58
    while fs > 30 and max(max(F(FIRA_B, fs).getlength(a), F(FIRA_B, fs).getlength(b)) for a, b, _ in rows) > CW: fs -= 2
    fR = F(FIRA_B, fs); fT = F(FIRA, 30)
    title = c.get("baslik_ekran") or c["seri"].split("#")[0].strip()
    chip = f"SEVİYE {c['seviye']} · {n} ÖRNEK" if c.get("seviye") else f"{n} ÖRNEK"
    sfx = [(q[0], "marker.mp3", .35) for (pp, q) in pairs]
    fr = "/tmp/kart_tahta_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    for i in ([int(x * FPS) for x in only] if only else range(N)):
        t = i / FPS; img = S.bg(); S.brand(img)
        if S.giris(img, t, t_exit, c["kanca_ekran"], c.get("rozet"), min(1, ENV[min(i, len(ENV) - 1)] * 1.7)):
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        lt = t - t_in
        S.head(img, title, chip, lt); S.card(img, lt)
        if lt < 0.25:
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        hb = c["basliklar"]
        d.text(((x0 + mid) / 2, y0 + 50), hb[0], font=K.fit(hb[0], BEBAS, 68, CW), fill=p["main"], anchor="ma")
        d.text(((mid + x1) / 2, y0 + 50), hb[1], font=K.fit(hb[1], BEBAS, 68, CW), fill=p["main"], anchor="ma")
        d.line((mid, y0 + 40, mid, y1 - 50), fill=(222, 222, 228), width=4); d.line((x0 + 40, y0 + 140, x1 - 40, y0 + 140), fill=(222, 222, 228), width=4)
        for k, (a, b, tr) in enumerate(rows):
            y = RY0 + k * rh; (p0, p1), (q0, q1) = pairs[k]
            nxt = pairs[k + 1][0][0] if k + 1 < n else (outro[0][0] if outro else TT)
            if p0 <= t < nxt:
                d.rounded_rectangle((x0 + 24, y - 12, x1 - 24, y + rh - 18), 16, fill=p["acc"] + (90,))
            d.text(((x0 + mid) / 2, y), a, font=fR, fill=INK, anchor="ma")
            d.text(((x0 + mid) / 2, y + fs + 10), tr, font=fT, fill=K.GREY, anchor="ma")
            if t >= q0 - 0.05:
                rv = min(1, (t - q0 + 0.05) / max(0.35, (q1 - q0) * 0.9))
                K.reveal_text(L, ((mid + x1) / 2, y), b, fR, p["ok"], rv, anchor="ma")
            elif p0 <= t:
                d.text(((mid + x1) / 2, y), "?", font=F(BEBAS, fs + 10), fill=(200, 200, 206), anchor="ma")
        img.alpha_composite(L)
        if outro and t >= outro[0][0]:
            S.big_chip(img, y1 + 0 - 10, "KAÇINI BİLDİN?", t - outro[0][0], size=84)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", round(t_exit, 2), TT); return
    vid = "/tmp/kart_tahta_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    import karistir; karistir.mix(vid, audio_p, sfx, TH.SFX, muzik, TT, out)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
