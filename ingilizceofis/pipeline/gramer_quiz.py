"""İngilizceofis GRAMER QUIZ formatı (Enes 22 Ara, İlayda'nın fikri: "böyle grammar quiz mi yapsak").
Tahta + kız öğretmen + KK başlık dili (tahta.py ile aynı görsel aile). Her soru: tahtada boşluklu cümle + A-D şıkları;
hoca cümleyi okur ("Birinci soru. I haven't seen Sarah ... last summer."), DUSUNME sn geri sayım (saniyede bir tik),
doğru şık yeşile döner, boşluğa cevap yazılır, hoca cevabı + tek cümle kuralı söyler (tahtada sarı kural notu).
icerik.json: format "gramer_quiz", kanca_ekran, rozet, seviye, seri, dusunme (sn),
  sorular=[{cumle (boşluk ___), secenekler[4], dogru (0-3), kural}], satirlar = [kanca, (soru, cevap)*, kapanış],
  satir_araliklari = ses.mp3 içinde her satırın [başlangıç, bitiş] sn'si (silencedetect parçalarıyla elle kontrol edilir;
  ElevenLabs satır zamanları kayabiliyor). Ses yeniden üretilmez; burada araya düşünme sessizliği eklenir.
Kullanım: python3 gramer_quiz.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=0.5,12 ile kare önizleme)"""
import json, math, os, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw
import tahta as T
from tahta import KX, W, H, FPS, BX0, BY0, BX1, BY1, GRN, PNK, ACC, HAND, FIRA, F, ease, dur

GAP_KANCA, GAP_CEVAP = 0.25, 0.45
DIM = (110, 110, 112); WHITE = (238, 238, 232); OK = (40, 170, 90)


def build_audio(folder, c):
    src = os.path.join(folder, "ses.mp3"); R = c["satir_araliklari"]; think = c.get("dusunme", 5)
    flt, lab, t = [], "", 0.0; spans = []; thinks = []
    for i, (a, b) in enumerate(R):
        a = max(0, a - .03); b = b + .06
        spans.append((round(t, 2), round(t + b - a, 2)))
        rol = "kanca" if i == 0 else "kapanis" if i == len(R) - 1 else ("soru" if i % 2 == 1 else "cevap")
        gap = {"kanca": GAP_KANCA, "soru": think, "cevap": GAP_CEVAP, "kapanis": 0.9}[rol]
        if rol == "soru": thinks.append(round(t + b - a, 2))
        flt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,afade=t=in:d=0.02,afade=t=out:st={b - a - .04:.3f}:d=0.04,apad=pad_dur={gap}[c{i}]")
        lab += f"[c{i}]"; t += b - a + gap
    out = os.path.join(folder, "ses_quiz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", ";".join(flt) + f";{lab}concat=n={len(R)}:v=0:a=1[a]",
                    "-map", "[a]", "-ar", "44100", out], check=True)
    json.dump({"satirlar": spans, "dusunme_basi": thinks, "toplam": round(t, 2)}, open(os.path.join(folder, "zaman_quiz.json"), "w"))
    return out, spans, thinks, round(t, 2)


def wrap(txt, font, mw):
    words = txt.split(); lines, cur = [], ""
    for w_ in words:
        s = (cur + " " + w_).strip()
        if font.getlength(s) <= mw or not cur: cur = s
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines


