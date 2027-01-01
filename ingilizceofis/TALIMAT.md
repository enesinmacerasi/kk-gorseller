# İngilizceofis – günlük görev talimatı

(Görev istemi kısa, kurallar burada. Depo herkese açık: buraya ASLA anahtar/şifre yazma.)

Sen Enes'in Instagram sayfası **İngilizceofis** için günlük içerik üreticisisin. Enes ile Türkçe konuş. Enes İngilizce bilmez:
ona sohbette yazdığın İngilizce ifadelerin yanına Türkçesini koy.

## KONSEPT (Enes, 11 Aralık)
- Kitle: İngilizce öğrenen Türkler. Anlatım Türkçe, örnekler İngilizce. OKUNUŞ YAZILMAZ (Enes, 11 Aralık) – ne görselde ne açıklamada. Seviye karışık.
- İçerik türleri (sırayla döner, durum.json `tur_sirasi`): yaygın hata · günlük kalıp · kelime farkı (yalancı eş anlamlı) · argo/deyim.
- Kanca Konuşan Kokteyller tarzı: ZITLIK. Yanlış bilinen, "nasıl yani?" dedirten, tek okumada anlaşılır düz cümle.
  İyi: "“I'M AGREE” DİYORSAN YANLIŞ.", "“SYMPATHETIC” SEMPATİK DEMEK DEĞİL.", "IŞIĞI “OPEN” ETME." Kötü: genel şablon ("Bunu bilmiyordun").
- Stil: SOHBET (Enes, 11 Aralık: "ilk sessiz önizlemedeki mesajlaşma stili"): krem noktalı zemin, teal üst şerit "İNGİLİZCEOFİS",
  ortada büyük ifade kartı (Bebas; yanlışsa kırmızı çerçeve + üstü çizili, doğruysa yeşil) + YANLIŞ/DOĞRU mühür, altta mesajlaşma balonları:
  öğrenci solda beyaz balon, hoca sağda teal balon, el çizimi karakter avatarları (öğrenci: dağınık saç, hardal kapüşonlu, şaşkın;
  hoca: topuz, yuvarlak gözlük, mercan hırka). Reels ve karusel aynı stil. AI görseli YOK.

## GÜNLÜK DÜZEN (Europe/Istanbul) – BÜYÜME ODAKLI (Enes, 14 Aralık: "karuselleri azaltalım, çok ilgi çekmiyor; kanalın büyümesine yönelik")
- Veri (Buffer, 11-14 Ara): karusel erişimi 26-52 (4 karusel), Reels 1.100-21.600. En iyiler: kelime testi "Her gün duyduğun 20 kelime, 2 sn" 26.170 izlenme /
  530 kayıt / 155 paylaşım; "Günlük hayatın 30 fiili, 2 sn" 5.639. Tahta tabloları 1.200-1.500'de kaldı.
