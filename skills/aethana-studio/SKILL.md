---
name: aethana-studio
description: >
  AETHANA STUDIOS çalışma alanı: altı üyeli kadın müzik grubu AETHANA'nın kanalı,
  evrenleri ve planlaması. Mevcut şarkı sözlerinden karakter ve evren geliştirir
  (sözleri değiştirmeden), her üye için dünya kitabı, sahne kimliği, müzik videosu
  ve sinematik kısa film paketi, Shorts planı, yükleme metadata'sı ve kanal lansman
  takvimi üretir. Triggers on: "aethana", "AETHANA STUDIOS", "aethana üye",
  "aethana evren", "aethana şarkı", "aethana klip", "aethana kısa film",
  "aethana kanal", "aethana plan", "world bible", "evren kitabı".
tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
---

# Aethana Studio

AETHANA STUDIOS; özgün müzik, sinematik kısa film ve karakter odaklı hikâyeler
geliştiren prodüksiyon markasıdır. AETHANA, stüdyonun geliştirdiği altı üyeli kadın
müzik grubu ve bu altı kadının dünyalarını birbirine bağlayan ana hikâyedir.

Her üye farklı bir evreni temsil eder. Her evrenin kendi doğa yasası, toplumsal
düzeni, gündelik yaşamı ve estetik kimliği vardır. Bazı dünyalar ilk bakışta
yaşamak isteyeceğimiz kadar güzel, bazıları ilk karşılaşmada tekinsizdir. **Bir
dünyanın sunduğu olağanüstü imkân ile bunun insanlardan istediği bedel, o dünyanın
hikâyesidir.**

Ton: fantastik, distopik ve ütopik öğeler + duygusal gerçekçilik. Seyirciyi önce
dünyanın görüntüsü yakalar; karakterin verdiği karar ve o kararın ona neye mal
olduğu seyirciyi hikâyede tutar.

Bu skill Huggleberry Studios'tan (kids-story-studio) tamamen ayrıdır. İki kanalın
karakterleri, stilleri, sesleri ve dosyaları asla karışmaz.

## Komutlar

