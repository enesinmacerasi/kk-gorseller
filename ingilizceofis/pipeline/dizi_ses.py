"""DİZİ TAHMİN sesi: giriş (tr) + ipuçları (en, tek istek) + kapanış (tr); eleven_multilingual_v2 with-timestamps -> kelime zamanları.
Kullanım: ELEVENLABS_API_KEY=... python3 dizi_ses.py <klasör>   (var olan parça yeniden üretilmez)"""
import base64, json, os, sys, urllib.error
import ses as S


def uret(folder):
    c = json.load(open(folder + "/icerik.json")); v = json.load(open(S.HERE + "/sesler.json"))["hoca"]
    for ad, metin, dil in (("giris", c["giris"], "tr"), ("ipucu", " ".join(x["en"] for x in c["ipuclari"]), "en"), ("kapanis", c["kapanis"], "tr")):
        mp3 = f"{folder}/ses_{ad}.mp3"
        if os.path.exists(mp3): print(ad, "zaten var"); continue
        try:
            d, h = S.api(f"/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128",
                         {"text": metin, "model_id": "eleven_multilingual_v2", "language_code": dil,
                          "voice_settings": {"stability": .4, "similarity_boost": .8, "style": .35}})
        except urllib.error.HTTPError as e: print(ad, e.code, e.read()[:300]); raise SystemExit(1)
        open(mp3, "wb").write(base64.b64decode(d["audio_base64"])); a = d["alignment"]; W = []; cur = None
        for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
            if ch.isspace(): cur = None; continue
            if cur is None: cur = [ch, s, e]; W.append(cur)
            else: cur[0] += ch; cur[2] = e
        json.dump(W, open(f"{folder}/zaman_{ad}.json", "w"), ensure_ascii=False)
        S.log(len(metin), h.get("character-cost")); print(ad, round(S.dur(mp3), 2), "sn", len(W), "kelime")


uret(sys.argv[1])
