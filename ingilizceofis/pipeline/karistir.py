"""Ortak ses karışımı (Enes, 19 Aralık: izleyici "arka plandaki ses çok rahatsız edici" dedi; seçimi: YUMUŞAK AKUSTİK, bazen MÜZİKSİZ).
Müzik baştan sona sabit ve çok kısık (sesin ~19 LU altında), tiz kesik; konuşma susunca YÜKSELMEZ (sidechain ve dinamik loudnorm YOK).
Kalem ve tik sesleri de kısık. muzik=None → müziksiz sürüm."""
import re, subprocess
import numpy as np
from scipy.io import wavfile

SR = 44100; SES_LUFS, MUZIK_LUFS = -15.0, -34.0
KISMA = {"marker.mp3": 0.4, "tick.mp3": 0.5}
VF = "highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120"


def lufs(f, af="anull", sure=None):
    r = subprocess.run(["ffmpeg", "-i", f, *(["-t", str(sure)] if sure else []), "-af", af + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


def mix(vid, ses, sfx, sfx_dir, muzik, TT, out):
    base = np.zeros(int(TT * SR) + SR, np.float32); cache = {}
    for (t, f, vol) in sfx:
        if f not in cache:
            cache[f] = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", sfx_dir + f, "-t", "0.9", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                                    capture_output=True, check=True).stdout, np.float32)
        s = cache[f]; k = max(0, int(t * SR)); n = min(len(s), len(base) - k)
        if n > 0: base[k:k + n] += s[:n] * vol * KISMA.get(f, 0.5)
    fx = "/tmp/karistir_sfx.wav"; wavfile.write(fx, SR, (np.clip(base, -1, 1) * 32767).astype(np.int16))
    ins = ["-i", vid, "-i", ses, "-i", fx]
    flt = [f"[1:a]{VF},volume={SES_LUFS - lufs(ses, VF):.2f}dB,alimiter=limit=0.79:level=false[v]"]; lab = "[v][2:a]"
    if muzik:
        ins += ["-stream_loop", "-1", "-i", muzik]
        flt.append(f"[3:a]atrim=0:{TT},asetpts=N/SR/TB,lowpass=f=5000,volume={MUZIK_LUFS - lufs(muzik, sure=TT):.2f}dB,"
                   f"afade=t=in:d=0.6,afade=t=out:st={TT - 1.2}:d=1.2[m]"); lab += "[m]"
    flt.append(f"{lab}amix=inputs={3 if muzik else 2}:normalize=0:duration=longest,apad,atrim=0:{TT},alimiter=limit=0.79:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-shortest", out], check=True)
    print("ses", lufs(out), "LUFS ·", "müzikli" if muzik else "müziksiz")
