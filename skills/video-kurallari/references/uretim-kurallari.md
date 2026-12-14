# Üretim kuralları (2026-11-27'den itibaren her video için)

## Görsel araştırma
- Her video için konuya ait gerçek kaynaklar taranır: ansiklopedi, makale, müze ve kütüphane arşivleri, kamu kurumu sayfaları.
- Yalnızca kamu malı (PD) veya açık lisanslı (CC BY, CC BY-SA) görsel kullanılır. Lisans, dosyanın Wikimedia Commons sayfasından (`action=raw`) okunarak doğrulanır.
- Öncelikli kaynaklar: Wikimedia Commons, ABD kamu kurumları (USGS, NOAA, NPS, NASA; PD-USGov), 1930 öncesi eserler (ör. Biodiversity Heritage Library levhaları).
- Ekrana kaynak yazısı konmaz (görüntüyü bozuyor, kullanıcı kararı 2026-11-27). Bilgi kaynakları ve görsel atıfları (yazar, lisans; CC BY-SA için zorunlu) yalnızca video açıklamasına yazılır.
- Telifli belgesel klibi, stok video veya yapay zekâyla gerçek gibi gösterilen hayvan kullanılmaz. Kendi çizimimiz ana görseldir; gerçek görsel destek kartı olur.
- Ağ notu: Commons API'si bu ortamda sık sık 429 verir. Dosyayı doğrudan `upload.wikimedia.org/wikipedia/commons/<md5[0]>/<md5[:2]>/<Ad>` yolundan indirmek çalışır.

## Türkçe metin (seslendirme ve altyazı)
- Yazım TDK Yazım Kılavuzu'na göre yapılır: kesirler ayrı yazılır ("üçte iki"), özel ada gelen ek kesme işaretiyle ayrılır ("Kuzey Amerika'da"), "hâlâ" düzeltme işaretiyle yazılır.
- Cümleler devrik kurulmaz; özne başta, yüklem sonda olur. Soru cümleleri doğal konuşma sırasını korur.
- Yabancı terimler TDK sözlüğündeki biçimiyle yazılır (glikoz, antifriz). Bilimsel ad italik ve Latince kalır (Rana sylvatica).
- Seslendirmede zor kelimeler (j, ğ, uzun ünlüler) için ek çekim yapılır, Whisper ile kontrol edilir. Kötü okunan kelime varsa cümle yeniden kurulur.
- sozluk.gov.tr bu ortamdan erişilemiyor. Şüpheli kelimede web araması ve Yazım Kılavuzu kuralı ile karar verilir.

## Ses efektleri
- Gerçek kayıt ses efektleri önce Openverse'ten aranır (`openverse` yeteneği, `ov.py audio "<ses>" --commercial`). Kaynaklar: Freesound, Wikimedia Commons ve diğerleri.
- Yalnızca ticari kullanıma izin veren lisanslar: CC0, kamu malı, CC BY, CC BY-SA. NC ve ND lisanslar kullanılmaz.
- Her sesin kaynak satırı (`<id>.credit.txt`) video açıklamasına eklenir; ekrana yazılmaz.
- Openverse'te uygun ses yoksa ya da kota doluysa earshot ile ses üretilir.

## Seslendirme akışı (2026-11-30 güncel)
> Kapsam (2026-12-14): Yalnız ses yapay olarak üretildiğinde geçerli. Kullanıcının verdiği gerçek kayıtta uygulanmaz.
- `lines.json` her satırda iki alan taşır: `tr` (altyazıda görünen, rakamlı: "13.560 kilometre") ve `say` (modele okutulan, yazıyla: "on üç bin beş yüz altmış kilometre"; "Point" yerine "Poynt", "B6" yerine "Be altı").
- Satır başına 6 çekim: 3'ü `vc_hedef.wav`, 3'ü konuya uygun ton referansı (`ref/belgesel.wav`, `ref/heyecan.wav` vb.). Seçim: Whisper doğruluğu (en iyiye 0,04 yakın olanlar) → hedef sese benzerlik %55 + UTMOS doğallık %45 (`sablonlar/ses/prep_voice_utmos.py`).
- Bir kelime çekimlerin çoğunda bozuk çıkıyorsa cümle yeniden yazılır, zorlanmaz ("kontrollü olarak" → "bilerek", "Tazmanya'ya indi" → "Tazmanya'da yere indi", "üç ıssız ada" → "üç küçük, ıssız ada").
- Whisper rakamları yazıyla okumayı düşük puanlar; doğruluk karşılaştırması satırın kendi çekimleri arasında yapılır, mutlak değere bakılmaz.