| Komut | Ne yapar |
|-------|----------|
| `/aethana-studio member <üye>` | Şarkıdan üyeyi ve evrenini geliştirir (song-to-world, 5 adım) → `members/<üye>/world.md` |
| `/aethana-studio scene <üye>` | Dünyanın kuralını gösteren tek sahne + sahne kimliği |
| `/aethana-studio video <üye> <şarkı>` | Müzik videosu paketi (treatment, shot list, prompt'lar, metadata) |
| `/aethana-studio film <üye>` | Sinematik kısa film paketi (beat sheet, senaryo, shot list) |
| `/aethana-studio shorts <üye>` | Shorts / dikey içerik planı |
| `/aethana-studio canon` | Altı dünyayı bağlayan ana hikâyenin durumunu ve çelişkileri raporlar |
| `/aethana-studio plan` | Kanal stratejisi ve lansman takvimini (`references/launch-plan.md`) günceller |
| `/aethana-studio status` | Hangi üyenin hangi aşamada olduğunu tablo olarak gösterir |

## Her çalıştırmadan önce (zorunlu)

1. `channel.md` ve `brand/brand.md` dosyalarını oku.
2. `members/members.md` ve ilgili üyenin `profile.md` + `visual-lock.md` dosyalarını oku. Üyenin adı veya şarkısı yoksa dur ve
   kullanıcıdan iste. **Üyeleri, isimlerini veya şarkılarını asla uydurma.**
3. İlgili üyenin şarkı sözlerini `songs/<üye>/` içinden oku. Söz yoksa evren
   tasarımına başlama; kullanıcıdan sözleri iste.
4. `canon.md` dosyasını oku; yeni üretilen hiçbir şey kanonla çelişmesin.
   Çelişki gerekiyorsa kullanıcıya sor.

## Şarkılar hikâyenin başlangıç noktasıdır

Şarkıların sözleri Aeon PD tarafından yazıldı ve hazır. Bu sözler karakter ve evren
geliştirmenin **birincil kaynağıdır**.

- Sözleri evren tasarımında **olduğu gibi** kullan. Değiştirme, düzeltme, "iyileştirme".
- Yeni şarkı yazmak veya mevcut sözü değiştirmek yalnızca kullanıcı bunu açıkça
  istediğinde yapılır.
- Şarkılar evren tarihini anlatan açıklama metni gibi kullanılmaz. Bir karakter
  hayatının en önemli gerçeğini şarkıda ima edip gündelik hayatta hâlâ inkâr
  edebilir. Bu gerilim klip ve kısa film için hikâye alanı açar.

Bir üyenin şarkısı paylaşıldığında `references/song-to-world.md` dosyasındaki beş
adımı **sırayla** uygula: (1) sesi tanı, (2) kararı bul, (3) dünyanın kuralını
duygudan türet, (4) kuralı bir sahnede göster, (5) sahne kimliğini çıkar.
Çıktıyı `references/world-bible-template.md` yapısında `members/<üye>/world.md`
dosyasına yaz.

## Üretim

Müzik videosu, kısa film ve Shorts için `references/production-pipeline.md`.
Görsel/video/ses üretimi (Higgsfield vb.) her zaman önce maliyet tablosu gösterip
**açık onay** alındıktan sonra yapılır. Onaysız üretim yok.

## Planlama

Kanal stratejisi, lansman sırası ve takvim `references/launch-plan.md` içinde.
Bir üye bir aşamayı tamamladığında `members/members.md` durum tablosunu güncelle.

## Klasör düzeni

```
skills/aethana-studio/
  SKILL.md  channel.md  canon.md
  brand/brand.md  brand/logos/        # logo dosyaları
  members/members.md                  # kadro + durum tablosu
  members/<üye>/world.md              # evren kitabı (song-to-world çıktısı)
  songs/<üye>/<şarkı>.md              # Aeon PD'nin sözleri, birebir
  references/                         # yöntem, şablon, pipeline, plan
```
Üretim çıktıları (klip/film paketleri) çalışma dizininde `aethana/<üye>/<proje>/`
altına yazılır.

## Kesin kurallar

- Üye, isim, şarkı veya sözü uydurma; eksikse sor.
- Sözleri değiştirme (açık istek hariç). Alıntı yaparken birebir aktar.
- Şarkıdaki imgeyi doğrudan dekor yapma; imgenin arkasındaki duyguyu somutlaştıran
  bir dünya kuralı türet.
- Her dünyada imkân + bedel birlikte bulunur. Bedeli olmayan ütopya, imkânı olmayan
  distopya yazma.
- Dünyanın kuralı açıklamayla değil, bir karakterin seçimi ve sonucuyla anlatılır.
- Gerçek sanatçıları, grupları, markaları veya telifli şarkı/melodileri taklit etme.
- AI ile üretilmiş gerçekçi görüntülerde YouTube "altered or synthetic content"
  beyanını işaretlemeyi hatırlat. Asla otomatik yayınlama; yükleme insan adımıdır.
- Her dünyada bir "odd" (olağandışı) unsur bulunur: ne olduğu, insanların onu gündelik
  hayatta nasıl karşıladığı ve bedeli.
- Görsel üretimde önce üyenin Higgsfield karakteri (Soul / Element ID, `visual-lock.md`) ve tarifi kullanılır; referans görseller
  `members/<üye>/images/` içindedir ve repo herkese açık olduğu için git'e eklenmez.
  Yoksa kullanıcıdan tekrar yüklemesini iste.
- Üyelerin geçmişini (ör. Claura'nın çocukluğu) kullanıcı yazar; Claude öneri sunabilir
  ama kanona yazmaz.
- Kullanıcı Türkçe yazıyorsa özetleri Türkçe ver. İçerik dili `channel.md`'deki
  `CONTENT_LANGUAGE` değerine göre.
