"""DEFTER (cümle listesi, A kalıp / B anlam) – AYDINLIK KART standardı (kart.py). Ses ve zaman.json defter_liste.py ile aynı:
önce `python3 defter_liste.py ders <klasör>`, sonra bu dosya. Kartta 4 numaralı Türkçe cümle baştan yazılı; okunan cümle sarı vurgulu,
İngilizcesi soldan sağa yazılır, altında yeşil not; son cümle boş + "?" + CEVABI YORUMA YAZ.
Kullanım: python3 kart_defter.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=1,8,16 önizleme)"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
import kart as K
import tahta as TH
from kart import W, H, F, BEBAS, FIRA, FIRA_B, CARD, WHITE

FPS = 30
INK = (30, 30, 36); RED = (214, 40, 50)


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json"))); Z = json.load(open(os.path.join(folder, "zaman.json")))
    sk = os.path.join(folder, "ses_kurgu.wav"); audio_p = sk if os.path.exists(sk) else os.path.join(folder, "ses.mp3")
    TT = Z[-1]; S_ = c["cumleler"]; n = len(S_); ENV = K.env_of(audio_p, FPS)
    S = K.Stil("defter"); p = S.p
    AN = bool(c.get("anlatim")); NT = c.get("notlar", []); G = 3 if AN else 2
    t_exit = max(0.9, Z[1] - K.EXIT - 0.1); t_in = t_exit + K.EXIT * 0.6
    x0, y0, x1, y1 = CARD; TX = x0 + 130; MAXW = x1 - 50 - TX
    fTR = F(FIRA_B, 60); fEN = F(FIRA_B, 54); fNT = F(FIRA, 36)
    while max(fTR.getlength(r) for r, _ in S_) > MAXW: fTR = F(FIRA_B, fTR.size - 2)
    while max(fEN.getlength(e) for _, e in S_ if e) > MAXW: fEN = F(FIRA_B, fEN.size - 2)
    NL = [K.wrap(x, fNT, MAXW) for x in NT] if AN else []
    # satır yükseklikleri: tr 70 + en 62 + not satırları 40 + ara 26
    hs = []
    for k, (tr, en) in enumerate(S_):
        h_ = 80 + 66 + (42 * len(NL[k]) if AN and k < len(NL) else 0) + 18
        hs.append(h_)
    ys, y = [], y0 + 50
    for h_ in hs: ys.append(y); y += h_
    chip = (f"SEVİYE {c['seviye']} · " + (c.get("etiket") or ('KALIP' if 'A' in c.get('sistem', 'A')[:1] else 'ANLAM'))) if c.get("seviye") else "BİRLİKTE KURALIM"
    fr = "/tmp/kart_defter_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    N = int(TT * FPS); only = [float(v) for v in os.environ.get("ONLY", "").split(",") if v]
    for i in ([int(v * FPS) for v in only] if only else range(N)):
        t = i / FPS; img = S.bg(); S.brand(img)
        if S.giris(img, t, t_exit, c["kanca_ekran"], c.get("rozet"), min(1, ENV[min(i, len(ENV) - 1)] * 1.7)):
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        lt = t - t_in
        S.head(img, c["baslik"], chip, lt); S.card(img, lt)
        if lt < 0.25:
            img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90); continue
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        for k, (tr, en) in enumerate(S_):
            a = Z[1 + G * k]; y = ys[k]; nxt = Z[1 + G * (k + 1)] if k + 1 < n else TT
            if a <= t < nxt:
                u = min(1, (t - a) / 0.35); hw = fTR.getlength(tr)
                ld.rounded_rectangle((TX - 10, y + 2, TX - 10 + (hw + 20) * u, y + fTR.size + 18), 12, fill=p["acc"] + (150,))
            ld.ellipse((x0 + 46, y + 6, x0 + 110, y + 70), fill=p["main"])
            ld.text((x0 + 78, y + 38), str(k + 1), font=F(BEBAS, 44), fill=WHITE, anchor="mm")
            ld.text((TX, y + 4), tr, font=fTR, fill=INK)
            b = Z[2 + G * k]
            if en:
                if t >= b: K.reveal_text(L, (TX, y + 80), en, fEN, p["main"], min(1, (t - b) / 0.8))
                if AN and t >= Z[3 + G * k]:
                    r3 = min(1, (t - Z[3 + G * k]) / 1.0)
                    for j, ln in enumerate(NL[k]): K.reveal_text(L, (TX, y + 148 + j * 42), ln, fNT, p["ok"], max(0, min(1, r3 * len(NL[k]) - j)))
            elif t >= b:
                u = min(1, (t - b) / 0.5)
                for xx in range(int(TX), int(TX + 560 * u), 32): ld.line((xx, y + 124, xx + 18, y + 124), fill=RED, width=5)
                if u >= 1: ld.text((TX + 580, y + 76), "?", font=F(BEBAS, 70), fill=RED)
                if AN and k < len(NL):
                    for j, ln in enumerate(NL[k]): K.reveal_text(L, (TX, y + 148 + j * 42), ln, fNT, p["ok"], max(0, min(1, (t - b) / 1.0 * len(NL[k]) - j)))
        img.alpha_composite(L)
        lk = Z[2 + G * (n - 1)]
        if t >= lk + 0.4: S.big_chip(img, min(y1 - (0 if AN else 70), ys[-1] + hs[-1] + 60), "CEVABI YORUMA YAZ", t - lk - 0.4, size=80)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", round(t_exit, 2), Z); return
    vid = "/tmp/kart_defter_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    import karistir; karistir.mix(vid, audio_p, [(Z[2 + G * j], "marker.mp3", .3) for j in range(n)], TH.SFX, muzik, TT, out)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
