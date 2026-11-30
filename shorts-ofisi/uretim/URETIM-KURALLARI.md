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
- `lines.json` her satırda iki alan taşır: `tr` (altyazıda görünen, rakamlı: "13.560 kilometre") ve `say` (modele okutulan, yazıyla: "on üç bin beş yüz altmış kilometre"; "Point" yerine "Poynt", "B6" yerine "Be altı").
- Satır başına 6 çekim: 3'ü `vc_hedef.wav`, 3'ü konuya uygun ton referansı (`ref/belgesel.wav`, `ref/heyecan.wav` vb.). Seçim: Whisper doğruluğu (en iyiye 0,04 yakın olanlar) → eşin sesine benzerlik %55 + UTMOS doğallık %45 (`sablonlar/ses/prep_voice_utmos.py`).
- Bir kelime çekimlerin çoğunda bozuk çıkıyorsa cümle yeniden yazılır, zorlanmaz ("kontrollü olarak" → "bilerek", "Tazmanya'ya indi" → "Tazmanya'da yere indi", "üç ıssız ada" → "üç küçük, ıssız ada").
- Whisper rakamları yazıyla okumayı düşük puanlar; doğruluk karşılaştırması satırın kendi çekimleri arasında yapılır, mutlak değere bakılmaz.

## Görsel kaynaklar (2026-11-30 güncel)
- Gerçek hayvan ve yer fotoğrafı: önce Openverse (`--commercial`), kamu malı (PDM, CC0) tercih edilir. Fotoğraf konunun kendisi değilse kartta yazılır ("fotoğraf: aynı türden bir kuş").
- Müze görselleri: `open-museum` MCP veya Met `v1.1/search` (eski `v1/search` 2026-10-01'de kapandı).
- Eski kitap gravürleri: BHL taramaları Internet Archive'da (`collection:biodiversity`), anahtarsız.
- Harita: d3 + world-atlas (Natural Earth, kamu malı); rota gerçek değilse ekranda "ROTA TEMSİLİ".
