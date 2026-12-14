"""İngilizceofis TAHTA-KART düzeni (Enes, 14 Aralık: "look for, look at falan uzun cümleli yapacaksan formatı farklı yapmamız gerekir").
Tablo yerine tahtada TEK büyük kart: üstte sıradaki ifade (yeşil, büyük), hoca söyleyince altına uzun örnek cümle pembe neon
kalemle iki satıra kadar yazılır, altında Türkçesi; tahtanın altında küçük liste (geçilenler soluk yeşil, sıradaki sarı).
icerik.json ve ses akışı tahta.py ile AYNI (format "tahta_kart"): satır [hoca, "", "Look for. I'm looking for my keys.", [sol, sağ, türkçe]].
Kullanım: python3 tahta_kart.py <klasör> <cikti.mp4> [muzik.mp3]   (ONLY=0.4,9 ile önizleme)"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
import tahta as T
from tahta import KX, W, H, FPS, BX0, BY0, BX1, BY1, GRN, PNK, ACC, HAND, FIRA, F, ease


def wrap(txt, font, mw):
    words = txt.split(); lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if font.getlength(t) <= mw or not cur: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines


def fit_lines(txt, start, mw, maxl):
    sz = start
    while sz > 40:
        f = F(HAND, sz); L = wrap(txt, f, mw)
        if len(L) <= maxl and max(f.getlength(x) for x in L) <= mw: return L, f
        sz -= 4
    f = F(HAND, 40); return wrap(txt, f, mw), f


def render(folder, out, muzik=None):
    c = json.load(open(os.path.join(folder, "icerik.json")))
    rows = [r[3] for r in c["satirlar"] if len(r) > 3]
    audio_p, intro, pairs, outro, AT = T.audio(folder, len(rows))
    TT = round(AT + 0.6, 2)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio_p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS
    ENV = [float(np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9)) for i in range(0, len(a), hop)]
    m = max(ENV) or 1; ENV = [min(1, v / (m * .55)) for v in ENV] + [0] * 300
    BG = T.wall()
    CX = (BX0 + BX1) / 2; MW = BX1 - BX0 - 90
    LV = [fit_lines(r[0], 120, MW, 1) for r in rows]          # ifade
    LS = [fit_lines(r[1], 96, MW, 2) for r in rows]           # örnek cümle
    fT = F(T.FIRA_B, 44); fList = F(HAND, 40)
    fr = "/tmp/tahta_frames"; os.makedirs(fr, exist_ok=True)
    for f_ in os.listdir(fr): os.remove(os.path.join(fr, f_))
    n = int(TT * FPS); only = [float(x) for x in os.environ.get("ONLY", "").split(",") if x]
    idxs = [int(x * FPS) for x in only] if only else range(n)
    rr = random.Random(5); blinks = sorted(rr.uniform(0, TT) for _ in range(int(TT / 3)))
    sfx = [(q[0], "marker.mp3", .35) for (p, q) in pairs]
    for i in idxs:
        t = i / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
        k = max([j for j, (p, q) in enumerate(pairs) if t >= p[0] - 0.15] or [0])
        (p0, p1), (q0, q1) = pairs[k]
        # sayaç
        d.text((BX0 + 45, BY0 + 35), f"{k + 1}/{len(rows)}", font=KX.B(70), fill=ACC)
        d.line((BX0 + 40, BY0 + 125, BX1 - 40, BY0 + 125), fill=(220, 220, 215), width=4)
        # kart girişi: sağdan kayar
        ki = ease((t - (p0 - 0.15)) / 0.3); dx = (1 - ki) * 300
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        (lv, fv) = LV[k]; y = BY0 + 190
        for ln in lv:
            T.glow_text(lay, (CX - fv.getlength(ln) / 2 + dx, y), ln, fv, GRN); y += int(fv.size * 1.15)
        d.line((BX0 + 120, BY0 + 400, BX1 - 120, BY0 + 400), fill=(90, 90, 94), width=3)
        hand = (CX + 60, BY0 + 470)
        if t >= q0 - 0.05:
            (ls, fs) = LS[k]; rv = min(1, (t - q0 + 0.05) / max(0.35, (q1 - q0) * 0.9))
            tot = sum(len(x) for x in ls); done = 0; y = BY0 + 440
            for ln in ls:
                part = max(0.0, min(1.0, (rv * tot - done) / len(ln))); done += len(ln)
                if part <= 0: break
                x0 = CX - fs.getlength(ln) / 2
                xe = T.glow_text(lay, (x0, y), ln, fs, PNK, part)
                if part < 1: hand = (xe, y + 50)
                y += int(fs.size * 1.2)
            if rv >= 1:
                hand = None
                if t > q1 + 0.1:
                    ka = ease((t - q1 - .1) / .3); tr = "= " + rows[k][2]
                    ImageDraw.Draw(lay).text((CX - fT.getlength(tr) / 2, BY0 + 700 - (1 - ka) * 10), tr, font=fT, fill=(225, 225, 220, int(255 * ka)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        # alt liste
        d.line((BX0 + 40, BY0 + 820, BX1 - 40, BY0 + 820), fill=(70, 70, 74), width=3)
        for j, r in enumerate(rows):
            col_, row_ = j % 2, j // 2
            x = BX0 + 55 + col_ * 330; yy = BY0 + 850 + row_ * 72
            colr = ACC if j == k else ((120, 200, 135) if j < k else (95, 95, 100))
            d.text((x, yy), r[0], font=fList, fill=colr)
        env = ENV[min(i, len(ENV) - 1)]; blink = any(0 <= t - b < 0.12 for b in blinks)
        img.alpha_composite(T.girl(min(1, env * 1.7), blink, hand, t))
        top = c["seri"].split("#")[0].strip()
        if t < 3.0:
            KX.slide(img, 40, top, KX.B(118), KX.CREAM, t, 0, 1)
            KX.hook_box(img, 165, c["kanca_ekran"], t, size=112, shake=(0.5, 0.8))
        else:
            KX.slide(img, 70, top, KX.B(104), KX.CREAM, t - 3.0, 0, -1)
        if outro and t >= outro[0][0]:
            lo = t - outro[0][0]
            KX.hook_box(img, 1515, "KAÇINI BİLDİN?", lo + 1.0, size=120, shake=(1.1, 1.4))
            KX.slide(img, 1690, "KAYDET, SONRA TEKRAR ET", KX.B(70), KX.CREAM, lo, .25, 1)
        img.convert("RGB").save(os.path.join(fr, f"{i:05d}.jpg"), quality=90)
    if only: print("önizleme"); return
    T.encode_mix(fr, audio_p, sfx, muzik, TT, out) if hasattr(T, "encode_mix") else _encode(fr, audio_p, sfx, muzik, TT, out)
    print("ok", out, TT, "sn")


def _encode(fr, audio_p, sfx, muzik, TT, out):
    vid = "/tmp/tahta_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%05d.jpg"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], check=True)
    ins = ["-i", vid, "-i", audio_p]; flt = ["[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,asplit=2[v][vsc]"]
    lab = ["[v]"]; k = 2
    for (tt, f, vol) in sfx:
        ins += ["-i", T.SFX + f]; dd = int(tt * 1000)
        flt.append(f"[{k}:a]atrim=0:0.9,adelay={dd}|{dd},volume={vol}[a{k}]"); lab.append(f"[a{k}]"); k += 1
    if muzik:
        ins += ["-i", muzik]
        flt.append(f"[{k}:a]atrim=0:{TT},asetpts=N/SR/TB,volume=0.28,afade=t=out:st={TT - 1.0}:d=1.0[m0]")
        flt.append("[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]"); lab.append("[m]")
    else:
        flt[0] = flt[0].replace(",asplit=2[v][vsc]", "[v]")
    flt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad,atrim=0:{TT},loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
