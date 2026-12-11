# "Come into Light": Animasyon MV ve Resmi Fragman Planı

> Kullanıcı kararı (2026-12-11): **ikisi birden**. Klip, boyalı animasyon film
> görünümüyle yeniden yapılacak, yayından önce de bir **resmi fragman** çıkacak.
> Format referansı: VALORANT "OPERATION NIGHTFALL // Official Trailer" (Riot × Fortiche,
> The Game Awards 2026). Oradan yalnızca **format** alınıyor: animasyon film dili,
> fragman yapısı, galası olan bir yayın. Arcane'den, VALORANT'tan ya da Fortiche'nin
> imza unsurlarından hiçbir karakter, mekân, logo, tipografi veya kare kopyalanmaz.
> Görsel dil AETHANA'ya özgü kalıyor (moodboard, perde paleti, maske motifi).
> `treatment.md` hikâye, kurallar ve perde yapısı için geçerliliğini koruyor.
> Bu dosya yalnızca **görünümü** ve **yayın paketini** değiştiriyor.

## 1. Animasyon stil kılavuzu (özgün)
- **Teknik görünüm:** 3B formlar üzerine elle boyanmış dokular. Fırça izi görünen
  ışık ve gölge. Yüzlerde hafif çizgi vurgusu. Kareler resim gibi duruyor, hareket
  ise sinematik ve ağırlıklı.
- **Claura:** Stilize ama tanınır: aynı yüz yapısı ve aynı saç. Çil yok, küpe yok.
  "Nefes kesen güzellik" animasyonda da korunur: yumuşak, gurur okşayan ışık ve büyük,
  ışıltılı gözler. Karikatür oranlarına gidilmez.
- **Renk:** Perde paleti aynen kalır (`build_shotlist.py` → `GRADE`). 1. perde
  moodboard kadar canlı ve tatlı, 4. perde ateş ve gece.
- **Kostüm ve topluluk kuralları aynen geçerli:**
  - Tül elbise: pudra mavisinden beyaza.
  - Topluluk: 1. perdede renkli şifon, 2. perdeden sonra krem keten, 3. perdede maskeler.
  - Ziyafet: tek dev masa, Claura masanın arkasında sandalyede.
  - Metaforlar: bal = ışık, ağlamak = ortak duygu.
- **Yasaklar:** maypole yok, vadi adı yok, Red Velvet "Cosmic" benzerliği yok, Arcane
  ya da VALORANT'a özgü motif yok.

## 2. Karakter tutarlılığı: önce model sayfası
Tutarlılık animasyonda yeniden kurulur. Sıra kesindir, bir adım onaylanmadan
sonrakine geçilmez:
1. **Claura animasyon model sayfası:** önden, 3/4, profil ve 4 ifade (huzur, şefkat,
   esrime, teslimiyet). Kaynak: gerçek yüz referansları
   (`0e402755…`, `e189648e…`) ve Element `10a096d9…`. 2–3 varyant üretilir,
   kullanıcı birini seçer.
2. Seçilen sayfa yeni bir Element olur: **"Claura Ardolf (animasyon)"**.
3. Topluluk için de bir model sayfası çıkarılır: 3 kadın tipi ve perde kostümleri.
   Maske de aynı stile çevrilir (`a05af439…` temel alınır).

## 3. 48 karenin dönüştürülmesi
- Onaylı her v3 karesi (`assets.json` → `keyframes_v3_2026-12-06`) **temel görsel**
  olarak kullanılır ve edit komutuyla stile çevrilir: "bu kareyi boyalı animasyon
  stiline çevir; kompozisyonu, kostümü ve kişileri koru". Böylece onaylı kompozisyon,
  kostüm geçişleri ve masa düzeni korunur. Model sayfası ikinci referans olarak eklenir.
- Kalite kontrol süreci aynı: her kare yüz, kostüm ve komşu karelerle karşılaştırılır.
  Kayan kare düzeltilir.
- Önce **5 ana kare** (her perdeden bir tane: 05, 08/10, 34, 41, 49) dönüştürülür
  ve onaylanır. Ardından kalan 43 kare dönüştürülür.

