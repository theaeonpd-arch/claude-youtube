# Claura Ardolf — Görsel Kilit (tüm prompt'larda birebir)

Kaynak: kullanıcının yüklediği 20 referans görsel (`images/README.md`). Görseller
**ilham** görselidir. Kilitli olan yalnız Claura'nın kendisidir (yüz, gözler, saç,
beden); takı, saç detayı ve kostüm sahneye ve yeni ilham görsellerine göre değişebilir. Ana referanslar yüz için
`portrait-neutral-blue-cardigan`, beden için `fullbody-front-signature-dress`.

## Higgsfield karakterleri (kullanıcının oluşturduğu)
| Tür | Ad | ID | Hangi modellerle |
|---|---|---|---|
| Soul Character (eğitilmiş, `soul_2`) | Claura | `c115df51-3964-4218-b1f6-c8cca274d06c` | yalnız `soul_2` (Soul V2) ve `soul_cinematic` (Soul Cinema); `generate_image` içinde `soul_id` |
| Element (`character`) | Claura | `5f95a426-c404-4739-89e7-a0c86a4b588b` | GPT Image 2.6, Nano Banana Pro/2, Seedream, Cinema Studio Image/Video, Seedance 2.0, Kling 3.0 (start_image şart); prompt'ta `<<<5f95a426-c404-4739-89e7-a0c86a4b588b>>>` |

Her iki karakter de bu klasördeki aynı ilham görselleriyle oluşturuldu (kullanıcı onayı);
yani tarif, görseller ve Higgsfield kimliği aynı kaynaktan geliyor.

### Gerçek insan (live-action) Claura — MV için ana kimlik (onaylı 2026-12-05)
Kullanıcı fotogerçekçi yüzü onayladı (portre `c0ad066e-90ec-4f6d-868b-6ed1595af437`,
"1. yüz"). Bu yüzden 16 karelik tutarlı veri seti üretildi (`images/real-dataset/`,
job ID'leri `jobs.txt`). MV ve tüm live-action işler bu kimlikle yapılır.

| Tür | Ad | ID | Hangi modellerle |
|---|---|---|---|
| Element (`character`) | Claura Ardolf (gerçek) | `10a096d9-d21f-4502-be7e-36c68ace4297` | Nano Banana Pro/2, Cinema Studio Image/Video, Seedance 2.0, Kling 3.0; prompt'ta `<<<10a096d9-d21f-4502-be7e-36c68ace4297>>>` |
| Soul Cinema (`soul_cinematic`) | — | henüz eğitilmedi (onay bekliyor) | `soul_cinematic` |

**Çil yok.** İlk portre prompt'una yanlışlıkla "faint freckles" yazılmıştı; kullanıcı
uyardı. Element görselleri rötuşla çilsiz hale getirildi (2026-12-05). Ana yüz referansı
artık `0e402755-8eb5-4a72-811e-5fc4d2a01a63` (çilsiz portre). Prompt'larda her zaman
"clear porcelain skin, no freckles" yazılır.
Element görselleri (çilsiz): 0e402755, e189648e, 4c5b3ca8, 00d388df, fe74272e, 829d8f4d
+ boy çekimleri f8d916f1, 0b3276bf.

Veri setinden 03 ve 04 (gülümseyen kareler) yüzde hafif sapma gösterdiği için Element'e
ve eğitime alınmadı. Element'te: 00, 01, 02, 07, 08, 10, 15 + onaylı portre.

Kural: Claura'nın yüzü için önce bu iki karakter kullanılır. Tek kişilik portre/still →
Soul (en sadık kimlik). Birden fazla üyenin aynı karede olduğu sahneler ve video →
Element. Referans görseller yalnızca ek stil/kostüm ilhamı olarak eklenir.

## Sabit karakter tarifi (EN, prompt için)
Claura Ardolf, a 26-year-old British-American woman, 1.68 m, slender natural
proportions; fair porcelain skin with a soft pink flush on the cheeks; soft oval face
tapering gently to the chin; fine straight nose, naturally arched dark brows, pale
rose-pink full lips resting relaxed; sky-blue eyes with a thin near-black limbal ring and
lighter radial texture inside; jet-black, thick, long voluminous wavy hair to the waist
with blue-black sheen, a few fine strands framing the face.
(Takı, örgü ve kostüm bu tarife eklenmez; sahneye göre ayrıca yazılır.)

## Sabit olan (her görünümde)
- Yüz hatları, cilt tonu ve mimik dili (`profile.md`).
- **Göz:** koyu limbal halka + açık mavi iç; gölgede gri-mavi.
- **Saç:** siyah, gür, geniş dalgalı, bele kadar.

## Esnek tercihler (ilk ilham setinden; zorunlu değil)
Kullanıcının gönderdiği yeni ilham görsellerine ve sahneye göre değişebilir,
çıkarılabilir veya yenisiyle değiştirilebilir.
- **Damla küpe:** saydam cam damla, içinde safir mavisi boncuk ("bir damla su" motifi).
- **Şakak örgüsü:** sol şakakta ince örgü (gözleri ve elmacık kemiklerini açar).
- **Sahne kostümü:** aşağıdaki siyah + saydam pastel mavi elbise.

## Sahne kostümü (ilk ilham seti)
Black long-sleeve fitted maxi dress with an asymmetric off-the-shoulder neckline; a sheer
pastel-blue organza drape curls like a breaking wave at the neckline and spirals
diagonally around the body down to the hem; black leather ankle boots with block heels.
(Siyah = mesafe, saydam pastel mavi = içindeki su/duruluk.)

## Alternatif kostümler (referanslardan)
- Siyah ince triko üst + katmanlı pliseli lacivertten açık maviye etek, gümüş hilal toka,
  diz üstü siyah çizme (sahne/performans alternatifi).
- Gündelik: krem işlemeli bluz, mavi hırka/kazak, siyah tişört, adaçayı yeşili bluz.
- Dünya yönü: saydam, inci ve peygamber çiçeği işlemeli başlıklı pelerin, krem elbise
  (el işçiliği + saydamlık — evren estetiğinin en net örneği).
- Gelgit sahnesi: krem örgü kazak, yıpranmış mavi denim önlük, kıvrık pantolon,
  bot, halat ve fener — alacakaranlık, kayalık kıyı (mood referansı; dünya henüz kesin değil).

## Renk paleti
| Rol | Renk | Hex (yaklaşık) |
|---|---|---|
| Temsili | pastel mavi | #A9C4E8 |
| Saç / kostüm | mavi-siyah | #0E1220 |
| Göz | gökyüzü mavisi | #8FB3DA |
| Vurgu | safir | #2340A8 |
| Ten / ışık | porselen, gül | #F3E6E6 / #E8A9AE |
| Zemin | lavanta-gri | #D9DAE6 |

## Stil
Yarı gerçekçi dijital illüstrasyon: ince tek tek çizilmiş saç telleri, cam gibi parlak
ten, yumuşak difüz ışık, soğuk lavanta-mavi tonlar. Huggleberry'nin 2D storybook stiliyle
asla karışmaz.

## Tutarlılık uyarıları
- Yeni ilham görseli geldiğinde takı/saç detayı/kostüm ondan alınır; yüz ve gözler aynı kalır.
- Aynı sahne veya klip içinde seçilen takı ve kostüm tutarlı kalır (çekimden çekime değişmez).
- Gülümsemede göz kısılması ve yanak toplanması olmalı; yalnız ağız gülmesi yanlış.
- Beyaz kurt sembolü henüz görselleştirilmedi; tasarım onay bekliyor.
