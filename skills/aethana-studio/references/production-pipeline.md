# Üretim Akışı

Önkoşul: üyenin `world.md` dosyası **onaylı**. Çıktılar `aethana/<üye>/<proje>/`.

## Müzik videosu (`video`)
1. `treatment.md` — tek paragraf konsept, dünyanın kuralı klipte nasıl görünür,
   karakterin kararı nerede (şarkının hangi bölümünde), son görüntü.
2. `shotlist.json` — bölüm bazlı (intro/verse/pre/chorus/bridge/outro), her çekim:
   `{"id":1,"section":"verse1","duration_s":4,"shot":"close-up","camera":"...","action":"...","world_detail":"...","image_prompt":"...","video_prompt":"..."}`
   Prompt'lar üyenin sabit görsel tanımı ve paletiyle başlar.
3. Performans / hikâye oranı: varsayılan %40 performans, %60 dünya ve hikâye.
4. `lyrics-sync.md` — sözler birebir, zaman kodları ve hangi çekime denk geldiği.
5. `metadata.txt` + `thumbnail.md` + `shorts.md` (aşağıda).

## Sinematik kısa film (`film`)
- Süre 3-12 dk. Şarkı skor/diegetik olarak kullanılabilir; tamamı söylenmek zorunda değil.
- `beats.md` — 5 beat: dünya (imkân) → istek → bedelin görünmesi → seçim → sonuç/son görüntü.
- `script.md` — az diyalog, eylemle anlatım; dünyanın kuralı açıklanmaz, gösterilir.
- `shotlist.json` — video ile aynı format.

## Shorts (`shorts`)
- Dünya teaser'ı (9-20 sn): tek kural, tek görüntü, son karede soru.
- Nakarat kesiti (15-30 sn): klipten dikey crop.
- "Bu dünyada…" değil, "o ne seçti?" merakı. İlk 1 saniyede en güçlü görüntü.
- Her Short'ta ilgili klip/film linkli (related video).

## Görsel üretim (onaylı)
1. Bakiye ve `estimate_*_cost` ile maliyet tablosu → kullanıcı onayı → üretim.
2. Önce karakter sayfası (ön/yan/tam boy) ve dünya keyframe'leri; tüm klipler bunlardan.
3. Tüm job/media id'lerini `assets.json`'a yaz. Hatalı çekimi yalnız yeniden üret.

## Yükleme paketi
- Başlık: `AETHANA – <Şarkı> (<Üye>) | Official Music Video` veya film için
  `<Film adı> | An AETHANA Short Film`. ≤ 70 karakter.
- Açıklama: 1 satır kanca (dünyanın imkânı ve bedeli), sözler (birebir, "Lyrics by Aeon PD"),
  krediler, evren playlist'i, diğer üyelerin linkleri.
- Playlist yapısı: her üyenin evreni ayrı playlist + "AETHANA – Ana Hikâye".
- YouTube "altered or synthetic content" beyanı, müzik için Content ID durumu.
- Yayınlama insan adımıdır.

## QA
- Sözler birebir mi? Kanonla çelişki var mı? Karakter tarifi tüm çekimlerde aynı mı?
- Kural bir seçim üzerinden mi anlatıldı? İmkân ve bedel ikisi de görünüyor mu?
- Diğer üyelerin dünyasından renk/stil sızıntısı var mı?