## Görsel kaynaklar (2026-11-30 güncel)
- Gerçek hayvan ve yer fotoğrafı: önce Openverse (`--commercial`), kamu malı (PDM, CC0) tercih edilir. Fotoğraf konunun kendisi değilse kartta yazılır ("fotoğraf: aynı türden bir kuş").
- Müze görselleri: `open-museum` MCP veya Met `v1.1/search` (eski `v1/search` 2026-10-01'de kapandı).
- Eski kitap gravürleri: BHL taramaları Internet Archive'da (`collection:biodiversity`), anahtarsız.
- Harita: d3 + world-atlas (Natural Earth, kamu malı); rota gerçek değilse ekranda "ROTA TEMSİLİ".

## Freesound (2026-11-30)
- API: `https://freesound.org/apiv2/search/text/?query=...&filter=license:"Creative Commons 0"&fields=id,name,license,username,duration,previews`. Anahtar ortamın Network secrets kaydında; proxy ekler, koda yazma.
- Önizleme indirme (`cdn.freesound.org/previews/...-hq.mp3`) `Referer: https://freesound.org/` başlığı ister; yoksa 403.
- Yeni kaydedilen anahtar ilk dakikalarda ara sıra 403 verebilir; bir dakika bekle, tekrar dene.
- Lisans: CC0 tercih. CC BY ise açıklamaya "ses adı — kullanıcı (Freesound), lisans" yaz.

## Pixabay (2026-11-30)
- Anahtar `PIXABAY_API_KEY` ortam değişkeninde; koda yazma, sohbete basma.
- Foto: `https://pixabay.com/api/?key=$PIXABAY_API_KEY&q=...&image_type=photo&orientation=vertical&safesearch=true`
- Video: `https://pixabay.com/api/videos/?key=$PIXABAY_API_KEY&q=...`
- Pixabay lisansı: ücretsiz ticari kullanım, atıf zorunlu değil; yine de açıklamaya "Görsel: kullanıcı / Pixabay" yaz. Tanınır kişi/marka içeren görselleri kullanma.
- Hotlink yok: dosyayı indir, projeye koy.

## Seslendirme metni dil yapısı (2026-12-08, viral bilgi Shorts analizi)
> Kapsam (2026-12-14): Yalnız metni Claude yazdığında ya da kullanıcı düzeltme istediğinde geçerli. Kullanıcının verdiği metin olduğu gibi kullanılır.
İncelenen: Zack D. Films (How Stitches Work 255M, McFlurry Spoon 167M, Ancient Armor 157M), Kurzgesagt (Kitchen Antimatter, Coin-Sized Black Hole), Veritasium (Green Rope 52M, Black Holes 33M) dökümleri.
Kanalımızın kuralı: hitap, soru, alıntı, diyalog yok. Global videolardaki "you" yerine genel özne kullanılır ("insan", "bir usta", "çoğu kişi").
1. Giriş (0–4 sn) — dört kalıptan biri, giriş cümlesi yok ("bugün", "merhaba" yok):
   a. Beklentiyi kıran iddia: "Mutfaktaki bir şey her saat antimadde yayar."
   b. Yaygın inanç + düzeltme: "Çoğu kişi X sanır. Ama..."
   c. Senaryo: "Bir madeni para büyüklüğünde kara delik ortaya çıksaydı..."
   d. Doğrudan süreç: "Dikiş atıldığında doktor..."
2. Bağlam (1–2 cümle): Kancayı anlamak için gereken en az bilgi. Hemen sonra.
3. Kırılma: "Ama", "Oysa", "Bunun yerine" ile beklentinin tersi. Videonun asıl bilgisi burada.
4. Kanıt: Somut sayı ve görülebilir ayrıntı (360 miligram, 75 dakikada bir, gram başına 25 milyar dolar).
5. Tırmanma: "Üstelik", "Sonra", "Bu yetmezmiş gibi" ile sonuç büyür.
6. Kapanış: Uzun özet ve veda yok. Son cümle kancaya döner ya da kuru bir espriyle biter (döngü).
Dil: Kısa cümle (4–12 kelime), etken çatı, şimdiki ya da geniş zaman tercih, tek cümlede tek bilgi, teknik terim hemen açıklanır. Süre 40–60 sn, 90–140 kelime.

### Türkiye'deki viral bilgi Shorts'larından eklenenler (2026-12-08)
İncelenen: Evrim Ağacı (İnsan bebekleri neden aciz 5,3M; Pil yutarsanız 3,8M; 1 kilo demir 3,6M; Türkiye'nin adı 3,5M), Barış Özcan (InSight'ın son nefesi 7,3M), "Tarihin en kısa savaşı", "Uluburun: bisküvi sandı", "Kleopatra piramidi gördüğünde" dökümleri.
1. Zaman-yer açılışı (ad cümlesi): "1982. Kaş açıkları." / "Yıl 1896. Zanzibar." Tarih ve hikâye videolarında kancadan hemen sonra sahneyi kurar.
2. Hikâyede geniş zaman: "Süngerci plakaları görür ve kaptanına anlatır." Olay canlı ve yakın hissedilir.
3. Doğrulayan kısa cümle: Şaşırtıcı iddiadan sonra "Şaka değil." gibi 2-3 kelimelik onay.
4. Türkçeye özgü bağlaçlar: "Yani" (sonucu açar), "İşte" (asıl cevabı verir), "Üstelik / Bu da yetmezmiş gibi" (tırmanma), "Ama asıl sürpriz..." (en iyi bilgi sona yakın saklanır).
5. Türkiye bağlantısı: Konunun Türkiye'yle ilgisi varsa sona yakın verilir ("Bugün bu mühür Mısır'da değil, Bodrum'da."). Güçlü bir kapanış olur.
6. Ölçekli karşılaştırma: "Kleopatra piramide, bizim Kleopatra'ya baktığımızdan daha uzaktan baktı." Rakamlar somut ve kıyaslı verilir.
7. Kapanış: Tek cümlelik özdeyiş ya da benzersizlik vurgusu ("...bilinen tek mührü olarak.", "Basit ama etkili.").
8. Kullanmadıklarımız: "Yorumlara yaz", "öyle değil mi?", anlatıcının kendini gösterdiği şakalar ve alıntılı diyalog. Kanal kuralı: hitap, soru ve diyalog yok.

## Ekranda kaynak yazısı yok (kesin kural, 2026-12-09)
- Videoların üzerine hiçbir kaynak, fotoğrafçı, lisans, "Gerçek fotoğraf: …" ya da "Temsili görsel" yazısı eklenmez. Bütün atıflar yalnızca YouTube açıklamasına yazılır.

## Kanal adı ve bitiş kartı (2026-12-10)
- Kanalın adı **Kainatname** (@kainatname). Eski ad ZihinLab artık kullanılmaz.
- Her videonun sonunda bitiş kartı: "Kainatname" yazısı, beyaz BEĞEN ve kırmızı ABONE OL butonları. Kart son cümleden 0,3 sn sonra açılır, butonlar +1,6 ve +2,4 sn'de nabız atar.
- Kanal açıklaması: `kanal/kanal_aciklamasi.md`.

## Fon müziği (2026-12-10)
- Konuya uygun gerçek kayıt seçilir (Mısır konusu için Mısır ezgisi gibi). En uygun olan seçilip doğrudan eklenir; kullanıcı onayı beklenmez (2026-12-14).
- Müzik sesin 19 dB altında, 120 Hz–7 kHz bandında; konuşmada ayrıca kısılır. Arka planda rahatsız etmemeli.
- Kaynaklar: incompetech.com (Kevin MacLeod, CC BY 4.0, künye açıklamaya), Mixkit (künye gerekmez). ccMixter'ın çoğu NC lisanslı, kullanılmaz. Freesound bu ortamdan 403 veriyor.
- Künye ekranda değil, yalnızca YouTube açıklamasında.

## Uzay görselleri: ESA, ESA/Hubble, ESA/Webb (2026-12-11)
- Ağ izni var: `www.esa.int`, `esahubble.org`, `cdn.esahubble.org`, `esawebb.org`, `cdn.esawebb.org`.
- ESA/Hubble ve ESA/Webb görselleri CC BY 4.0. Kredi açıklamada: "ESA/Hubble & NASA" ya da "ESA/Webb, NASA & CSA" ve görsel sayfasındaki adlar.
- esa.int görsellerinin çoğu CC BY-SA 3.0 IGO. Her görselin sayfasındaki lisans satırı okunur; "ESA standard licence" yazanlar kullanılmaz.
- Dikey hazır boy: `https://cdn.esahubble.org/archives/images/wallpaper_mobile_uhd/<kimlik>.jpg` (Webb için cdn.esawebb.org aynı yol). Yatay büyük boy: `.../large/<kimlik>.jpg`.
- Kimlik görsel sayfasının adresinde: `esahubble.org/images/heic1501a/` için `heic1501a`.