## 4. Resmi fragman (~80 sn, 21:9)
Fragmanın amacı merak uyandırmak. Final sahnesini (Claura'nın kameraya bakan gözleri)
ve "Nothing." anını **göstermez**.

| # | Süre | Ses | Görüntü | Ekran yazısı |
|---|---|---|---|---|
| F1 | 0:00–0:06 | Rüzgâr, uzak kahkaha, tek piyano notası | Siyahtan açılış. Tül etek, çıplak ayak, çimen (kare 01). | — |
| F2 | 0:06–0:12 | Ses kesilir | Siyah | **AETHANA STUDIOS PRESENTS** |
| F3 | 0:12–0:30 | Şarkının intro ve kıta 1'i (sözler değişmeden) | 1. perde: çiçek taçlı kadınlar, ziyafet masası, ilk dans. Sıcak, güven veren kesmeler. | **"Here, no one hurts alone."** |
| F4 | 0:30–0:36 | Ani sessizlik | Masa bir anda donar, herkes Claura'nın ifadesini taklit eder (kare 10). | — |
| F5 | 0:36–0:40 | Derin bir nefes | Siyah | **"Every feeling is shared."** |
| F6 | 0:40–1:02 | Nakarat yükselişi, giderek hızlanan kurgu | 2–4. perde: altın ışık, maskeler, alev aktarımı, dev ateş, esrik dans. Kesmeler 1 sn'nin altına iner. | **"Even the ones you want to keep."** |
| F7 | 1:02–1:06 | Kesik, sonra kalp atışı | Saçındaki çiçek kendiliğinden büyür (makro). | — |
| F8 | 1:06–1:12 | Sessizlik | Siyah: **C L A U R A** (isim kartı tipografisi) | — |
| F9 | 1:12–1:20 | Son akor | Logo: **( CLAURA ) · I / VI**, ardından **COME INTO LIGHT** ve **PREMIERE · [tarih]** | — |

- Ekran yazıları özgün slogan cümleleri. **Şarkı sözü değiller**, sözlere dokunulmaz.
  Kesin metinler kullanıcı onayıyla belirlenecek.
- Görüntülerin çoğu MV kliplerinden kesilir, ek üretim gerekmez. Fragmana özel 3 çekim
  üretilir: F1'in yavaş açılışı, F7'deki çiçek makrosu ve F6 için 1 adet hızlı geçiş.

## 5. Yayın paketi (önerilen takvim)
- **T-14 gün:** Fragman, YouTube'da ve Shorts'ta (9:16 kesim) yayınlanır. Klibin
  YouTube Premiere sayfası açılır.
- **T-7 gün:** 3 adet Shorts teaser: masa donması, maskeler, ateş.
- **T-0:** MV, YouTube Premiere olarak yayınlanır. Canlı sohbet açık. Fragmandaki
  "I / VI" bir sonraki üyeye işaret eder.
- Tüm videolarda "altered or synthetic content" beyanı işaretlenir.
- Hiçbir şey otomatik yayınlanmaz.

## 6. Maliyet (Higgsfield, tahmini)
| Kalem | Kredi |
|---|---|
| Model sayfaları: Claura 3 varyant, topluluk, maske | ~16 |
| 5 ana karenin dönüşümü ve tekrarlar | ~16 |
| Kalan 43 kare ve ~%30 tekrar | ~112 |
| MV videoları (Kling 3.0 + Seedance 2.0, tekrarlar dahil) | ~1.040 |
| Fragmana özel 3 çekim | ~70 |
| **Toplam** | **~1.250** |

**Engel (2026-12-11):** Higgsfield bakiyesi **20,41 kredi**. Bu tutar model sayfası
aşamasına (~16) ancak yetiyor. Tüm iş için kredi yüklenmesi gerekiyor.

## 7. Sıradaki adımlar
1. Kredi kararı (yükleme).
2. Claura animasyon model sayfası, 3 varyant. Kullanıcı birini seçer.
3. 5 ana kare dönüştürülür ve onaylanır, ardından 43 kare.
4. Video aşaması. Fragman, MV klipleri hazır olunca kurgulanır.
