---
name: seslendirme-temizle
description: >-
  Gerçek mikrofon/telefon seslendirme kaydını stüdyo kalitesine getirir: Resemble Enhance (yerel, CPU) ile gürültü
  temizliği ve tını onarımı, yalnız patlama (p/b/t) anlarında hedefli bas filtresi, nefes almayan cümle kesimi,
  şeffaf tepe sınırlama ve DNSMOS ile ölçülü kalite kontrolü. Ses hiçbir dış servise gönderilmez. Kullan: "seslendirmeyi
  temizle", "ses kirli/boğuk/patlıyor", "nefesleri çıkar", "kaliteli mikrofondan çıkmış gibi olsun", Shorts/video
  seslendirmesi hazırlarken. Yapay zekâ (TTS) sesi için değil; miks ve müzik için video-sound skill'ini kullan.
---

# Seslendirme temizleme

Ajan duyamaz: her adım sayı yazar. Karar sayıyla verilir, "daha iyi duyuluyor" ile değil.

## Neden bu yol (uçak videosu, 2026-12-12, DNSMOS ovrl)

| Ses | ovrl | Not |
|---|---|---|
| Ham telefon kaydı | 3.18 | |
| DeepFilterNet + sert EQ + ratio 3 kompresör + 0.8 limiter + kare kare bas kapısı | **3.14** | Hamdan kötü: tepeler ezildi, "patlama" ve "kirlilik" şikâyeti buradan |
| Resemble Enhance + bu skill'in son işlemi | **3.32** | Geminid (3.35) ve grev (3.41) referanslarıyla aynı seviye |

Ders: agresif EQ/kompresör/limiter sesi bozar. Gürültüyü model temizler; geri kalan dokunuş hafif olur.

## Kurulum (oturum başına bir kez, ~1 dk; model 681 MB)

```bash
bash ~/.claude/skills/seslendirme-temizle/scripts/kur.sh
PY=~/.cache/seslendirme-temizle/venv/bin/python; SK=~/.claude/skills/seslendirme-temizle/scripts
```

Sistem numpy 1.26 ile scipy kırık; bu yüzden ayrı venv (numpy 2, sistem torch'u). deepspeed yalnız eğitimde
gerekir, kurulum onu taklit eder. HF xet sunucusu proxy'de kapalıysa `HF_HUB_DISABLE_XET=1` (kur.sh yapıyor).

## Adımlar

1. **Ham kaydı wav'a çevir**: `ffmpeg -i kayit.m4a -ac 1 -ar 48000 ham.wav`.
2. **Metin + kelime zamanı**: Whisper medium, `word_timestamps=True`, `initial_prompt` içine metnin zor kelimeleri.
   Birden çok take varsa her cümle için en net take'i seç (kelime olasılığı < 0.6 olanlar şüpheli).
3. **İyileştir** (zaman çizelgesi korunur, ~7× gerçek zamandan yavaş):
   `$PY $SK/iyilestir.py ham.wav re.wav` (uzun dosyada yalnız gereken aralık: `... re.wav 112 124`).
4. **Son işlem**: `$PY $SK/son_islem.py re.wav temiz.wav`. Önce `olc.py` ile f0'a bak: patlama filtresi 150 Hz,
   kadın sesi (f0 ≈ 200–340) için güvenli; f0 p10 < 150 olan kalın erkek sesinde 100 Hz'e indir.
4b. **Patlama onarımı** (kayıtta pop/patlama duyuluyorsa):
   `$PY $SK/patlama_onar.py temiz.wav ham.wav onarili.wav [ofset_sn] [tavan_db=12] [patlama_db=7]`.
   Patlamayı ham kayıttan bulur (<120 Hz dalga > 0.2), o pencereyi kısar; ünsüz (t/k/p) vuruşlarını
   40 ms RMS'in `tavan_db` üstünde ileri bakışlı sınırlar. `ofset_sn` = temiz dosyanın ham kayıttaki başlangıcı.
   Uçak videosu: 5 ms tepe/50 ms RMS > 14 dB vuruş 42 → 5 (tavan 10), DNSMOS ovrl 3.31 → 3.21.
   Tavan 12: 16 vuruş, 3.23; tavan 13: 24 vuruş, 3.26. Patlama şikâyeti varsa 10 seç.
   Kök neden ham kayıtta: ağız mikrofona çok yakın. Kayıtta pop filtresi veya 15–20 cm mesafe öner.
5. **Kes ve yerleştir**: `plan.json` yaz (`kes.py` başlığındaki biçim), `$PY $SK/kes.py plan.json voice.wav`.
   - `a`/`b` = Whisper'ın ilk kelime başı / son kelime sonu (kaynak dosyanın saatinde).
   - Kenarlar ilk gerçek sessizliğe gider: sessizlikle ayrılmış nefes asla alınmaz.
   - Görüntü/animasyon sese bağlıysa her cümleye `at` ver (eski yerleşim saati); yoksa `gap` 0.22–0.35 sn.
   - Cümleler arası boşluk 0.45 sn'yi geçmesin ("geçiş uzun" şikâyeti).
6. **Ölç**: `$PY $SK/olc.py ham.wav:6:64 voice.wav`
   - ovrl ≥ 3.3 hedef; ham'dan düşükse bir şey bozuldu, geri al.
   - `nefes?` listesi boş olmalı; doluysa o saniyeleri dinlenecek yer olarak kullanıcıya söyle ya da kesimi düzelt.
   - 20–100 Hz bandı ≤ −25 dB (patlama/uğultu yok).
7. **Miks** (video-sound/miks betiğinde):
   - Sese `loudnorm` (dinamik mod pompalar) yerine sabit kazanç: `I` ölç, `volume=(-16-I)dB`.
   - Ardından şeffaf tepe sınırlayıcı: `alimiter=limit=0.7:attack=3:release=40:level=disabled`.
   - Miks sonu: `alimiter=limit=0.8:attack=4:release=60:level=disabled`. Hedef −15/−14 LUFS, true peak ≤ −1 dBFS.
   - Müzik sesin 18–24 dB altında, sidechain ile eğilir. Uçak/jet gibi efektler konuşma altında sidechain ile
     bastırılır, konuşmanın 20 dB altında kalır.
8. **Son kontrol**: bitmiş MP4'ün sesini tekrar Whisper'a ver; tüm kelimeler doğru ve olasılık ≥ 0.6 olmalı.
   Miks dosyasının bak puanı müzik yüzünden düşer; yalnız referans videoların miksiyle karşılaştır
   (geminid2 2.41, grev3 2.73, uçak 2.66).

## Kurallar

- Ses kayıtları özeldir: herkese açık repoya, dış servise (Adobe Enhance dahil) kullanıcı açıkça istemeden gönderme.
- Kelime eklenmez, çıkarılmaz; yalnız temizlik ve kesim.
- Kulakla dinlenemediği için kullanıcıya "dinledim" deme; ölçüm sonuçlarını ve dinlemesi gereken saniyeleri söyle.
- Patlama sanılan tepeleri ayırt et: `olc.py` tepe anı spektrumunda enerji 500–2000 Hz'deyse bu normal ünlü vurgusu,
  çözüm sınırlayıcıdır; < 150 Hz baskınsa gerçek patlama, çözüm `son_islem.py`.