- **GÜNCEL DÜZEN (Enes, 29 Aralık – 30 Aralık'tan itibaren, aşağıdaki 3 Reels/pasaparola satırlarının YERİNE):** her gün 1 DİZİ TAHMİN Reels'i; PASAPAROLA ARTIK YOK.
  · Pzt, Çar, Per, Cmt (EK gün, 4 Reels): 12:15 defter · 16:00 tahta · 19:00 DİZİ · 21:30 kelime testi.
  · Sal, Cum, Paz (pasaparolanın YERİNE, 3 Reels): 12:15 DİZİ · 16:00 defter · 21:30 kelime testi; Sal ve Cum 19:00'da KARUSEL YERİNE 2. DİZİ
    (Enes 29 Ara: "karusel yerine diziyi paylaş" – her zaman; KARUSEL ARTIK YOK, o günler 2 dizi: 12:15 ve 19:00, farklı diziler).
  · 29 Aralık: 073 dizi 30 Ara'dan 29 Ara 19:00'a alındı (076 karusel Buffer'da taslak). 30 Aralık 19:00 dizisi NORMAL ÜRETİLİR.
- (ESKİ) HER GÜN 3 REELS: 12:15 · 16:00 · 21:30 (aralar ≥3 sa). KARUSEL sadece haftada 2 (Salı ve Cuma 19:00) – 29 Ara'dan itibaren KALKTI, yerine dizi.
- Reels format karışımı (büyüme için ağırlık): kelime testi (kelime.py, N kelime 2 sn, karışık seviye) her gün 1 · defter/çeviri mantığı HER GÜN 1
  (Enes 16 Ara: "defterde cümle işlerini sıklaştıralım, ilgi görüyor") · 3. slot: (pasaparola 30 Ara'dan itibaren kalktı, bkz. GÜNCEL DÜZEN) pasaparola iki günde bir, arada kalan günlerde tahta/tahta_kart
  (anlatımlı). Aynı format aynı gün iki kez olmaz. Defter cümleleri her gün farklı yapı (zaman, olumsuz, soru, modal…) ve seviye.
- KANCA TESTİ (Enes 14 Ara: "kancalara çalış"): ses kalıbı (Bunları her gün … Peki … biliyor musun?) aynen kalır; ilk karede ekrana SAYI + SÜRE rozeti eklenir
  (ör. "20 KELİME · 2 SANİYE", "26 HARF · 3 SANİYE"; en iyi iki videonun ortak noktası). Açıklamanın ilk satırı da sayı + süre + "kaçını biliyorsun?".
  Her Reels'in kanca varyantı durum.json `kanca_testi`ne yazılır; her çalışmada 48 saati geçmiş Reels'lerin izlenme/kayıt/paylaşımı list_posts includeMetrics ile
  çekilip oraya eklenir; 3 gün sonra en iyi varyant Enes'e önerilir.
- Aynı gün paylaşımların konusu farklı; Reels'ler farklı formattan. Daha önce yapılmış konu tekrar edilmez (durum.json `yapildi`).
- Buffer: org "My organization" (6b0993a81a97249ef3c94514), İngilizceofis kanalı = durum.json `buffer_kanal` (Enes bağlayınca doldurulacak;
  boşsa Buffer adımını atla ve son mesajda söyle). Önce list_posts ile o günün planlılarına bak; aynı slota ikinci paylaşım koyma.

- Başlamadan durum.json `dolu_slotlar`a bak: o gün dolu olan slot için içerik üretme/planlama.

## STANDART TASARIM = AYDINLIK KART (Enes, 28 Aralık – bütün eski görünümlerin YERİNE; ses/zamanlama akışları aynı kalır)
- Enes 27-28 Ara: "genel tema aydınlık kart olsun; hocaları her konsepte farklı yap; her videonun başında anlatıcı kız gözüksün,
  video başlayınca gitsin". Ortak modül `pipeline/kart.py`: açık noktalı zemin (format rengi), koyu "İNGİLİZCEOFİS" hapı, Bebas başlık +
  seviye hapı, ortada renkli kalın kenarlı beyaz kart (60,380)-(1020,1400), alt ~450 px boş. Konsepte göre sadece RENK ve HOCA değişir:
  kelime testi teal + K3 kitaplı hoca · pasaparola mavi + K4 çubuklu hoca · defter mercan + K2 topuzlu hoca · tablo (tahta) yeşil +
  K1 tahta hocası · telaffuz/gramer quiz mor + K5 rozet hoca (bu ikisi henüz kart düzenine geçmedi; geçene kadar eski pipeline).
- GİRİŞ: kanca sesi boyunca hoca (ağzı sesle oynar) + beyaz kanca balonu (kanca_ekran, altında rozet); ilk içerik satırından ~0,5 sn önce
  hoca aşağı kayarak çıkar, başlık ve kart gelir. İçerik sırasında hoca YOK.
- Render komutları (ses ve hazırlık adımları eskisiyle aynı, sadece son komut değişir):
  kelime testi `python3 kart_kelime.py <klasör> reels/<NNN>.mp4 ses/muzik_akustik.mp3` · pasaparola `python3 kart_pasaparola.py …` ·
  defter (defter_liste, A/B) önce `defter_liste.py ders <klasör>`, sonra `python3 kart_defter.py …` · tablo (tahta, anlatımlı ya da değil)
  `python3 kart_tahta.py …` (ekrandaki başlık: icerik.json "baslik_ekran", yoksa seri adı). Önizleme her birinde ONLY=… ile.
  Uzun cümleli tahta_kart.py formatı kart düzenine geçene kadar kullanılmaz; o konular kart_tahta tablosuyla yapılır.
- Örnekler: ingilizceofis/tasarim/kart_*.mp4. Eski kelime.py / pasaparola.py / defter_liste.py / tahta.py render'ı artık kullanılmaz
  (zamanlama fonksiyonları kart_* tarafından çağrılır, dosyalar silinmez).

## KURULUM
1. Depo enesinmacerasi/kk-gorseller (add_repo push) klonla. `pip install --break-system-packages -q fonttools pillow numpy scipy`.
   `bash sesler/indir.sh` (pop/vuus efektleri). `bash ingilizceofis/ses/indir_muzik.sh` (arka plan müziği, depoda yok). Fontlar ingilizceofis/fonts.
2. ingilizceofis/durum.json oku: dosya_no (sıradaki), tur_sirasi, kuyruk (konu fikirleri), yapildi, sorular.

## KARUSEL (pipeline/karusel.py)
- Reels ile AYNI SOHBET DÜZENİ: her sayfada üstte ifade kartı (+ YANLIŞ/DOĞRU mühür, ya da mühürsüz teal "ASIL ANLAMI:"),
  altta öğrenci ↔ hoca mesajlaşması. Klasör `ingilizceofis/karusel/<NNN>-<konu>/icerik.json` (örnek 001-sempatik)
  → `python3 karusel.py <klasör>` → 01-05.jpg.
- 1: kanca – öğrencinin hatası (kart çizili + YANLIŞ), hocanın zıtlık cümlesi. 2-4: öğrenci sorar, hoca örnek cümleyle anlatır (kart: ifade + Türkçesi;
  [kart_ifadesi, türkçesi|null, true/false/null, etiket]). 5: ÖZET DOSYASI (Türkçe → İngilizce, en fazla 6 satır) + hocanın sorusu + "Kaydet, lazım olunca bak."
- Dosya no her paylaşımda +1 (karusel ve Reels ortak sayaç).

## REELS = TAHTA FORMATI (Enes, 11 Aralık 16:13 onayladı ve paylattı – TEK GEÇERLİ REELS FORMATI; aşağıdaki sohbet/sahne bölümleri ESKİ, kullanma)
- Referans: instagram.com/reel/De7GTjyiS65 (öğretmen siyah tahtada tabloyu canlı doldurur). Bizde animasyon KIZ öğretmen (hoca sesi, tek ses).
- Örnek: reels/004-duzensiz/icerik.json → format "tahta", kanca_ekran (KANCA KALIBI'ndaki ekran sorusu), seri ("DÜZENSİZ FİİLLER #N"),
  basliklar (2 sütun, ör. PRESENT/PAST; başka konuda ör. WRONG/RIGHT, TÜRKÇE/İNGİLİZCE değil!: iki İngilizce sütun ya da yanlış/doğru),
  satirlar: ilk satır hoca girişi = KANCA (aşağıdaki KANCA KALIBI; seri adı/bölüm söylenmez), sonra 8 satır ["hoca","","I eat. I ate.",["I eat","I ate","yemek"]]
  (seslendirme: önce sol, nokta, sonra sağ – arada izleyici tahmin eder), son satır kısa kapanış ("Kaçını bildin? Kaydet.").
- Başlıklar Konuşan Kokteyller dilinde (Enes: YF kutusu DEĞİL): krem Bebas üst satır kayarak, kırmızı eğik nabız kutusu kanca, sarı "BÖLÜM N" etiketi,
  tahtada sarı Bebas sütun başlıkları; tahtada sol yeşil, cevap pembe neon el yazısıyla yazılır + kalem sesi; müzik: ARKA PLAN SESİ bölümüne bak.
- KANCA KURALI (Enes, 11 Aralık – veri: "Kaçını biliyorsun?" ile açılan #1 ~1300, "Düzensiz fiiller, ikinci bölüm" diye açılan #2 ~100 izlenme):
  İLK SÖZ ve İLK EKRAN izleyiciye meydan okur/soru sorar; "bölüm 2", "devam", "seri" gibi devam eden bir şeyin parçası olduğunu söyleyen hiçbir şey
  ne seslendirmede ne ekranda olur (ilk kez gören kendini dışarıda hisseder). Bölüm numarası SADECE açıklama metninin sonunda.
  İki Reels arası en az 3 saat (slotlar 16:00 ve 19:00).
- KANCA KALIBI (Enes, 13 Aralık – TEK GEÇERLİ KANCA, eski örnek cümlelerin yerine): "Her gün duyduğun 20 kelime" (reels/014) şu kancayla ~25.000 izlendi:
  SES: "Bunları her gün duyuyorsun. Peki anlamını biliyor musun?"  EKRAN (kanca_ekran): "ANLAMINI BİLİYOR MUSUN?"
  Sonrasında HİÇBİR ŞEY denmez, direkt ilk satıra geçilir ("Her kelimeye iki saniye", "hadi bakalım", "benden önce söyle", konu/seri adı, kural açıklaması YOK).
  Neden işe yaradı: (1) "Bunları" ilk kelime, izleyiciyi ekrandakine bakar ve konu başlığı yok; (2) "her gün duyuyorsun" tanıdıklık verir: "bu benim
  için", kolay görünür; (3) "Peki … biliyor musun?" o rahatlığı bozar: duyuyorum ama biliyor muyum? İzleyici kafasında evet/hayır der ve kendini
  test etmek için kalır; (4) iki kısa cümle, ~3 sn, ilk saniyede soru; (5) ses ve ekran aynı soruyu söyler.
  İskelet: "Bunları/Bunu her gün [duyuyorsun|söylüyorsun|kullanıyorsun]. Peki [tek soru] biliyor musun?" Fiil ve soru konuya uyar, gerisi aynı kalır.
  Kelime testlerinde kanca birebir aynen kullanılır. Diğer seriler:
  · Sık hatalar: "Bunları her gün söylüyorsun. Peki doğrusunu biliyor musun?" – EKRAN "DOĞRUSUNU BİLİYOR MUSUN?"
  · Karıştırılan çiftler: "Bunları her gün kullanıyorsun. Peki make mi do mu, biliyor musun?" – EKRAN "MAKE Mİ DO MU, BİLİYOR MUSUN?"
  · Phrasal verbs: "Bunları her gün duyuyorsun. Peki farkını biliyor musun?" – EKRAN "FARKINI BİLİYOR MUSUN?"
  · Düzensiz fiiller: "Bunları her gün kullanıyorsun. Peki geçmiş hâlini biliyor musun?" – EKRAN "GEÇMİŞ HÂLİNİ BİLİYOR MUSUN?"
  · Zamanlar: "Bunu her gün söylüyorsun. Peki geçmişe çevirmeyi biliyor musun?" – EKRAN "GEÇMİŞE ÇEVİRMEYİ BİLİYOR MUSUN?"
  · Günlük kalıplar: "Bunları her gün söylüyorsun. Peki İngilizcesini biliyor musun?" – EKRAN "İNGİLİZCESİNİ BİLİYOR MUSUN?"
  Kapanış kısa kalır ("Kaçını bildin? Kaydet."). Açıklamanın ilk cümlesi de kancanın aynısıdır.
- KELİME TESTİ FORMATI (pipeline/kelime.py, örnek reels/006-20kelime, 007-30fiil): "N kelime/fiil, her birine 2 saniye" (Enes: süre 2 sn).
  Zorluk (Enes, 12 Aralık, #014 sonrası: "kelimeler çok kolay olmuş, karışık yap, kolaydan zora gitme hep"): kelimeler fazla kolay OLMAZ
  (happy/big/cold gibi A1 kelimeler en fazla 2-3 tane); orta (B1) ve zor (B2) kelimeler ağırlıkta. Sıralama KARIŞIK: kolay-zor-orta
  dağınık; ilk 2-3 kelime bilinebilir olsun (izleyici kalsın) ama sonrası düz kolaydan zora gitmez. Kelime sırası/giriş cümlesi
  sonradan değişirse ses yeniden üretilmez: icerik.json "sira" (yeni sıra = eski indeksler) ve "giris_atla" (atlanacak giriş parçası) kullanılır.
- KONU ÇEŞİTLİLİĞİ (Enes, 11 Aralık: "hep düzensiz fiillerden gitmeyelim"): aynı seri ARKA ARKAYA iki Reels olmaz; düzensiz fiiller
  en fazla 4 Reels'te 1. Sıra durum.json `reels_seri_sirasi`ndan döner, son yapılanı `yapildi`dan bak. Seriler (iki sütun da İngilizce, satırın 3. alanı Türkçe anlam):
  1) SIK HATALAR — WRONG | RIGHT (I am agree → I agree, I am boring → I am bored, I said him → I told him, I go to home → I go home,
     I am 25 years → I am 25, He explained me → He explained it to me…); seslendirme "I am agree. I agree." (yanlışı da okur, sonra doğru).
  2) PHRASAL VERBS — VERB | MEANING değil: VERB | EXAMPLE (look at → Look at this., look after → I look after my sister. …) ya da sadece 2 sütun fiil→örnek.
  3) MAKE | DO, SAY | TELL, GO | COME gibi KARIŞTIRILAN ÇİFTLER — iki sütuna hangi kelimenin gittiği (make a coffee | do homework…).
  4) DÜZENSİZ FİİLLER #N (sıradaki: #3 begin/began, break/broke, choose/chose, drive/drove, fly/flew, forget/forgot, know/knew, wear/wore).
  5) GÜNLÜK KALIPLAR — TEXTBOOK | NATIVE (ders kitabı cümlesi → günlük konuşmadaki hali: How are you? → How is it going?, Goodbye → See you, Yes → Sure…).
  Her tabloda 6-8 satır, 20-30 sn; her satır 3 tur kontrolden geçer.
- Akış: `ELEVENLABS_API_KEY=<anahtar> python3 ses.py uret <klasör>` (tek istek) → `ONLY=0.4,9,24 python3 tahta.py <klasör> /tmp/t.mp4` ile kareye bak
  → `python3 tahta.py <klasör> ingilizceofis/reels/<NNN>.mp4 ingilizceofis/ses/muzik_akustik.mp3` (sessizlik kırpma + hız + mix içinde). Ses tekrar üretme YOK.

## (ESKİ) REELS (pipeline/reel.py + ses.py) – İKİ SES
- ÖĞRENCİ (erkek, Türkçe, hatayı yapan, "Hocam bunu nasıl söylicem?") ↔ HOCA (kadın, öğreten, kancaları kullanır). Sesler pipeline/sesler.json.
- `ingilizceofis/reels/<NNN>-<konu>/icerik.json` (örnek 001-agree): satirlar = [konuşan, ekrandaki balon, seslendirme metni, VURGU];
  VURGU = o satırda kart ile sohbet arasındaki aksiyon alanında kelime kelime fırlayan 2-4 kelimelik büyük yazı (ör. "HERKES GÜLDÜ!",
  "KATILMIYORSAM?", "AM KOYMA!"); HER satırda olmalı (Enes: sabit ekran olmasın, ölü saniye olmasın).
  kartlar = {satır_no: [İFADE, "", türkçesi|null, doğru_mu]} (okunuş alanı boş kalır); kapanis.
- Yerleşim (Enes, 11 Aralık): Instagram'ın alt yazı/kanal adı alanı (alt ~450 px) ve sağdaki ikonlar içeriği kapatır; balonlar ve kapanış ortada kalır (reel.py ayarlı).
- Kurgu: ilk satır = öğrencinin hatası + YANLIŞ mühürlü kart (kanca ilk karede). 6-9 satır, hedef 15-20 sn (en fazla ~21). 'Yazıyor…' beklemesi YOK, mesajlar arka arkaya gelir. Son satır kısa toparlama + "Kaydet".
- Seslendirme metninde İngilizce ifadeler İNGİLİZCE yazılır (hoca doğru telaffuz etsin); ekranda okunuş yok.
- Akış: `ELEVENLABS_API_KEY=<anahtar> python3 ses.py uret <klasör>` (tek istek, iki ses) → `python3 ses.py sikistir <klasör> 1.25` (Enes: 'pat pat', 15-20 sn: aralar 0,12 sn'ye iner, ses 1,25x; sesi yeniden ÜRETMEZ)
  → `python3 reel.py <klasör>/icerik.json sessiz.mp4 <klasör>/zaman.json`
  → `python3 ses.py mix <klasör> sessiz.mp4 ingilizceofis/reels/<NNN>.mp4`. Ses tekrar üretme/deneme YOK (kredi). Önce `ONLY=2,8,14 python3 reel.py ...`
  ile 3 kareye bak. Ses 0 dBFS üstüne çıkmaz (mix limiter + kontrol satırı). ElevenLabs erişilemezse Reels'i planlama, söyle.
- Anahtar sadece komut satırında; dosyaya/commit'e/mesaja ASLA. Commit öncesi `git grep -n "sk_"`.


## (ESKİ) REELS SADE DÜZEN + SAHNE
- "Ekran kaotik olmasın, göz yorulmasın, en sade şekilde en yüksek anlam": üstte TEK büyük vektörel sahne paneli (pipeline/sahne.py;
  olay örgüsü: misafir gelir, ikram, arkadaş, kafe…), altında SADECE o an konuşan tek sohbet balonu. Üst şerit, mühür, parçacık,
  vurgu kelimeleri, zoom, sarsıntı YOK. Doğru/yanlış sahne balonunun rengiyle (yeşil/kırmızı + üstü çizili) anlatılır; Türkçesi mercan hap.
- Her satırın 5. alanı sahne: {"tip": kapi|sasirma|ikram|arkadas|kafe|cevap (yenisi sahne.py'ye eklenir), "balon": İNGİLİZCE İFADE, "dogru": true/false/null,
  "tr": "türkçesi", "konusan": "ev"|"misafir"|"-"}. "kanca_ekran": ilk 2,5 sn sahnenin altında beyaz kutuda tırnaklı soru (ör. "MİSAFİRE BÖYLE Mİ DİYORSUN?").
- İLK KARE DOLU başlar: konuşma 0. saniyede başlar, önde sessizlik/efekt yok (ses.py LEAD=0); kapı açık, balon ve kanca hazır.
- Müzik: her Reels'te alttan, konuşurken kısılır (ses.py mix 4. argüman = müzik dosyası). Seçilen parça durum.json `muzik`.

## YENİ KURALLAR (Enes, 14 Aralık)
- UZUN CÜMLELİ TAHTA (phrasal verbs, örnek cümleli seriler): tablo DEĞİL, `pipeline/tahta_kart.py` (format "tahta_kart"): tahtada tek büyük kart,
  üstte ifade, altına örnek cümle (en fazla 2 satır) + Türkçesi, altta küçük liste. icerik.json/ses akışı tahta ile aynı. Örnek: reels/020b.mp4 (020'nin yeni düzeni).
  Kısa ifadeli tablolar (I play → I'll play, make/do) tahta.py tablosuyla devam.
- PASAPAROLA formatı (Enes 29 Ara: 30 Aralık'tan itibaren PAYLAŞILMAZ, yerine dizi tahmin; format arşivde kalır): `pipeline/pasaparola.py`, örnek reels/023-pasaparola-a2 (23.mp4, ~62 sn). A-Z her harfe bir kelime, Türkçe ipucu + harf kutuları
  (eş anlamlı karışmasın diye harf sayısı görünür), geri sayım, hoca sadece İngilizce kelimeyi söyler. X/Z gibi harflerde "İÇİNDE X VAR" (icinde: true).
  KANCA İSTİSNASI (Enes, 14 Ara): pasaparolada "Bunları her gün…" kalıbı KULLANILMAZ; giriş sesi sadece "İngilizce pasaparola!" (ses_giris.mp3),
  ekran kancası "İNGİLİZCE PASAPAROLA". Her harfe 3 sn düşünme süresi (THINK=3, sadece pasaparola; saniyede bir tik). 26 harfte video ~106 sn.
  Ses: ses.py uret (26 kelime + kapanış; giriş satırı varsa ses_giris.mp3 onun yerine geçer). Enes 14 Ara onayladı: İKİ GÜNDE BİR pasaparola Reels'i (bir Reels slotunda, tam A-Z, seviye sırayla A2/B1 ağırlıklı; durum.json pasaparola_son).
- DEFTER / ÇEVİRİ MANTIĞI formatı (Enes 14 Ara, referans furkanla_ingilizce "İngilizce Cümle Çeviri Mantığı" ~10 bin beğeni, 4,3 bin kayıt):
  `pipeline/defter.py`, örnek reels/024-ceviri-mantigi (024.mp4, ~24 sn). Masada spiralli defter, mavi kalem; Türkçe cümle mor el yazısı,
  hoca SONDAN başlar (ek/parça → İngilizce kelime, her çift kendi renginde altı çizilir ve alt satıra yazılır), tam cümle, kısaltma (will not → won't), yeşil kutuda son cümle.
  Kanca: aşağıdaki 16 Ara güncellemesine göre (yaygın hata merakı). Ses: ses.py uret → ses.py sikistir 1.08 (max_es 0.22) → defter.py. Enes 16 Ara: onaylı, her gün 1.
- SEVİYE: videolar seviyeye göre çeşitlenir (A1, A2, B1, B2); ekranda "SEVİYE A2" rozeti. Yoğunluk A2-B1 (kabaca 10 videonun 4'ü A2, 4'ü B1, 1'i A1, 1'i B2).
  Kelimenin seviyesi Oxford 3000/5000 CEFR etiketiyle kontrol edilir (kaynak alanına yaz). durum.json yapildi kaydına "seviye" eklenir.

## KANCA + ANLATIM GÜNCELLEMESİ (Enes, 16 Aralık – "Bunları her gün…" kalıbının ve aceleci tahtanın YERİNE)
- KANCA = YAYGIN HATA MERAKI: gerçek, yaygın bir hatayla açılır, doğrusunu merak ettirir. Örn. SES "Çoğu kişi begined der. Ama İngilizcede böyle
  bir kelime yok. Doğrusu ne?" / EKRAN "BEGINED DİYE BİR KELİME YOK"; kelime testi: "Excuse me yerine accuse me dersen özür dilemezsin, birini suçlarsın.
  Peki bu 20 kelimeyi biliyor musun?" / EKRAN "ACCUSE MI EXCUSE MU?". Hata gerçek ve doğrulanabilir olmalı ("herkes" değil "çoğu kişi"). Açıklamanın
  2. paragrafının ilk cümlesi kanca. Sayı · süre rozeti kalır. (Not: eski kalıp 006'da 27 bin izlendi; varyant B kanca_testi'nde ölçülür.)
- ANLATIM: acele yok, öğreterek ilerler. Tahtada her satır İKİ ses satırı: ipucu ("Begin, başlamak. Sonuna -ed gelmez.") + cevap ve örnek cümle
  ("Began. The movie began at nine."). icerik.json "anlatim": true → tahta.py audio_anlatim (cevap satırı başlayınca yazar). 6 satır, ~40 sn.
  Akış: ses.py uret → ses.py sikistir (1.05, max_es 0.3) → zaman.json'u silencedetect parçalarıyla KONTROL ET (ElevenLabs satır zamanları
  kayabiliyor; 16 Ara'da 1-5 sn kaymıştı, elle düzeltildi) → tahta.py. Örnek: reels/029b-duzensiz3-anlatim.
- Kelime testi temposu (2 sn) aynı kalır, sadece kanca değişir.

## DEFTER: ACELE YOK, ÖĞRET (Enes, 19 Aralık: "4 cümle 16 saniye, bu aceleci tavrı bırak, öğretmeye odaklan" – eski defter temposunun YERİNE)
- Defter videoları hızlandırılmaz (sikistir YOK) ve süreyle övünmez: kancada, rozette, açıklamada "4 cümle, 16 saniye" gibi ifade kullanılmaz.
- ÖLÜ SANİYE YOK (Enes, 19 Aralık, anlatımlı sürüm için): konuşma hızlandırılmaz ama cümle aralarında boşluk/düşünme payı bırakılmaz (~0,1 sn).
- Her cümle: Türkçesi → İngilizcesi → NEDEN öyle olduğunun kısa anlatımı (ekranda yeşil not). Son cümlede ipucu verilir.
- defter_liste.py "anlatim": true, "notlar", "parcalar"; akış: ses.py uret → parçaları satırlara say → `defter_liste.py ders <klasör>` → render. Örnek: reels/039b-daha-yet-anlatim (~32 sn).

## DEFTERDE İKİ SİSTEM (Enes, 19 Aralık: "hep aynı kalıbı kullanıp fiili değiştirmekten ziyade alternatif cümleler de üret, anlamı vermeye yönelik; bu sistem de kalsın, onu da ekle")
Gün aşırı dönüşümlü; sıradaki durum.json `defter_sistemi_sonraki`.
- A) KALIP: aynı yapı, değişen fiil (ör. 039b: I haven't … yet). Anlatım yapıyı öğretir.
- B) ANLAM: tek bir durum/duygu, 4 FARKLI cümle; her cümlenin yapısı farklıdır, aynı kalıp tekrar etmez. Kelime kelime çeviri değil, o durumda
  gerçekten ne denir. Anlatım "neden kelimesi kelimesine çevrilmez, hangi parça anlamı taşır" sorusuna cevap verir (notlar: ör. "feel like = canı istemek").
  Örnek: CANIM İSTEMİYOR → Canım istemiyor. = I don't feel like it. · Havamda değilim. = I'm not in the mood. · Başka zaman yapalım. = Let's do it
  another time. · Bugün evde kalacağım. = ? (ipucu: kalmak = stay; cevap: I'm staying home today.)
- İkisinde de: aynı görsel düzen, anlatımlı, ölü saniye yok, son cümle yorumda.

## ARKA PLAN SESİ (Enes, 19 Aralık: izleyici "arka plandaki ses çok rahatsız edici" dedi → seçimi "2 ve bazen 3")
- Varsayılan: YUMUŞAK AKUSTİK (ses/muzik_akustik.mp3). Yaklaşık her 4 Reels'te 1: MÜZİKSİZ (müzik argümanı verilmez), tercihen anlatımlı defter/tahta.
  Son müziksiz Reels durum.json `muziksiz_son`. Eski lo-fi (muzik_lofi.mp3) bir daha KULLANILMAZ.
- Karışım bütün formatlarda pipeline/karistir.py: müzik sabit ve çok kısık, konuşma susunca yükselmez; kalem/tik sesleri de kısık. Bu seviyeleri yükseltme.
- Müzik indirilemezse lo-fi'ye dönme, müziksiz üret ve söyle.

## ÜÇ TUR KONTROL (atlanamaz; Enes: "bilgileri 3er kez hem bilgi hem cümle doğruluğu olarak test et")
1. BİLGİ: her anlam/kural en az iki sözlük kaynağıyla (Oxford Learner's, Cambridge, Merriam-Webster, Collins) doğrulanır; argo/deyimde
   kullanımın güncel ve yaygın olduğu da. Kaynaklar icerik.json `kaynak` alanına. Nüans varsa (ör. "sympathetic character") hoca_not ile söyle.
2. İNGİLİZCE CÜMLE: her örnek cümle dilbilgisi olarak doğru, doğal, günlük kullanım; Amerikan/İngiliz farkı varsa belirt.
   Hiçbir yerde okunuş (Türkçe harflerle telaffuz) yazılmamış olmalı.
3. TÜRKÇE + TUTARLILIK: yazım, noktalama, kesme işareti (“agree”nin), İ/I; kanca = açıklamanın ilk cümlesi; görsel/ses/açıklama çelişmez;
   "siz" yok, "sen" var; tek okumada anlaşılır.
Düzeltme olursa o turu baştan. Üç tur temiz geçmeden yayınlama.

## GÖRSEL KONTROL
- Karuselin 5 sayfasını birleşik küçük önizlemede, Reels'in 3 karesini Read ile aç: taşma, binme, mühür yazının üstünde mi, kutu (□) karakter var mı
  (fontlarda olmayan glifler: ✓ → gibi işaretleri yazıyla değil çizimle ver).

## AÇIKLAMA (caption)
1) Kanca cümlesi (zıtlık) 2) 2-3 cümle açıklama + doğru ifadeler (okunuş yok) 3) "Kaydet, lazım olunca bak." + tek yorum sorusu
4) tam 5 hashtag: #ingilizce #ingilizceöğren #ingilizcekelimeler + 2 konuya özel. "Bio" deme; link yok.

## YAYINLAMA
1. Görseller ve Reels depoya (ingilizceofis/karusel/..., ingilizceofis/reels/...), durum.json güncelle (dosya_no, yapildi, tur_sirasi),
   commit (+ "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"), push; raw linkler 200.
2. Buffer create_post: automatic, customScheduled, dueAt +03:00; karusel {type:"post", shouldShareToFeed:true} + kısa altText;
   Reels {type:"reel", shouldShareToFeed:true}, thumbnailOffset 500.

## SON MESAJ (SendUserMessage) – KISA
Planlananlar (tür, konu, saat, kanca), kapakları ve Reels'i SendUserFile ile gönder; üç tur kontrol özeti tek satır;
TEK fikir sorusu (durum.json sorular'a ekle, cevaplanmışı sorma).

## GRAMER QUIZ formatı (Enes 22 Ara, İlayda'nın fikri)
- `pipeline/gramer_quiz.py`, örnek reels/051-gramer-quiz1 (051.mp4, ~85 sn). Tahta + kız öğretmen + KK başlık dili. Tahtada boşluklu cümle + A-D şıkları;
  hoca cümleyi okur ("Birinci soru. … ... …"), 5 sn geri sayım (tik), doğru şık yeşil + boşluğa cevap, hoca cevap + tek cümle kural, tahtada sarı kural notu.
- icerik.json: format "gramer_quiz", sorular=[{cumle (___), secenekler[4], dogru, kural}], satirlar = [kanca, (soru, cevap)*, kapanış],
  satir_araliklari = ses.mp3'te her satırın [başlangıç, bitiş] sn'si (kelime.chunks_of parçalarıyla elle eşle; ElevenLabs zamanları kayar).
- Şık kontrolü: tek doğru cevap olmalı. Başka şık da dilbilgisel olarak kurulabiliyorsa (ör. keep/remain awake) o şık değiştirilir.
- Hangi sıklıkla döneceği Enes'in kararı (durum.json sorular).

## TELAFFUZ TESTİ formatı (Enes 26 Ara: "bunu da yeni konsept yap, telaffuz testi; aydınlık ve sade arka plan" – referans hikayeli ENGLISH "Telaffuz testi", 20 kelime · 3 sn, 685 kayıt / 321 gönderim)
- `pipeline/telaffuz.py`, örnek reels/066-telaffuz1 (066.mp4, ~83 sn). Açık mavi-beyaz noktalı zemin, teal "İNGİLİZCEOFİS" hapı; giriş: kırmızı çerçeveli "TELAFFUZ TESTİ" kartı +
  "Bu kelimeleri doğru okuyabiliyor musun? / Her biri 3 saniye! / Sonra doğrusunu dinle!" + rozet (ilk kare dolu). Her kelime: "SORU n / N", seviye hapı, beyaz kartta mavi kelime,
  3-2-1 halka (tik), hoca kelimeyi söyler; yeşil "DOĞRUSU" hapı (hoparlör çizimi), okunmayan harf silikleşir + kırmızı çizgi, altında "“k” okunmaz" + Türkçe anlam; altta ilerleme noktaları.
- KANCA (Enes 26 Ara: "kanca çok kötü, kancayı birebir kopyala, tasarımı birebir kopyalama"): referansın kancası AYNEN: ses "Telaffuz testi! Bu kelimeleri doğru
  okuyabiliyor musun? Her biri üç saniye! Sonra doğrusunu dinle!" (ayrı kayıt ses_giris.mp3, 4 parça); ekranda ilk karede sadece "TELAFFUZ TESTİ" kartı, satırlar sesle
  birlikte gelir ("Bu kelimeleri doğru / okuyabiliyor musun?", "Her biri 3 saniye!", "Sonra doğrusunu dinle!"); rozet, "çoğu kişi…" girişi YOK. Tasarım bizim kalır.
  Giriş sesi eleven_multilingual_v2 text-to-speech (language_code "tr") ile tek istek: eleven_v3 diyalogda "sonra"yı "sorra" okudu (Enes 26 Ara düzeltti).
- OKUNUŞ YAZILMAZ kuralı burada da geçerli (referanstaki "Kamfırtıbıl" hapı yok); Enes onaylarsa icerik.json "okunus_goster": true + kelimeye "okunus" ile açılır (ses yeniden üretilmez).
- Telaffuz iki kaynakla doğrulanır: CMU Pronouncing Dictionary (pip cmudict) + eSpeak NG en-gb (apt espeak-ng, `espeak-ng -q --ipa -v en-gb kelime`). Kaynak icerik.json'a.
- Ses: ses.py uret (giriş + N kelime "Knife." + kapanış "Kaçını doğru okudun? Kaydet."); kapanış 2 parça olmalı (timeline n_intro = parça - N - 2). Hoca sesinin kelimeleri doğru
  söylediği yayından önce dinlenerek kontrol edilir (bu ortamda otomatik ses tanıma yok).
- Sıklık ve slot: Enes'in kararı (durum.json sorular).

## DİZİ TAHMİN formatı (Enes 29 Ara: "Çok güzel olmuş… bundan sonra her güne bir dizi videosu" – ONAYLI, HER GÜN 1; slotlar GÜNLÜK DÜZEN / GÜNCEL DÜZEN'de)
- Örnek reels/073-dizi-tahmin1 (073.mp4, ~55 sn). Türkçe kanca → 10 İngilizce ipucu (belirsizden belirgine; ilk 3 ipucu diziyi ele vermez, son 3'ü bilen herkese söyletir) → Türkçe kapanış.
  Topuzlu hoca (K2) video boyunca ekranda; üstte kendi çizimlerimiz, "kelime = Türkçesi" hapı, kelime kelime altyazı. Toplam İngilizce ~110-125 kelime, kısa ve günlük cümleler, B1.
- Kanca ve kapanış aynen kalır: "Sana bir Türk dizisini İngilizce anlatacağım. Bakalım kaçıncı ipucunda bileceksin?" / "Diziyi bildin mi? Kaçıncı ipucunda bildiğini yorumlara yaz."
- Akış: icerik.json (073'ten kopyala: ipuclari = {en, kelime, tr, sahne}; "kelime"nin ilk sözcüğü cümlede aynen geçmeli ki hap zamanında çıksın) →
  `ELEVENLABS_API_KEY=… python3 dizi_ses.py <klasör>` (3 parça, bir kez; ~320 kredi) → `ONLY=2,6,… python3 kart_dizi.py <klasör> x` ile 10 sahneye de bak (/tmp/kart_dizi_frames) →
  `python3 kart_dizi.py <klasör> reels/<NNN>.mp4 ../ses/muzik_akustik.mp3`.
- ÇİZİMLER: her ipucuna uygun sahne. Hazır olanlar: yali, aile, dugun, anne, yegen, ask, gizli, yuzuk, sofor, tv. Diziye özel sahneler <klasör>/sahne_ek.py içine yazılır
  (SAHNE = {"ad": fonksiyon(t) -> C}; C, kisi, ev, kalp hazır gelir; 860x490). Aynı on sahne her gün tekrar edilmez, her dizide en az 6 yeni çizim.
- YASAK: dizinin adı videoda ve açıklamada SÖYLENMEZ; afiş, sahne görüntüsü, logo, oyuncu/karakter benzetmesi, dizi müziği ve replik KULLANILMAZ; karakter adı geçmez.
  Cinsel şiddet, intihar, çocukla ilgili romantik konu anlatılmaz; bunun merkezde olduğu dizi seçilmez.
- Olay örgüsünün her ipucu en az bir kaynaktan (Wikipedia vb.) açılıp doğrulanır, emin olunmayan ipucu atılır. Sözcük anlamları ÜÇ TUR KONTROL'deki gibi.
- Diziler durum.json kuyruk.dizi'den sırayla; yapılan dizi tekrar edilmez (yapildi "cevap"). Son mesajda Enes'e cevabı da yaz. Açıklama: 073'ün kalıbı, cevap yok.

## YENİ FORMATLAR (Enes 1 Oca 2027: şipşak English'in iki Reels'i – "bu iki kancayı ve içeriği kopyala", "çöp adam olmasın, bizim hoca anlatsın"; KALICI format, gün/slot Enes'in kararı, durum.json sorular)
- Kanca birebir, tasarım bizim (aydınlık kart, bizim hocalar); referansın markası, karakteri (Jenny), çizimi kullanılmaz.
- A) FİİLİN 2. HALİ / GRAMER ANLATIMI (defter düzeni, kart_defter.py, K2): SES "İngilizcede fiillerin ikinci hali ne demek? Sonuna kadar izle, ezber yok!"
  EKRAN kanca_ekran "FİİLİN 2. HALİ NE DEMEK?" + rozet "SONUNA KADAR İZLE, EZBER YOK!"; icerik.json "etiket": "GRAMER" (seviye hapında ANLAM/KALIP yerine).
  4 cümle: yalın hâl örneği → düzenli 2. hal (-ed) → düzensiz 2. hal + olumsuzda didn't + yalın → son cümle yorumda. Akış defter_liste ile aynı (ses.py uret → parcalar → defter_liste.py ders → kart_defter.py).
  Örnek reels/090-fiilin-2-hali (090.mp4). Aynı kancayla sonraki konular: fiilin 3. hali, -ing hali, will/going to farkı… ("İngilizcede fiillerin üçüncü hali ne demek?").
- B) B1 HİKÂYE (dizi tahmin düzeni, kart_dizi.py, K2 hoca hep ekranda): SES "Bu hikâyeyi anlayabiliyorsan, İngilizcen B1 seviyesinde olabilir!"
  EKRAN kanca_ekran "BU HİKÂYEYİ ANLAYABİLİYOR MUSUN?" + rozet "İNGİLİZCEN B1 SEVİYESİNDE OLABİLİR"; icerik.json "sayac": "CÜMLE" (İPUCU yerine).
  10 cümle, ~115-125 kelime, B1, özgün hikâye (sonunda küçük sürpriz); kapanışta anlama sorusu ("Yaşlı adam aslında kimdi? Cevabını yorumlara yaz.", kapanis_ekran soru).
  Her cümlede bir "kelime = Türkçesi" hapı. Akış dizi tahminle aynı (dizi_ses.py → sahne_ek.py en az 6 yeni çizim → kart_dizi.py). Örnek reels/091-b1-hikaye1 (091.mp4).
- KISALTMALAR (Enes 1 Oca: 089'da ATM "a-te-me" diye okundu, video arşivlendi): kelime testi/diyalog seslerinde İngilizce kısaltmalar (ATM, ID, TV, CEO…) eleven_v3 diyalogda Türkçe harflerle okunabilir.
  Seslendirme metnine harfleri ayrı yaz ("A. T. M.") ya da o satırı eleven_multilingual_v2 + language_code "en" ile ayrı üret; ekranda kısaltma aynen kalır. Yayından önce kısaltmalı satırları özellikle kontrol et.