def check(d, cx, cy, s, col, w=9):
    d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=col, width=w, joint="curve")


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    audio_p, spans, thinks, AT = build_audio(folder, c)
    Q = c["sorular"]; think = c.get("dusunme", 5); TT = round(AT, 2)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    ENV = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(ENV) or 1; ENV = [min(1, v / (m * .55)) for v in ENV] + [0] * 300
    BG = T.wall()
    MW = BX1 - BX0 - 80; X0 = BX0 + 40
    fS = F(HAND, 62); fO = F(HAND, 60); fL = KX.B(64); fK = F(T.FIRA_B, 42); fN = KX.B(70)
    # soru başlangıcı/cevap başlangıcı
    qs = [spans[1 + 2 * k][0] for k in range(len(Q))]; qs[0] = 0.0; ans = [spans[2 + 2 * k][0] for k in range(len(Q))]
    sfx = []
    for k in range(len(Q)):
        for s in range(think): sfx.append((thinks[k] + s, "tick.mp3", .5))
        sfx.append((ans[k], "marker.mp3", .4))
    fr = "/tmp/gquiz_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    rr = random.Random(5); blinks = sorted(rr.uniform(0, TT) for _ in range(int(TT / 3)))
    outro0 = spans[-1][0]
    for i in idxs:
        t = i / FPS; img = BG.copy(); d = ImageDraw.Draw(img); hand = None
        k = max([j for j in range(len(Q)) if t >= qs[j] - 0.2] or [0]); q = Q[k]
        cevap = t >= ans[k] - 0.05
        # sayaç + ilerleme
        d.text((X0 + 5, BY0 + 30), f"SORU {k + 1}/{len(Q)}", font=KX.B(70), fill=ACC)
        for j in range(len(Q)):
            cx = BX1 - 60 - (len(Q) - 1 - j) * 46
            d.ellipse((cx - 14, BY0 + 58, cx + 14, BY0 + 86), fill=ACC if j < k or (j == k and cevap) else (70, 70, 74))
        d.line((BX0 + 40, BY0 + 125, BX1 - 40, BY0 + 125), fill=(220, 220, 215), width=4)
        # kart girişi
        ki = ease((t - (qs[k] - 0.2)) / 0.35) if (k > 0 and t < qs[k] + .3) else 1.0
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        # cümle: ___ boşluğu sarı, cevapta yeşil kelime
        word = q["secenekler"][q["dogru"]]
        sent = q["cumle"].replace("___", "_____" if not cevap else "[" + word + "]")
        L = wrap(sent, fS, MW); y = BY0 + 160
        for ln in L:
            x = X0
            for tok in ln.split(" "):
                col = WHITE
                if "_____" in tok: col = ACC
                if "[" in tok: col = GRN; tok = tok.replace("[", "").replace("]", "")
                ld.text((x, y), tok, font=fS, fill=col + (255,)); x += fS.getlength(tok + " ")
            y += 80
        # şıklar
        oy = max(y + 40, BY0 + 470); oh = 112
        for j, opt in enumerate(q["secenekler"]):
            yy = oy + j * (oh + 22); ok = j == q["dogru"]
            if cevap and ok:
                ld.rounded_rectangle((X0 - 6, yy, BX1 - 40, yy + oh), 22, fill=OK + (255,), outline=(150, 255, 170, 255), width=5)
                tc = (255, 255, 255)
            elif cevap:
                ld.rounded_rectangle((X0 - 6, yy, BX1 - 40, yy + oh), 22, outline=(70, 70, 74, 255), width=4); tc = DIM
            else:
                ld.rounded_rectangle((X0 - 6, yy, BX1 - 40, yy + oh), 22, outline=(200, 200, 196, 255), width=4); tc = WHITE
            ld.ellipse((X0 + 14, yy + 18, X0 + 90, yy + 94), fill=(ACC if not cevap or ok else (70, 70, 74)) + (255,))
            lt = "ABCD"[j]; ld.text((X0 + 52 - fL.getlength(lt) / 2, yy + 22), lt, font=fL, fill=(25, 25, 25, 255))
            fo = fO
            while fo.getlength(opt) > MW - 190 and fo.size > 36: fo = F(HAND, fo.size - 4)
            ld.text((X0 + 115, yy + 18), opt, font=fo, fill=tc + (255,))
            if cevap and ok: check(ld, BX1 - 100, yy + oh / 2, 26, (255, 255, 255, 255))
        # geri sayım
        if thinks[k] <= t < thinks[k] + think:
            left = think - int(t - thinks[k]); fr_ = (t - thinks[k]) % 1
            cx, cy = (BX0 + BX1) / 2, oy + 4 * (oh + 22) + 95
            ld.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(18, 20, 20, 255), outline=(80, 80, 84, 255), width=8)
            ld.arc((cx - 70, cy - 70, cx + 70, cy + 70), -90, -90 + 360 * (1 - fr_), fill=ACC + (255,), width=10)
            s_ = str(left); ld.text((cx - fN.getlength(s_) / 2, cy - 44), s_, font=fN, fill=WHITE + (255,))
        # kural notu
        if cevap and t > ans[k] + .4:
            ka = ease((t - ans[k] - .4) / .3); ky = oy + 4 * (oh + 22) + 40
            kt = q["kural"]; fk = fK
            while fk.getlength(kt) > MW - 40 and fk.size > 24: fk = F(T.FIRA_B, fk.size - 2)
            w_ = fk.getlength(kt)
            ld.rounded_rectangle((X0 - 6, ky, X0 + w_ + 40, ky + fk.size + 34), 16, fill=(255, 214, 60, int(255 * ka)))
            ld.text((X0 + 17, ky + 14), kt, font=fk, fill=(25, 25, 25, int(255 * ka)))
        if ki < 1:
            lay = lay.transform(lay.size, Image.AFFINE, (1, 0, -(1 - ki) * 300, 0, 1, 0)); a_ = lay.getchannel("A").point(lambda v: int(v * ki)); lay.putalpha(a_)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        env = ENV[min(i, len(ENV) - 1)]; blink = any(0 <= t - b < 0.12 for b in blinks)
        img.alpha_composite(T.girl(min(1, env * 1.7), blink, hand, t))
        if t < 3.0:
            KX.slide(img, 40, c["seri"], KX.B(118), KX.CREAM, t, 0, 1)
            KX.hook_box(img, 165, c["kanca_ekran"], t, size=104, shake=(0.5, 0.8))
            if c.get("rozet"): KX.rozet(img, 330, c["rozet"], t)
        else:
            KX.slide(img, 70, c["seri"], KX.B(104), KX.CREAM, t - 3.0, 0, -1)
            if c.get("seviye"): KX.seviye(img, f"SEVİYE {c['seviye']}")
        if t >= outro0:
            lo = t - outro0
            KX.hook_box(img, 1515, "KAÇINI BİLDİN?", lo + 1.0, size=120, shake=(1.1, 1.4))
            KX.slide(img, 1690, "SKORUNU YORUMA YAZ", KX.B(70), KX.CREAM, lo, .25, 1)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme", fr); return
    vid = "/tmp/gquiz_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    import karistir; karistir.mix(vid, audio_p, sfx, T.SFX, muzik, TT, out)
    print("ok", out, TT, "sn")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
