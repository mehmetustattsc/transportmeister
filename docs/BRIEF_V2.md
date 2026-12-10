# Transportmeister — Brif v2 (8 Aralık 2026)

Kaynak: Mehmet'in "Transportmeister – Tasarım Temeli" dokümanı. Bu brif `docs/UNITY_PLAN.md` dosyasının yerini almaz; ana döngüyü değiştirdiği yerlerde onun önüne geçer. Kullanıcıyla her zaman Türkçe konuşulur.

## 1. Ne değişti

Eski döngü şuydu: sipariş seç → yükleme bulmacası → teslimat.
Yeni döngü kanıtlanmış "bulmaca + meta" formülünü izliyor (Chrome Valley Customs, Turbo Match, Tasty Travels):

**Bölüm = bir kargonun hazırlanıp yola çıkması**
1. **Kargo hazırlama bulmacası:** Oyuncunun vaktinin çoğu burada geçer. Oyunun en parlak ve en tatmin edici kısmı burası olmalı.
2. **Bölüm sonu yükleme:** Mevcut yükleme mekaniği olduğu gibi kalır. Kısa ve kolay, bir bulmaca değil, ödül anı: kutular kasaya "tık" diye oturur, kapı kapanır, kamyon yola çıkar.
3. **Harita:** Kazanılan para burada görünür bir şeye dönüşür: şube, araç, şoför.

**Ağır Yük bölümleri:** 5–10 bölümde bir gelir. Burada tam yükleme bulmacası oynanır ve oyunun imzası olur: Tetris şekilleri, katlar, durak sırası, sağa sola kaydırma, ekspres.

**Kural:** İlk saatlerde oyun sade kalır. Oyuncu az düşünüp çok ödül görür, derinlik zamanla açılır.

## 2. Kargo hazırlama bulmacaları (YENİ — prototiplenecek)

İki mekanik sırayla açılır. İlk bölümler A, ardından B gelir; sonra ikisi karışık devam eder.

### A) Patlat ve ortaya çıkar (blast)
- Izgara yaklaşık 7×9. Hücrelerde renkli/şekilli yük parçaları var: bant, şişe, oyuncak, meyve kasası gibi. Taşımacılık temalı, net okunan 4–5 tür.
- Aynı türden **en az 2 komşu** parçaya dokunulunca grup patlar. Üstteki parçalar aşağı düşer, yenileri yukarıdan gelir.
- **Hedef:** Bazı hücrelerin arkasında karton koliler saklı. Koliye komşu bir grup patlayınca koli açığa çıkar ve "hazırlanan kutular" tepsisine uçar. Bölüm hedefi: X koliyi Y hamlede topla.
- **Güçlendiriciler:** 5+ grup roket yapar, 7+ grup bomba, 9+ grup forklift (aynı türün hepsini toplar). Basit tutulsun, en az 2 tane.
- **Kaybetme:** Hamle biter. Seçenekler "+5 hamle" (ileride reklamla) ya da yeniden dene. Ceza hafif olsun.

### B) Birleştir ve paketle (merge)
- Tahtada eşya basamakları var: bant → küçük paket → koli → büyük koli → palet.
- Aynı basamaktaki iki eşya sürüklenip birleştirilince bir üst basamak olur.
- Tahtanın kenarında bir **üretici** var (depo rafı). Dokundukça en alt basamaktan eşya verir. Dokunma hakkı bölüme göre sınırlı.
- **Hedef:** Siparişte istenen eşyaları üret, örneğin "2 koli + 1 palet". Bitince tepsiye uçarlar.
- Enerji sistemi yok, sadece bölüm içi limit.

### Ortak kurallar
- **Veri odaklı:** Bölümler `data/levels/*.json` dosyalarında tanımlanır (tür, ızgara, hedefler, hamle/limit, ödül). Koda gömülmez. Kolaydan zora 20 bölüm hazırlanır: 1–10 blast, 11–15 merge, 16–20 karışık. 8. ve 16. bölümler Ağır Yük olur.
- **Bölüm ödülü:** Teslimat parası, mevcut `Economics` hesabıyla. Kusursuz bitiriş (az hamle) bonus verir.
- **Hazırlanan kutular:** Bölüm sonunda bu kutular yükleme ekranına gelir. Normal bölümde kasaya sığacak kadar, kolay. Ağır Yük bölümünde tam bulmaca.
- **Öğretici:** İlk blast ve ilk merge bölümünde oyun kendini oynatarak gösterir. Hedef kitle deneyimli mobil oyuncu, öğretici kısa olsun.

## 3. Görsel ve his brifi

**Hedef:** Chrome Valley Customs / Turbo Match kalitesi. Görsel dil şöyle:
- Kuşbakışı, yumuşak ışıklı, oyuncak gibi 3D.
- Parlak ve doygun renkler, kalın hatlı ve tombul objeler.
- Tek dokunuşla oynanan kontroller.

**Bulmaca ekranı:**
- Parçalar parlak ve "şekerleme" gibi.
- Patlayınca küçük parçacık efekti ve hafif ekran sarsıntısı. Düşerken hafif esneme (squash-stretch).
- Kombo olunca ses perdesi yükselsin.
- Koli açığa çıkınca tepsiye kavisli bir uçuşla gitsin, tepside "tık" diye otursun.

**Yükleme ödül anı:**
- Kutular sırayla kayarak yerine otursun.
- Kapı kapanma animasyonu, motor sesi, kamyonun kadrajdan çıkışı.
- Sonra para sayacı sayarak artsın.

**Harita:**
- Mevcut low-poly harita kalır.
- Yeni şube açılınca bina "pop" diye büyüyerek belirsin.
- Teslimatta şehrin üstünde "+€" baloncuğu çıksın.

**Arayüz:**
- Kalın yuvarlak düğmeler, basılınca içe çöksün.
- Tek ve okunaklı bir oyun yazı tipi (ücretsiz Google Fonts lisanslı). İkon tabanlı göstergeler.

**Kaynaklar ve kısıtlar:**
- Ücretsiz CC0 paketler kullanılır (Kenney: modeller, sesler, UI). Ücretli paket satın alınmaz.
- Parlaklık için URP post-processing kullanılır: bloom, renk düzeltme, yumuşak gölge.
- iPhone Safari WebGL'de akıcı çalışmalı: düşük çokgen, az ışık.

**Referanslar:**
- Chrome Valley Customs: https://apps.apple.com/app/id6444042518
- Load It!: https://apps.apple.com/mx/app/load-it/id6748239267

## 4. Mimari (etkinliklere hazır)

- `LevelDefinition` (JSON) + `LevelRunner` + bulmaca türüne göre modüller: `BlastPuzzle`, `MergePuzzle`, `LoadingPuzzle`. Yeni bulmaca türü eklemek yeni bir modül eklemek kadar kolay olmalı.
- Basit bir `EventDefinition` iskeleti kurulur (henüz içerik yok): zaman aralığı, özel bölüm listesi, ödül. Örnekler: Noel pazarı teslimatları, Oktoberfest, haftalık yarış.
- Kayıt sistemi, çevrimdışı kazanç, garaj, şoför ve şubeler aynen korunur.
- Bütün sayılar `balance.json` ve `levels/*.json` dosyalarında tutulur.

## 5. Çalışma sırası

0. **Açıklar:**
   - Bütün yerel değişiklikleri `transportmeister-unity` reposuna gönder.
   - iPhone Safari'deki "EncodingError: Decoding failed" ses hatasını düzelt: iPhone'un çözebileceği ses formatı kullan, ses yüklenemezse oyun durmasın.
   - Unity reposu gizli (private) olmalı. Değilse Mehmet'e söyle.
1. **Blast prototipi:** Önce gri kutularla 10 bölüm. Web build yayınla, özet ver.
2. **Merge prototipi:** 5 bölüm, sonra 5 karışık bölüm. Web build, özet.
3. **Döngü bağlantısı:** Bölüm → yükleme ödül anı → harita → sonraki bölüm. Bölüm haritası ya da "Sonraki teslimat" düğmesi. Ağır Yük bölümleri. Web build, özet.
4. **Görsel ve his geçişi:** Bölüm 3'teki brif bütün ekranlara uygulanır. Web build, özet.
5. **Etkinlik iskeleti** (içeriksiz).

## 6. Çalışma kuralları

- Her adımdan sonra iki şey yapılır:
  - Kod gizli `transportmeister-unity` reposuna gönderilir.
  - WebGL build `transportmeister` reposunda `public/unity/` altına yayınlanır: https://mehmetustattsc.github.io/transportmeister/unity/
- `docs/PROGRESS.md` güncel tutulur. En üstte Türkçe kısa özet olur: ne yapıldı, telefonda neyi test etmeliyim, onayımı bekleyen kararlar.
- Mehmet iPhone'dan test ediyor. Dokunmatik kontrol ve dikey ekran esas alınır.
- Tam test koşulmaz, hızlı kontrol yeterli. Sentry eklenmez.
- Takılınca en mantıklı kararı ver, PROGRESS.md'ye not düş ve devam et.

## 7. Düzeltme 1 (8 Aralık akşamı, Mehmet'in geri bildirimi)

### A) Bölümler siparişe bağlı olmalı (en önemli)
Sorun: Şu an "Sonraki teslimat" düğmesiyle araçtan, şoförden ve siparişten bağımsız, sınırsız bölüm oynanıp para kazanılabiliyor. Doğrusu şu:
- **Bölüm sadece sipariş seçilince açılır.** Haritada bekleyen, şoförü olan bir araç seçilir → o şehrin sipariş paneli açılır → sipariş seçilir → sıradaki bulmaca bölümü (bölüm numarası ilerlemeye devam eder) → ödül yüklemesi → kamyon *bu siparişin rotasında* yola çıkar → para teslimatta yatar (eski sistemdeki gibi).
- **Filo = enerji.** Boşta araç yoksa bölüm oynanmaz; harita "Bütün kamyonlar yolda" der ve en yakın varış süresini, hızlandır seçeneğini gösterir. Daha çok araç ve daha iyi şoför, oturum başına daha çok bölüm demek. Yönetim böylece anlam kazanır.
- **Sipariş bölümü etkiler:**
  - Aracın kapasitesi koli hedefini belirler.
  - Rota ödülü belirler (km × birim).
  - Ekspres sipariş bulmacaya süre ya da hamle bonusu ekler.
  - Çok duraklı siparişte kolilerin durak renkleri olur, Ağır Yük'te durak kuralı geçerlidir.
- **5 yıldızlı şoför:** Bölümü kendiliğinden çözme seçeneği verir (oyuncu isterse yine oynar). Ücretsiz değil, şoförün yüksek maaşı bunun karşılığıdır.
- **Kaldırılacaklar:** Sınırsız "Sonraki teslimat" düğmesi ve eski "Sipariş seç → doğrudan yükleme" akışı. Ödül kartında: başka boş araç varsa "Sonraki sipariş", yoksa "Haritaya dön".
- **İlk dakikalar akıcı olsun:** İlk teslimatlar kısa mesafeli olsun, ücretsiz hızlandırma bol olsun, ilk 3 bölümden sonra ikinci araç kolayca alınabilsin.

### B) Merge, Tasty Travels tarzında olmalı
Mevcut merge çok basit (bot her bölümü kolayca kazanıyor). Tasty Travels hissi için:
- **Tahta:** Daha büyük ve başta dolu (örneğin 7×9). Bazı eşyalar kilitli: koli bandıyla sarılı ya da kafes içinde. Yanlarında birleştirme yapılınca açılırlar.
- **Üreticiler:** 1–2 üretici olsun (depo rafı, bant makinesi). Her biri farklı bir eşya zinciri versin. Örnek ikinci zincir: zarf → paket → posta çuvalı.
- **Sipariş kartları:** Üstte 2–3 sipariş kartı dursun, her biri farklı eşyalar istesin. Kart tamamlanınca koliler tepsiye uçsun.
- **Kaybetme:** Bölüm hedefi tüm kartları bitirmek. Sınırlı üretim hakkı var, hak biterse +5 hak (ileride reklamla) ya da yeniden dene.
- **Ödül:** Birleştirmede çıkan küçük ödüller (para, ücretsiz hızlandırma) olsun.

## 8. Düzeltme 2 (8 Aralık gecesi, Mehmet'in geri bildirimi)

### A) Açılış = öğretici bölümler (şirketi bulmacalarla kur)
Ayrı bir öğretici ekranı olmayacak. İlk 4 bölüm hem bulmacayı hem oyunun akışını öğretir; her bölümün sonunda bir kutlama kartı çıkar:
1. **Bölüm 1** (çok kolay blast) → "Tebrikler! İlk dükkânını açtın." Merkez şehirde depo/dükkân haritada "pop" diye belirir.
2. **Bölüm 2** → "Tebrikler! İlk aracını aldın." Panelvan garaja gelir.
3. **Bölüm 3** → "Tebrikler! İlk şoförünü işe aldın." Personel paneli kısaca tanıtılır.
4. **Bölüm 4** → ilk gerçek sipariş. Ödül yüklemesi, kamyon yola çıkar, teslimatta para yatar.

Bu 4 bölüm araç ya da sipariş gerektirmez, çünkü onları zaten bu bölümler kazandırır. 5. bölümden itibaren normal düzen (Düzeltme 1-A: filo = enerji) başlar. Eski başlangıç ekranı (şehir ve araç seçimi) kalkar. Merkez şehir varsayılan olarak Heilbronn olur; şehir seçimi istenirse Ayarlar'a taşınır.

### B) Boşta bölüm: "Depo işi" (araç yokken de oynanabilir)
Bütün kamyonlar yoldayken oyuncu beklemek zorunda kalmasın:
- Harita "Bütün kamyonlar yolda" derken yanında bir **"Depo işi"** düğmesi olur. Oyuncu sıradaki bulmaca bölümünü oynar.
- **Ödül küçük:** Oyuncunun son 5 teslimatının ortalama net kazancının yaklaşık %10'u. Başta en az €100, en fazla normal teslimatın %15'i. Bölüm ilerlemesi sayılır, ama teslimat sayılmaz ve şoföre tecrübe vermez.
- **Amaç:** Teslimat beklenirken oyuncu oyunda kalsın ve azar azar para biriksin. Asıl kazanç hâlâ kamyonlardan gelsin. Böylece araç ve şoför almak anlamlı kalır.
- Ödül oranı `balance.json` içinde tutulur (`idleJobShare: 0.10`, `idleJobMin: 100`, `idleJobMaxShare: 0.15`).

### C) Ekonomi matematiğini düzelt
**Bulgu:** Fiyatlar oyun ilerledikçe kendiliğinden artmıyor, `balance.json` içinde sabit. Ama 8 Aralık 00:22'deki "denge" adımı bütün fiyatları tek seferde 3–10 kat yükseltmiş:

| Kalem | Önce | Şimdi |
|---|---|---|
| Şube | €8.000 | €26.000 |
| Şoför eğitimi 1→2★ | €1.500 | €15.000 |
| Panelvan | €6.000 | €32.000 |
| Maaş (1★) | €60 | €200 |

Ayrıca eğitim ücreti şoförün mevcut yıldızına göre artıyor. Eğitim pahalılığı orantısız (10 kat).

**Yeni ilke: fiyatlar "kaç teslimatlık kazanç" ile ayarlanır.** Normal bir teslimatın o aşamadaki ortalama net kazancına **T** diyelim:

| Kalem | Hedef |
|---|---|
| 2. araç (Panelvan) | ~5–6 T |
| 7,5 t kamyon | ~10 T |
| 18 t kamyon | ~20 T |
| 1. şube | ~12 T |
| Sonraki şubeler | her biri bir öncekinin ×1,5'i |
| Eğitim 1→2★ | ~3 T |
| Eğitim 2→3★ | ~5 T |
| Eğitim 3→4★ | ~8 T |
| Eğitim 4→5★ | ~12 T |
| Maaş | teslimat netinin en fazla %15–20'si |

- Araçlar büyüdükçe pahalanır (tamam). Şubeler sayıca arttıkça pahalanır (Mehmet onaylıyor). Eğitim kademeli artar ama sıçramaz.
- Küçük bir simülasyonla kontrol et: ilk 30 dakikada oyuncu en az 2 araç ve 1 şube alabilmeli, ilk eğitimi 15. teslimat civarında yapabilmeli.
- Yeni fiyat tablosunu PROGRESS.md'ye "Onay bekleyen kararlar" altında tablo olarak yaz. Mehmet onaylamadan büyük değişiklik yapma; küçük ayarları yapıp not düş.

## 9. Yeni özellik: Araç yıpranması ve İngiliz anahtarı (ikinci para birimi)

**Amaç:** "Depo işi" bölümlerinin anlamını artırmak ve oyunun tek para birimine bağlı kalmasını önlemek (Mehmet'in fikri).

- **İngiliz anahtarı (🔧):**
  - Ana kaynak "Depo işi" bölümleri: bölüm başına 3–5 anahtar, kusursuz bitirişte +2.
  - Normal sipariş bölümleri az anahtar verir: 0–1.
  - Paranın yanında ekranın üstünde sayaç olarak görünür.
- **Yıpranma:**
  - Her aracın %100'den başlayan bir durum çubuğu var.
  - Her teslimatta durum düşer. Panelvan yaklaşık 10 teslimatta %30'a iner, büyük kamyonlar daha yavaş yıpranır.
  - Yüksek yıldızlı şoför aracı daha az yıpratır: 5★ yarı yarıya yıpratır.
- **Tamir:**
  - Durum %30'un altına düşünce harita ve araç kartında "Tamir gerekli" uyarısı çıkar.
  - Tamir anahtarla yapılır: Panelvan 10 🔧, 7,5 t 20 🔧, 18 t 30 🔧. Tamir anında olur ve durum %100'e döner.
- **Sert ceza yok:**
  - Tamir edilmemiş araç yine yola çıkabilir, ama yavaşlar (−%20 hız), daha çok yakıt yakar ve küçük bir gecikme riski taşır. Araç asla kullanılamaz hale gelmez.
  - Anahtar yetmezse tamir parayla da yapılabilir, ama pahalı olur: yaklaşık 2 T. Böylece anahtar her zaman daha cazip kalır.
- **Gösterim:** Garaj ekranında her aracın durum çubuğu. Tamir anında küçük bir efekt (kıvılcım + "yeni gibi!").
- **Denge hedefi:** Ortalama oyuncu her 8–10 teslimatta 2–3 "Depo işi" oynayarak tamir masrafını çıkarabilsin. Bütün sayılar `balance.json` içinde tutulur: `wearPerTrip`, `repairThreshold`, `repairWrenches`, `wrenchPerIdleLevel` ve diğerleri.
- **İleride:** Anahtar başka şeylerde de kullanılabilir: araç yükseltmesi (hız, kapasite), etkinlik ödülleri.

## 10. Merge bulmacası: kesin tarif (7-B'nin yerine geçer)

Mehmet'in örnek ekran görüntüsü: `docs/ref/merge_ornek_tasty_travels.png`. Bu ekranı **birebir yapı olarak** örnek al: ekranın düzeni ve kurallar aynı olsun, tema bizim olsun. Şu anki basit merge bu tarife göre baştan yazılacak.

### Ekran düzeni (yukarıdan aşağı)
1. **Hedef zinciri (üst şerit):** Bölümde üretilmesi gereken eşyalar soldan sağa sıralı. Yapılanlar renkli ve yeşil çubukla bağlı, henüz yapılmayanlar gölge silüet olarak görünür.
   - Örnek: Koli → Büyük koli → Palet → Streçli palet → Konteyner.
   - Zincirin sonuncusu üretilince bölüm kazanılır. Her hedef üretildiğinde tahtadan uçup şeride oturur.
2. **Tahta:** 7 sütun × 8 satır, büyük ve tombul kareler.
   - **Eşyalar:** Başta tahtanın bir kısmı düşük seviye eşyalarla dolu olur.
   - **Kapalı kareler ("streç filmle sarılı", örnekteki bulutlar):** Yanındaki karede birleştirme yapılınca açılır. Altında eşya ya da boş kare çıkar.
   - **Yığın blokları (örnekteki yıldızlı taşlar):** "Palet yığını" gibi 2–3 katlı engeller. Yanında yapılan her birleştirme bir katını kırar.
   - **Kilitli sandık / kafes (örnekteki kilit + anahtar):** Açmak için tahtada belirli bir eşya üretilip üzerine sürüklenmesi gerekir. Bizde bu eşya "forklift anahtarı". İçinden ödül çıkar: para, 🔧 İngiliz anahtarı ya da üst seviye eşya.
3. **Alt bar:**
   - Ortada büyük, yuvarlak **üretici düğmesi** (bizde "bant makinesi" / "depo rafı" simgesi) ve yanında kalan üretim hakkı (örnekte 20).
   - Her dokunuş, tahtada rastgele bir boş kareye en düşük seviye eşyayı fırlatır.
   - Sağda **×2 güçlendirici:** bir sonraki üretim 2 seviye üst eşya verir (ileride ödüllü reklam ya da satın alma).

### Kurallar
- Eşya sürüklenir. **Aynı iki eşya** üst üste bırakılınca bir üst seviye olur; farklıysa yer değiştirirler ya da eşya boş kareye taşınır.
- **Birden çok zincir** olur:
  - **Ana zincir (paketleme):** Bant → Küçük paket → Koli → Büyük koli → Palet → Streçli palet → Konteyner.
  - **Yan zincirler:** Örnekteki taşlar ve uzaylılar gibi, tahtada başta duran ve birleştirilince ödül veren eşyalar. Bizde mesela "Vida → Somun → 🔧 İngiliz anahtarı" zinciri. Son halkası İngiliz anahtarı ya da para olarak toplanır. Böylece merge bölümleri yıpranma sistemine (bölüm 9) de anahtar kazandırır.
- **Kaybetme:** Üretim hakkı biter ve hedef tamamlanmamışsa "+10 hak" (ileride reklamla, bir kez) ya da yeniden dene.
- **Sıkışma koruması:** Tahta tamamen dolarsa üretici çalışmaz ve oyuncuya "birleştir ya da sat" ipucu verilir. Eşyayı silme (çöp kutusu) imkânı da olur.

### His
- Birleşince küçük patlama, parıltı ve tok bir "pop" sesi. Yeni eşya hafif zıplayarak belirir.
- Kapalı kare açılınca film yırtılma efekti.
- Hedef eşya üst şeride kavisli bir uçuşla gider.
- Eşyalar Kenney ya da benzeri CC0 modellerden olur, ya da basit, tombul, parlak ikonlar çizilir. Okunaklılık her şeyden önce gelir.

### Bölüm tasarımı
- Merge bölümleri (ilk sefer 11–15) kolaydan zora sıralanır:
  - 11. bölüm: sadece ana zincir, kısa hedef (Koli → Büyük koli).
  - 12. bölüm: kapalı kareler eklenir.
  - 13. bölüm: yığın blokları eklenir.
  - 14. bölüm: kilitli sandık eklenir.
  - 15. bölüm: hepsi bir arada.
- Her bölüm JSON'da tanımlanır: başlangıç tahtası, engeller, hedef zinciri, üretim hakkı.
- Bot testi yapılır. Hedef kazanma oranı ilk bölümlerde %90+, 15. bölümde %65–75.

## 11. Gece işi: Test sürümüne hazırlık (8–9 Aralık gecesi)

**Hedef:** Sabah abime ve küçük test grubuna gönderilebilecek bir sürüm. Mehmet'in kuralı: ilk testlere kadar **sadece ücretsiz** kaynaklar kullanılır. Ücretli seçenekler testten sonra, gerekirse değerlendirilir. Vakit nakittir: soru sorma, karar ver, PROGRESS.md'ye not düş, devam et.

### Ücretsiz kaynak kuralları
- **Lisanslar:**
  - Önce **CC0** (atıf gerekmez): Kenney.nl (UI Pack, Game Icons, Board Game Icons, Food Kit, Furniture Kit, Car Kit, City Kit, Particle Pack, ses paketleri), Quaternius (low-poly modeller), Poly Pizza'daki sadece CC0 işaretli modeller.
  - Yazı tipi: Google Fonts (**OFL**). Fredoka ya da Baloo 2 indirilebilir, onaylandı.
  - CC-BY sadece zorunluysa kullanılır ve `CREDITS.md` dosyasına atıf yazılır. Lisansı belirsiz hiçbir şey kullanılmaz.
- **Ücretli paket yok. Yeni hesap açılmaz.**
- Ücretsiz araçlar serbest: URP post-processing, Unity'nin kendi paketleri, DOTween (ücretsiz sürüm) gibi.
- Her yeni varlık `CREDITS.md` dosyasına kaynak + lisans olarak yazılır.

### Sıra

**1. Tutarlı görsel stil ("oyuncak 3D")**
- Tek bir palet ve tek bir yazı tipi kullanılır. Tombul, parlak, kalın hatlı görünüm.
- **İkon üretim hattı:**
  - Merge eşyaları ve blast taşları için Kenney/Quaternius modellerini Unity'de stüdyo ışığıyla **ikon olarak render et** (render-to-texture, aynı açı, aynı ışık, beyaz kontur). Böylece bütün eşyalar aynı tarzda olur. Bu kodla çizilmiş şekillerin yerine geçer.
  - Uygun model yoksa aynı tarzda, gradyanlı ve parlak vektör ikon çiz.
- **Hedef görünüm:** `docs/ref/merge_ornek_tasty_travels.png` ekranındaki okunaklılık ve tokluk.
- **Arayüz:**
  - Paneller, düğmeler, sayaçlar (para, anahtar, hızlandırma) ve kutlama kartları tek tarzda.
  - Kenney UI Pack temel alınır, kendi palete boyanır.
- **Harita:**
  - Low-poly zemin korunur.
  - Şehirler küçük ve sevimli bina kümeleri olur, kamyonlar gerçek küçük kamyon modeli olur.
  - Otoyollar tabela stilinde kalır, ışık yumuşak olur.
- **Yükleme sahnesi:** Aynı ışık ve palete getirilir.

**2. His**
- Her etkileşimde küçük animasyon ve ses: Kenney ses paketleri kullanılır, iPhone için PCM/uyumlu formatta.
- Sayaçlar sayarak artar, ödül kartlarında parıltı olur.
- Titreşim: tarayıcı destekliyorsa hafif. Desteklemiyorsa sessizce geçer.

**3. İçerik: 50 bölüm**
- Zorluk eğrisi testere dişi şeklinde olur: her 5 bölümde bir zor, ardından bir rahatlatıcı.
- Bölüm dağılımı:
  - Bölüm 1–4: açılış öğretici bölümleri, mevcut hali korunur.
  - Blast ağırlıklı.
  - Merge, 11'den sonra her 3–4 bölümde bir.
  - Ağır Yük yaklaşık her 8 bölümde bir.
- Yeni engeller kademeli açılır, her biri ilk göründüğü bölümde kısa bir ipucuyla.
- **Bot testi:**
  - Kolay bölümlerde %90+ kazanma, zor bölümlerde %55–70.
  - Hiçbir bölüm bot için %45'in altında olmamalı.
  - Sonuçlar PROGRESS.md'ye tablo olarak yazılır.

**4. Test sürümü hazırlığı**
- **Sürüm etiketi:** Ayarlar'da görünür, örneğin "Test 0.1, 9 Aralık".
- **Ölçüm katmanı:**
  - Olaylar kaydedilir: bölüm başladı/kazandı/kaybetti (süre, kalan hamle), teslimat, satın alma, oturum açıldı/kapandı.
  - Olaylar şimdilik tarayıcıda yerel olarak saklanır.
  - Ayarlar'da **"Test verisini kopyala"** düğmesi olur; JSON panoya kopyalanır, test oyuncusu bunu Mehmet'e gönderebilir.
  - Arka uç (Supabase vb.) için kod hazır tutulur ama kapalı kalır, anahtar eklenmez.
  - **Sentry yok.**
- **Geri bildirim düğmesi:** Ayarlar'da "Fikrini yaz" düğmesi. Oyun içinde kısa bir form açılır; metin, sürüm ve bölüm numarasıyla birlikte panoya kopyalanır.
- **Performans:**
  - iPhone Safari'de akıcı olmalı.
  - WebGL boyutu ~25 MB altında kalmalı: texture sıkıştırma, atlas, gereksiz paketlerin atılması.
  - İlk açılış hızlı olmalı ve yükleme ekranı oyunun stilinde olmalı.
- **Test modu araçları:** "Bölüm seç" ve "Oyunu sıfırla" Ayarlar'da kalır, ama "Test araçları" başlığı altında toplanır.

**5. Son kontrol**
- Hızlı tur: 1–12. bölümler, bir Ağır Yük, bir merge bölümü, bir Depo işi, bir tamir.
- Kırık bir şey varsa düzelt.

### Kurallar
- Her adımdan sonra:
  - Kod gizli `transportmeister-unity` reposuna gönderilir.
  - Web build `transportmeister/public/unity/` altına yayınlanır.
  - PROGRESS.md güncellenir.
- PROGRESS.md'nin en üstüne **"Sabah özeti"** yazılır, Türkçe ve kısa:
  - ne yapıldı,
  - telefonda neyi denemeliyim,
  - onayımı bekleyen kararlar,
  - abime göndermeye hazır mı (evet/hayır, neden).
- Mekanik kurallar ve onaylı ekonomi değiştirilmez; sadece hata düzeltilir.
- Bağlam dolarsa ilerlemeyi PROGRESS.md'ye yaz, kaldığın yerden devam et.

## 12. Test 0.1 sonrası: Mehmet'in geri bildirimi + 7 yapay zekâ yorumu (9 Aralık sabahı)

### Önce sabahki kararlar
1. 21–50. bölümlerin yedek ödülü: öneri uygulanır.
2. Supabase kapalı kalır.
3. AutoPlay test sürümünde kalır, mağaza sürümünden önce kaldırılır.
4. Pasif düğmeler soluklaştırılır.

### Yorumların özeti (ChatGPT, Gemini, DeepSeek, Manus, Grok, Perplexity, Vibe, bir sohbet botu)
- **Hepsi aynı şeyi söylüyor:** Oyunun en özgün ve en merak edilen kısmı **Ağır Yük** (Tetris tarzı kat kat yükleme + durak sırası). İmza mekaniğimiz bu ve en çok özen gösterilecek yer burası.
- Bulmaca ile şirket birbirine **gerçekten** bağlanmalı. Bulmacadaki başarı ödemeyi ve müşteri memnuniyetini etkilemeli; yoksa "iki ayrı oyun" gibi hissedilir.
- **Harita stratejik olmalı:** Mesafe, rota ve durak sırası kâra ve süreye etki etmeli.
- **Şirketin sonuçları olmalı:** Maaş, yakıt, bakım ve arıza (yıpranma var), teslimat süresi, müşteri memnuniyeti.
- **Şoförler** sadece maliyet değil, küçük karakterler olmalı: isim, yüz, uzmanlık.
- **Şubenin anlamı:** Bölgedeki talep, depo kapasitesi ve teslimat süresi değişmeli.

### A) Ağır Yük ve yükleme sahnesi: baştan, en yüksek öncelik
Mevcut yükleme sahnesi hâlâ ilk tasarım ve oyunun geri kalanının çok gerisinde. Diğer ekranlarla **aynı görsel seviyeye** gelmeli.

**Referanslar:**
- `docs/ref/agir_yuk_gemini.png`: düzen ve fikir. Yan tarafı açık treyler, kolilerin üstünde durak etiketleri, sağda parça paleti, üstte ağırlık çubuğu.
- `docs/ref/kamyon_oyuncak_grok.jpg`: oyuncak 3D renk ve malzeme. Hedef stil bu.
- `docs/ref/katman_forklift_perplexity.jpg`: katların görünmesi, yarı saydam yerleştirme önizlemesi.
- `docs/ref/konsept_genel.png`: alt sağdaki "Schwerlast" paneli. Durak listesi ✓ işaretleriyle, ağırlık göstergesi.

**Görünüm:**
- Kuşbakışı, hafif eğik kamera.
- Kasa 3D ve oyuncak stilinde: tombul, parlak, yumuşak ışık.
- Katlar fiziksel olarak üst üste görünür. Alt kat yarı saydamlaşır, dolu kat yeşil parlar.
- Koliler stop renginde, üstlerinde "1 · Stuttgart" gibi küçük bir etiket olur.
- Parça şekilleri (Tetris) ahşap sandık, koli, varil, palet görünümünde olur.

**Kullanım:**
- Parçayı sürükle-bırak. Bırakmadan önce nereye oturacağını gösteren yarı saydam **hayalet önizleme** olsun, kural ihlali varsa kırmızı görünsün.
- Kapıdan kayma, döndürme ve yan kaydırma aynen kalır.

**Yan panel:**
- Durak listesi (1, 2, 3; şehir adı ve rengi).
- Ağırlık / kapasite çubuğu (örnek: 28,0 t / 30,0 t).
- Kalan parçalar.

**Derinlik kuralları kademeli açılır**, her biri kendi Ağır Yük bölümünde ve "Yeni!" kartıyla:
1. Durak sırası (var).
2. **Ağırlık:** Ağır parça (varil, makine) alt katta olmalı. Üst katta ağır parça varsa kırmızı uyarı çıkar ve ödeme düşer.
3. **Kırılacak eşya:** Üstüne bir şey konulamaz, en üst katta olmalı.
4. **Soğuk zincir:** Kapıya yakın olmalı; ilk inecek ya da hızlı teslim.
5. **Aks dengesi:** Ağırlık kasanın önüne ve arkasına dengeli dağılmalı. Gösterge yeşil, sarı, kırmızı olur.

Hepsi bir arada geç bölümlerde gelir.

**Yükleme kalitesi → para ve memnuniyet:** Kusursuz, dengeli ve kurallara uygun yükleme bonus ve memnuniyet yıldızı verir. Kural ihlalleri hasar riski taşır ve ödemeden düşer.

**Normal bölümün kısa ödül yüklemesi** de aynı yeni sahneyi kullanır (otomatik, izlenen versiyon).

### B) Patlatma bulmacası → kaydırarak eşleştirme (match-3)
Mehmet'in hayal ettiği: Dokunup grubu patlatmak değil, **bir parçayı komşusuyla yer değiştirerek (kaydırarak) yan yana en az 3 aynı parça oluşturmak.**
- Yatay ya da dikey **3+** dizi patlar. Eşleşme oluşturmayan kaydırma geri döner (hamle sayılmaz).
- **Güçlendiriciler:**
  - 4'lü dizi → roket (satır ya da sütun).
  - L/T şekli → bomba.
  - 5'li dizi → forklift (o renkteki her şeyi toplar).
  - İki güçlendirici yan yana kaydırılırsa birleşik etki.
- Mevcut hedefler, koli toplama ve engeller korunur. Bot testi yeniden yapılır ve zorluk eğrisi (testere dişi) yeniden ayarlanır.
- **His:** Kaydırmada akıcı animasyon, geçersiz kaydırmada küçük sallanma, zincirleme düşüşlerde kombo sesi.

### C) Birleştirme bulmacası → çeşitlilik
- Bölümler ilerledikçe **birden fazla üretici** ve **birden fazla hedef ürün** gelir. Örnek ürün zincirleri:
  - Paketleme
  - Posta: zarf → paket → posta çuvalı
  - Gıda: meyve kasası → sebze kasası → soğuk zincir kolisi
  - İnşaat: vida → alet kutusu → makine parçası
  - Elektronik: kablo → cihaz → sunucu dolabı
- Merge bölümlerinin 3. görünüşünden itibaren 2 üretici, 6.'sından itibaren 3 üretici olur. Hedef şeridinde farklı zincirlerden 2–3 ürün istenir.
- Her yeni zincir ve üretici ilk görünüşünde "Yeni!" kartıyla tanıtılır.

### D) Bütünlük: aynı görsel dil
- Bütün ekranlar (harita, iki bulmaca, yükleme, paneller) tek palet, tek ışık ve tek malzeme dilinde olur.
- Harita için hedef his: `docs/ref/harita_oyuncak_vibe.jpg` ve `docs/ref/harita_oyuncak_grok.jpg`. Oyuncak gibi şehir maketleri, parlayan rotalar, sarı kamyonlar.

### E) Strateji ve sonuçlar (hafif sürüm)
- **Müşteri memnuniyeti** (0–5 yıldız, şirket geneli):
  - Zamanında teslimat ve kaliteli yükleme yükseltir. Gecikme, eksik yük ve kural ihlali düşürür.
  - Yüksek memnuniyet → daha iyi ve daha kârlı siparişler, VIP siparişler.
- **Rota seçimi:** Çok duraklı siparişte oyuncu durak sırasını kendisi değiştirebilsin (sürükleyerek). Kısa rota yakıttan ve süreden kazandırır; seçilen sıra yükleme sırasını belirler. "Rota = yükleme" bağı böylece görünür olur.
- **Şoför kartları:**
  - İsim, basit avatar ve bir uzmanlık. Örnek uzmanlıklar: "Uzun yol" (hız +), "Dikkatli" (hasar −), "Soğuk zincir uzmanı".
  - Kısa bir cümlelik kişilik: "Murat, 12 yıllık tır şoförü".
- **Şube:** Açıldığı bölgede sipariş sayısını ve kalitesini artırır. Kapasitesi var: aynı anda en fazla X araç.

### F) Daha sonraya (bu turda yapılmayacak)
- Şubeden otomatik küçük teslimatlar (pasif gelir).
- Yeni bölgeler (Hamburg, Berlin, Münih).
- Başlangıç şehri seçimi. Buchen'den başlamak (Mehmet'in şehri) güzel bir seçenek olabilir; Mehmet karar verecek.
- Arıza olayları.

### Sıra
0. Sabahki kararlar.
1. A: Ağır Yük ve yükleme sahnesi. **En önemlisi**, acele etme, kaliteli olsun.
2. B: Match-3 kaydırma.
3. C: Merge çeşitliliği.
4. D: Görsel bütünlük düzeltmeleri.
5. E: Memnuniyet, rota seçimi, şoför kartları, şube etkisi.

Her adımda kod gizli repoya gider, web build yayınlanır, PROGRESS.md'ye Türkçe özet yazılır. Ücretsiz kaynak kuralı (§11) aynen geçerli.

## 13. Ana brif: 9 Aralık akşamı (12. bölümün yerine geçen sıralama)

12. bölüm henüz uygulanmadı. Bu bölüm 12'yi kapsar ve sırasını belirler. 12'deki A–E maddelerinin ayrıntıları geçerlidir; burada sadece neyin değiştiği ve neyin eklendiği yazılıdır.

### Vizyon (her kararda göz önünde tutulacak)
Bu sürüm sadece başlangıç. Sırayla şunlar gelecek:
- Bütün Almanya, bölge bölge açılarak.
- Başka ülkeler. **Asıl hedef pazar ABD.** Ülkeler arası para transferi limitli ve kesintili olacak.
- Tren, gemi, uçak, şehir içi motorlu kurye.
- Mini oyunlar ve etkinlikler.

**Kural:** Ülke, bölge, şehir, bağlantı, taşıma modu, araç, ürün zinciri, etkinlik ve portre **veri dosyasından** okunur, koda gömülmez. Yeni bir ülke ya da mod eklemek kod yazmak değil, veri eklemek olmalı.

### Yeni veri ve varlıklar (transportmeister reposunda, hazır)
- `data/map_de_full.json`: 6 bölge (Güneybatı, Ren-Main, Ren-Ruhr, Bavyera, Kuzey, Doğu), 65 şehir, 93 otoyol bağlantısı.
  - Her şehrin büyüklüğü ve hub'ları var: rail, sea, river, air.
  - Bölge açılış bilgisi: `startable` ya da `unlock: {level, price}`.
  - Önizleme: `docs/ref/harita_de_bolgeler_onizleme.png`. Üretici: `tools/build_de_map.py`.
- `data/world.json`: ülkeler (DE aktif; US hedef pazar; AT, NL, PL, FR, TR planlı), transfer kuralları, taşıma modları (road aktif; courier, rail, sea, air planlı).
- `art/portraits/`: Mehmet'in ürettiği 15 boyalı portre (kaynak + yuvarlak rozet) ve `portraits.json`.
  - `portrait_001` = **Mehmet (kurucu)**. Easter egg: oyuncu albümünde ilk sırada, "Sen (patron)" için varsayılan yüz.
  - `portrait_014` = **rehber karakter**: lacivert blazer + ikaz yeleği, sevkiyat şefi.
- `art/avatars/` + `tools/avatar_gen.py`: kendi çizdiğimiz düz avatarlar (24 oyuncu, 96 şoför). **Sadece yedek.** Portre havuzu yetmezse kullanılır, asıl görsel portrelerdir.

### Görsel yön düzeltmesi
Mehmet'in tercihi: fazla çocuksu/oyuncak değil. **Logistics Empire ve Grok'un kamyon görseli çizgisinde**, yani yarı gerçekçi ve stilize bir görünüm, sıcak ışık. Ücretsiz kaynaklarla bu çizgiye olabildiğince yaklaş. Ücretli paket yok (kural aynen geçerli).
- Referanslar: `docs/ref/kamyon_oyuncak_grok.jpg`, `docs/ref/harita_oyuncak_grok.jpg`, `docs/ref/agir_yuk_gemini.png`.
- Vibe'ın görselleri referans **değil**.
- Portrelerin tarzı (yarı gerçekçi boya) arayüzün kalite çıtasıdır.

### Sıra (bu gece)
0. **Hazırlık:**
   - 12. bölümün başındaki dört karar uygulanır.
   - Bu repodan `data/map_de_full.json`, `data/world.json` ve `art/portraits/` Unity projesine alınır.
1. **Ağır Yük ve yükleme sahnesi:** 12-A'nın tamamı, en yüksek öncelik, acele yok, kalite.
2. **Kaydırarak eşleştirme (match-3):** 12-B.
3. **Merge çeşitliliği:** 12-C (çoklu üretici, çoklu ürün zinciri).
4. **Oyuncu profili ve seviye:**
   - **İlk açılış:** Oyuncu portre albümünden kendine bir yüz seçer (kurucu portresi ilk sırada) ve bir kullanıcı/şirket adı yazar. Ayarlar'dan sonradan değiştirilebilir.
   - **Sol üst köşe:** Yuvarlak portre, kullanıcı adı ve **seviye rozeti** (seviye numarası + ilerleme halkası). Dokununca profil kartı açılır: şirket adı, seviye, toplam teslimat, filo, şube, memnuniyet.
   - **Oyuncu seviyesi (XP):**
     - Kazanılan bölüm, teslimat, kusursuz yükleme ve yeni şube XP verir.
     - Seviye atlayınca kutlama ve küçük ödül (para / 🔧 / hızlandırma) verilir.
     - Seviye bölge açılışını (`unlock.level`) ve yeni araç/ürün zincirlerini açar. Eğri `balance.json` içinde tanımlanır.
   - **Rehber karakter (portrait_014):** Açılış bölümlerinde ve her "Yeni!" kartında konuşma balonuyla görünür. Adı Almanca ve uluslararası okunur olsun, örneğin "Lena". Bir ara oyuncu sohbetinde Logistics Empire'daki COO rehberi örnek gösterildi.
   - **Şoförler:** Portre havuzundan yüz, isim, uzmanlık ve tek cümlelik kişilik alır (12-E). Aynı anda iki şoför aynı yüzü almasın; havuz biterse tekrar serbest.
5. **Bölgeli Almanya haritası** (prototip haritanın yerine):
   - **Ülke ana hattı:** `map_de_full.json` içindeki ana hat kaba. Natural Earth (public domain) verisinden gerçek Almanya sınırı al, bölge alanlarını şehirlerin Voronoi hücrelerinden (ana hatta kırpılmış) üret.
   - **Başlangıç:** Oyuncu 3 bölgeden birini seçer: Güneybatı, Ren-Main ya da Ren-Ruhr. Merkez, o bölgenin en büyük şehri olur. Açılış öğretici bölümleri aynen kalır.
   - **Kilitli bölgeler:** Gri ve sisli görünür. Üzerine dokununca kartta "Seviye X'te ya da €Y ile aç" yazar.
   - **Bölgeler arası siparişler:** İki bölgede şube varsa açılır. Uzun yol ve yüksek kâr, ama büyük araç ister.
   - **Harita kontrolü:** Yakınlaştırma ve kaydırma (iki parmak) olur. Şehir adları yakınlığa göre gizlenip açılır. Mobilde akıcı kalmalı.
   - **Kayıt:** Eski kayıtlar bozulmasın. Mevcut 5 şehir zaten Güneybatı ve Ren-Main'de; eski oyunu Güneybatı başlangıcı olarak taşı.
6. **Strateji katmanı:** 12-E (memnuniyet, rota sırasını oyuncunun değiştirmesi, şube kapasitesi).
7. **Görsel bütünlük:** Bütün ekranlar yukarıdaki görsel yöne göre tek dilde olur.

### Sonraki aşamalar (bu gece YAPILMAYACAK; mimari bunlara hazır olsun)
- **Son kilometre:** Büyük tır şehir merkezine giremez. Yükü şehir dışındaki depoya bırakır, panelvan ya da şehir içi motorlu kurye son teslimatı yapar. Küçük araçlar böylece oyunun sonuna kadar anlamlı kalır.
- **Yeni modlar ve ülkeler:**
  - Tren, gemi ve uçak hub'ları zaten veride var.
  - Yeni ülkeler: önce komşular, sonra ABD (eyalet grupları bölge olur).
  - Ülkeler arası para transferi `world.json`'daki kurala göre.
- Şubeden otomatik küçük teslimatlar (pasif gelir), etkinlikler, mini oyunlar, arıza olayları.
- **Portre havuzunu 60–80'e çıkarmak:** Mehmet'in PC'sinde yerel görsel model (ekran kartı uygunsa) ya da aynı tarifle elle üretim.

### Kurallar (aynen)
- Her adımdan sonra:
  - Kod gizli `transportmeister-unity` reposuna gönderilir.
  - Web build `public/unity/` altına yayınlanır.
  - `PROGRESS.md` güncellenir.
- Sabah için en üste Türkçe **"Sabah özeti"** yazılır: ne yapıldı, telefonda ne denenecek, onay bekleyen kararlar.
- **Sadece ücretsiz kaynak** (CC0 / OFL / public domain). `CREDITS.md` güncel tutulur.
- Onaylı ekonomi ve mekanik kurallar bozulmaz.
- Takılınca karar ver, not düş, devam et. Sentry yok, tam test yok, hızlı kontrol yeterli.

## 14. Ayrı iş: Portre üretim hattı (13. bölüm bittikten SONRA, ayrı bir gece)

**Donanım:** Mehmet'in PC'si dizüstü, NVIDIA GTX 1070 (8 GB). SDXL çalışır ama yavaştır; 1024 piksellik bir portre yaklaşık 30–90 saniye sürer. Bir gecede 100+ portre üretilebilir.

**Kurulum:**
- **ComfyUI:** Ücretsiz ve açık kaynak, betikle toplu üretime uygun. Alternatif: Python `diffusers`.
- **Model:** Ticari kullanıma izin veren lisanslı bir SDXL modeli seç (örnek: SDXL base 1.0, CreativeML Open RAIL++-M). Lisansı `CREDITS.md` dosyasına yaz. Lisansı belirsiz topluluk modelleri kullanılmaz.

**Tutarlılık:**
- `art/portraits/src/` içindeki 15 portre stil referansıdır. Uygunsa IP-Adapter ile stil sabitlenir; uygun değilse sabit bir prompt ve ayar kullanılır.
- Prompt şablonu: "Semi-realistic digital painting portrait for a mobile tycoon game, head and shoulders, front-facing, friendly confident expression, soft studio lighting from the upper left, plain soft blue-grey gradient background, square 1:1 …" + karakter tanımı.

**Hedef:**
- 60–80 yeni portre.
- **Dağılım:** Yaş, cinsiyet ve köken dengeli olsun. Doğu Asyalı, Orta Doğulu, Latin, Afrikalı, Avrupalı ve Güney Asyalı yüzler.
- **Kıyafetler:** Kask, kamyoncu şapkası, ikaz yeleği ya da ofis kıyafeti.
- Bozuk çıkanlar (eller, gözler, yazı) otomatik ve elle elenir.

**Çıktı:** Aynı rozet hattından geçirilir ve `portraits.json` dosyasına eklenir.

**Dikkat:**
- Unity build ile aynı anda çalıştırma; dizüstü ısınır.
- İndirme yaklaşık 10 GB tutar; disk yerini önce kontrol et.

## 15. His turu: "Oyunun içinde kalmak istiyorum" (10 Aralık gecesi)

**Sorun (Mehmet, build 38'i sıfırdan oynadıktan sonra):** "Toon Blast ya da Tasty Travels hissinden çok uzağız. Ben bile oyunun içinde kalmak istemiyorum."

**Bu turun tek hedefi:** Mevcut ekranların hissi ve görselliği. **Yeni sistem ekleme**; sadece aşağıdakiler.

Kendi ekran görüntüleri: `docs/ref/test038/` klasöründe `patlatma.png`, `yukleme.png`, `personel.png`.

**Ölçüt:** Her ekran Toon Blast, Royal Match ve Tasty Travels ekranlarının yanına konduğunda "aynı ligde" görünmeli. Her adımda kendine sor: "Bu ekranda 30 saniye durmak keyifli mi?"

### 1. Patlatma ekranı: baştan görsel (en yüksek öncelik)
Ekran görüntüsündeki sorunlar ve çözümleri:
- **Renkli kare zeminler kaldırılacak.** Parçaların kendisi oyunun yıldızı:
  - Büyük, parlak, tombul, ışık alan nesneler.
  - Her renk tek bir nesne: kırmızı oyuncak araba, yeşil elma, sarı bant, mavi şişe, mor kese kâğıdı.
  - Silüetleri birbirinden çok farklı olsun; renk körü biri de ayırt edebilmeli.
  - Hücre zemini koyu, yarı saydam, yumuşak köşeli bir tahta. Tahtanın etrafında kalın, parlak bir çerçeve.
- **Arka plan bir mekân olsun:** sıcak ışıklı bir depo ya da yükleme rampası, bulanık derinlik. Düz renk değil. Bölümün adına göre değişebilir (Elektronikçi, Liman…).
- **Üst bar:**
  - Hedef kartı simgeyle: koli simgesi, büyük sayı, her toplananda simgeye uçan koli ve "pop".
  - Hamle sayısı yuvarlak bir rozette, son 5 hamlede kırmızı nabız.
- **Alt bar: jokerler** (Mehmet'in 6. notu), dört tane:
  - **Çekiç:** tek hücreyi kırar.
  - **Forklift kolu:** bir satırı temizler.
  - **Vinç:** bir sütunu temizler.
  - **Karıştır:** tahtayı karıştırır.

  Her birinden başlangıçta 2–3 tane verilir; seviye ödülü, sandık ve ileride mağazayla artar. Kullanırken hedef seçme önizlemesi gösterilir.
- **Koli olan kareler de kaydırılabilir** (Mehmet'in 4. notu). Koli, sıradan bir parça gibi yer değiştirebilir; açığa çıkarma kuralı aynen kalır.
- **His listesi:**
  - Kaydırmada yumuşak geçiş, geçersiz kaydırmada küçük sallanma.
  - Patlamada parçacık, ufak ekran sarsıntısı ve tok bir ses.
  - Düşüşte squash-stretch.
  - Zincirde perdesi yükselen ses ve büyüyen "Süper / Harika / Muhteşem" yazısı.
  - Güçlendirici birleşmesinde ekran parlaması.
  - Bölüm sonunda kalan hamleler roketlere dönüşüp patlar (Toon Blast'taki gibi), bonus para gelir.
- **Hata:** Ekranda takılı kalan beyaz dokunma izi düzeltilecek (Mehmet'in 5. notu).

### 2. Merge ekranı
Aynı kurallarla:
- Kare zeminler sade, eşyalar büyük ve parlak.
- Arka plan bir mekân.
- Üretici büyük ve canlı bir makine olsun; dokununca titresin, eşya fırlatsın.
- Birleşmede parıltı ve "pop".

### 3. Yükleme ve Ağır Yük ekranı: baştan görsel
Ekran görüntüsündeki sorunlar: Tam tepeden düz kamera, bütün koliler aynı turuncu blok, alttaki boş gri bantlar ekranın üçte birini yiyor.
- **Kamera:** Hafif yandan ve yukarıdan (yaklaşık 45°). Kasanın yan duvarı açık ya da yarı saydam. Gerçek bir kamyon/panelvan modeli, sıcak ışık, zeminde gölge. Referanslar: `docs/ref/agir_yuk_gemini.png`, `docs/ref/kamyon_oyuncak_grok.jpg`.
- **Parçalar çeşitli olsun:** ahşap sandık, karton koli, varil, paletli makine, kırılacak (cam işaretli) kutu. Durak rengi parçanın üstünde küçük bir etiket olarak durur, bütün parçayı boyamaz.
- **Bantlar:** Gerçek hareket eden konveyörler, üzerlerinde bekleyen parçalar 3D görünsün. Boşalınca daralsın ya da kaybolsun, ekranı yemesin.
- **Yola çıkış anı:** Kapı kapanır, motor sesi, kamyon kadrajdan çıkar, ödül sayacı sayarak dolar.
- Normal bölümün otomatik ödül yüklemesi de aynı sahneyi kullanır.

### 4. Kutlama anları (Mehmet'in 1. notu)
"Tebrikler" yazan sade paneller kalkacak. Yerine sahneler:
- **Yeni dükkân / şube:** Kamera binanın etrafında yaklaşık 180° yavaşça döner, bina "pop" ile kurulur, konfeti, Lena kısa bir cümle söyler, "Devam" düğmesi. Her yeni şubede aynısı.
- **Yeni araç:** Araç bir sahnede (garaj kapısı açılır) döner platformda tanıtılır; adı, kapasitesi, hızı büyük yazılır; konfeti.
- **Yeni şoför:** Portre büyük kartla girer, adı, uzmanlığı, tek cümlelik kişiliği; el sallama ya da hafif zıplama.
- **Seviye atlama:** Yıldız rozeti büyür ve parlar, ödüller tek tek sayılır.
- **Bölge açılışı:** Harita sisi dağılır, kamera yeni bölgeye kayar.

### 5. Oyuncu seviye rozeti (Mehmet'in 7. notu)
Sol üstteki seviye, yuvarlak halka yerine **büyük bir yıldızın içinde** gösterilir: parlak, altın renkli, ilerleme yıldızın kenarında dolsun. Portrenin yanına ya da köşesine otursun.

### 6. Sipariş paneli ve "Sonraki bölüm" (Mehmet'in 2. notu)
- İkisi aynı işi yapıyor gibi görünüyor ve kafa karıştırıyor. **Tek akış:** Haritada boşta araç varsa ana düğme **"Sipariş seç"** olur. Sipariş seçilince bölüm başlar. Ayrı bir "Sonraki bölüm" düğmesi kalkar.
- Bütün araçlar yoldaysa ana düğme **"Depo işi"** olur (mevcut kural).

### 7. Sipariş = zorluk seçimi (Mehmet'in 3. notu)
Şu an kârlı sipariş her zaman en iyi seçim; bu düzeltilecek.
- Her siparişin bir **zorluk rozeti** olur: Kolay, Orta, Zor (1–3 yıldız ya da renk).
- Bölüm zorluğu siparişe göre ayarlanır. Pahalı sipariş daha az hamle, daha fazla engel ya da Ağır Yük kuralları demek; ucuz sipariş kolay ve hızlı bir bölüm.
- **Kaybedilen pahalı sipariş:** Sipariş kaybolmaz ama memnuniyet biraz düşer; yeniden denenebilir.
- **Uzak rota** kamyonu daha uzun süre bağlar; kartta süre açıkça yazar.
- Böylece oyuncu her seçimde düşünür: garantici mi oynayacak, risk mi alacak?
- Bütün oranlar `balance.json` → `orders.difficulty` içinde tutulur.

### 8. Küçük düzeltmeler
- **Personel paneli:** İsim kartın üst kenarına yapışık, kişilik satırı portrenin altına taşıyor. Düzen temizlenecek, metinler taşmayacak.
- Bütün panellerde metin taşması kontrol edilecek (iPhone genişliği).

### Kurallar
- **Sadece ücretsiz kaynaklar**, `CREDITS.md` güncel.
  - Parça modelleri: Kenney, Quaternius ya da kendi basit 3D modellerimiz.
  - Sahne ışığı: URP.
  - Ses: Kenney.
- Mekanik kurallar ve onaylı ekonomi değişmez (7. maddedeki zorluk ayarı hariç).
- Her adımdan sonra kod gizli repoya, web build `/unity/`'ye, PROGRESS.md güncellenir.
- Sabah için Türkçe **"Sabah özeti"** yazılır. Her adım için **önce/sonra ekran görüntüsünü** `docs/progress_shots/` klasörüne koy; Mehmet telefondan açmadan da farkı görebilsin.
- Acele yok: bu turun ölçüsü özellik sayısı değil, his.

### 9. Kaybetmenin bedeli (Mehmet'in kararı + öneriler)
Şu an kaybetmenin hiçbir bedeli yok: +5 hamle ücretsiz, "Yeniden dene" sınırsız, sipariş kaybolmuyor. Yeni kurallar:

- **Bölüm kaybedilirse sipariş gider.** Müşteri işi başka firmaya verir. Kayıp kartında bunu bir cümle anlatır: "Müşteri beklemedi, iş başka firmaya gitti."
  - Sipariş listeden düşer, yerine yeni bir sipariş gelir.
  - Kamyon boşta kalır; oyuncu sıradaki siparişi seçip oynar.
  - "Yeniden dene" düğmesi siparişli bölümlerde **kalkar**. Kayıp kartında sadece "+5 hamle" (koşulları aşağıda) ve "Siparişi bırak" olur.
  - Bölüm sırası ilerlemez: sıradaki siparişte aynı bölüm (aynı tahta tohumu) tekrar oynanır. Oyuncu bölümü atlayamaz, sadece siparişi kaybeder.
- **+5 hamle** (merge'de +10 üretim hakkı):
  - Günde 1 kez ücretsiz (sayaç gece yarısı sıfırlanır).
  - Sonrası parayla: o siparişin kazancının yaklaşık %15'i, en az €150.
  - İleride ödüllü reklamla da alınabilecek (şimdilik sadece kod kancası, reklam yok).
  - Bölüm başına en fazla 2 kez.
- **Memnuniyet:**
  - Orta ya da zor siparişi kaybetmek memnuniyeti biraz düşürür.
  - Kolay sipariş kaybında memnuniyet düşmez; ama sipariş yine gider.
- **Kazanma serisi** (Royal Match tarzı):
  - Art arda kazanılan siparişli bölümler bir sayaç oluşturur: 1, 2, 3+.
  - Her seviye bir sonraki bölüme hazır bir başlangıç hediyesi verir: roket → roket + bomba → roket + bomba + forklift (merge'de karşılığı: başlangıçta ekstra üst seviye eşya).
  - Kaybedince seri sıfırlanır. Seri rozeti bölüm başlangıç kartında ve haritada görünür.
- **Depo işi:** Kaybedilirse ödül yok, sipariş olmadığı için gidecek bir şey de yok. "Yeniden dene" serbest. Seri etkilenmez.
- **Ağır Yük:** Kurallar aynı. Pahalı ağır yük siparişini kaybetmek orta/zor sayılır.
- **Can sistemi yok.** Enerjiyi filo sağlıyor.
- **Sayılar `balance.json` içinde:** `lose.extraMovesDailyFree`, `lose.extraMovesPriceShare`, `lose.extraMovesMin`, `lose.maxExtraPerLevel`, `lose.satisfactionDrop.{easy,medium,hard}`, `streak.rewards`.

## 16. Build 42 sonrası: düzeltmeler, güçlendirici birleşmeleri, tempo ve "kazanma hissi" (10 Aralık)

Mehmet build 42'yi oynadı. Görüşü: "Adım adım ilerliyoruz, test aşaması için istediğim noktaya yaklaşıyoruz ama hedeften hâlâ uzağız." Sıra öneme göre; acele yok. Bu gece bitmeyen maddeler bir sonraki geceye kalır, ama yapılan her şey kaliteli olmalı.

### 1. Hızlı düzeltmeler
- **Geri okla kaçış:** Siparişli bölümde geri oka basınca onay kartı çıkar: "Siparişi bırakıyor musun? Müşteri işi başka firmaya verir." Evet derse sipariş gider (kayıp kuralı aynen, seri sıfırlanır); Hayır derse bölüme döner. Depo işinde onay gerekmez.
- **"Sipariş seç" çift düğme (15-6 düzelmemiş):** Haritada üstte büyük bir "Sipariş seç" düğmesi, altta araç kartlarında yine "Sipariş seç" var. **Tek düğme kalacak:**
  - Ekranın altındaki büyük ana düğme: "Sipariş seç". Boşta olan ilk aracı (en uygun olanı) alır ve onun sipariş panelini açar.
  - Araç kartlarında düğme yok, sadece durum görünür. Karta dokunmak o aracı seçer; ana düğme onun için çalışır.
  - Bütün araçlar yoldaysa ana düğme "Depo işi" olur.
  - **Rota düğmesi kalır** (Mehmet beğendi).
- **Araç modeli:** "Yeni araç" sahnesinde, garajda, haritada ve yükleme sahnesinde her araç türünün **kendi modeli** olmalı: Panelvan = van, 7,5 t = kasalı kamyon, 18 t = tır. Şu an hep aynı yeşil pikap görünüyor. Kenney Car Kit gibi ücretsiz (CC0) setlerde van ve kamyon var; gerekirse basit kasalı kamyon modelini kendimiz yaparız.

### 2. Güçlendirici birleşmeleri (patlatma)
İki güçlendirici yan yana kaydırılınca birleşik ve **daha büyük** etki olmalı (şu an yok):

| Birleşim | Etki |
|---|---|
| Roket + roket | Artı şeklinde: satır ve sütun birlikte |
| Roket + bomba | 3 satır + 3 sütun genişliğinde dev artı |
| Bomba + bomba | 5×5 dev patlama |
| Forklift + roket | O renkteki bütün parçalar rokete döner ve sırayla ateşlenir |
| Forklift + bomba | O renkteki bütün parçalar bombaya döner ve patlar |
| Forklift + forklift | Bütün tahta temizlenir (en büyük an) |

**Efektler** (Mehmet: "henüz istediğim seviyede değil"):
- Her güçlendiricinin kendi görsel imzası olsun: roket iz bırakarak uçsun, bomba şok dalgası ve kıvılcım saçsın, forklift parlayan ışınlarla rengi toplasın.
- Birleşimlerde ekran sarsıntısı, beyaz parlama, ağır çekim anı (0,15 sn) ve daha tok ses.
- Bunlar Toon Blast ve Royal Match'teki büyük anlar gibi hissettirmeli.

**Bölüm sonu finali:** Bölüm kazanılınca önce tahtada **kullanılmamış güçlendiriciler** sırayla kendiliğinden patlar, sonra kalan hamleler roketlere dönüşüp ateşlenir. Her patlama küçük bonus para getirir; ekranda sayaç sayarak dolar.

### 3. Yükleme sahnesi: üçüncü ve odaklı tur
Üç turdur en zayıf ekran bu. Bu madde tek başına bir sahne turu:
- **Kamyon büyük olacak:** Ekranın genişliğini dolduran gerçek araç (araç türüne göre). Kasa açık, yan duvar yarı saydam, içi aydınlık.
- **Mekân:** Depo rampası, zeminde çizgiler, yanda forklift ve paletler, sıcak ışık, yumuşak gölgeler. Ekran boş ve soluk kalmayacak.
- **Parçalar:**
  - Hepsi aynı turuncu blok değil; sandık, koli, varil, paletli makine, cam işaretli kutu.
  - Malzeme dokusu ve kenar ışığı olsun.
  - Durak rengi küçük bir etiket olarak durur.
- **Alt bölüm:**
  - Bantlar kompakt olsun.
  - Bant bitince alan daralır ve kamyon büyür.
  - Düğmeler tek sıra ve okunaklı.
- **Ölçüt:** `docs/ref/agir_yuk_gemini.png` ile yan yana konunca aynı ailedenmiş gibi dursun.

### 4. Merge tahtası
- Başlangıçta tahta **daha dolu** olsun: eşyalar, streç filmler, yığınlar. Boş gri alan az olsun.
- Eşyalar daha büyük ve parlak olsun.
- Hedef şeridindeki simgeler net olsun: ürünün kendisi, yanında "2/3" gibi sayı.
- Örnek ekran: `docs/ref/merge_ornek_tasty_travels.png`.

### 5. Tempo: bölgeler çok erken açılıyor
**Sorun:** Oyuncu 8. seviyede, hiç şubesi yok, 2 aracı var, ama 5 bölgeden 3'ü açık ve bir sürü şehirde iş yapabiliyor. Bu oyun uzun soluklu planlanıyor; bu tempo çok hızlı.

**Yeni kurallar:**
- **Kademeli şehir açılımı:**
  - Başlangıç bölgesinde önce sadece merkez ve ona en yakın 2–3 şehir açık; diğer şehirler "keşfedilmemiş" ve sisli.
  - Yeni şehirler seviyeyle ya da yakınına şube açınca açılır.
  - Harita yavaş yavaş genişler.
- **Diğer başlangıç bölgeleri:** 5. seviye / €60.000 yerine **seviye 15 + en az 1 şube** ya da yüksek bir fiyat.
- **Kilitli bölgeler** (`map_de_full.json` içindeki sayılar) yaklaşık iki katına çıkar: Bavyera 18, Kuzey 28, Doğu 40 civarı. Ek şart: bulunduğun bölgede en az 2 şube.
- **XP eğrisi** daha dik olmalı.
- **Hedef tempo:**
  - İlk yeni bölge yaklaşık 3–4 saatlik oyunda açılsın (birkaç günlük normal oyun).
  - İkinci bölge 10+ saat.
  - Simülasyonla kontrol et; tabloyu PROGRESS.md'ye yaz, onaya sun.

### 6. "Kazanma hissi" ve hedefler (oyuncuyu tutan katman)
Mehmet: "Oyuncu oynadıkça sürekli bir şeyler kazandığını hissetmeli ve kendine hedef koymalı. Şu an 'şu siparişi illa teslim etmeliyim' hissi yok."

Öncelik sırasıyla:
1. **Müşteri sözleşmeleri** (bu en önemlisi, o "illa teslim etmeliyim" hissini verir):
   - Kurgu firma adlarıyla özel müşteriler. Örnekler: "Neckar Elektrik", "Schwarzwald Mobilya". Gerçek marka adı kullanılmaz.
   - Bir sözleşme şöyle olur: "3 gün içinde 5 teslimat → €X bonus + 10 🔧 + memnuniyet." Haritada ve sipariş panelinde ilerleme çubuğuyla görünür.
   - Süre yaklaştıkça kart kırmızıya döner ve uyarır.
   - Bitince büyük bir kutlama ve yeni bir sözleşme teklifi gelir.
2. **Günlük giriş ödülü:**
   - 7 günlük takvim, ödüller giderek büyür. 7. gün büyük bir sandık: joker + anahtar + para.
   - Seri kaçarsa takvim baştan başlamaz, olduğu günde bekler (cezalandırma yok).
3. **Günlük görevler:**
   - Günde 3 küçük görev. Örnekler: "3 teslimat yap", "1 kusursuz yükleme", "40 kırmızı araba patlat", "1 merge bölümü kazan".
   - Hepsi bitince günlük sandık açılır.
   - Haftalık büyük sandık: 7 günde 15 görev.
4. **Kilometre taşları ve sadakat:**
   - Şirket hedefleri panelinde ilerleme çubukları. Örnekler: "100. teslimat", "Filo: 5 araç", "İlk şube", "Şirket değeri €1 milyon".
   - Her taşta ödül ve kısa bir kutlama.
   - Ara sıra "Firmadan hediye: 3 anahtar" gibi sürpriz paketler gelir (günde en fazla bir).
5. **"Sen yokken"** özeti (mevcut), ödül anı gibi büyütülür: sayaçlar sayarak dolar.

Bütün ödül sayıları `balance.json` içinde tutulur. Ekonomi bozulmamalı: ödüller ağırlıkla joker, anahtar ve hızlandırma olsun, para küçük kalsın.

### Kurallar
- §11 ve §15'teki kurallar aynen geçerli: ücretsiz kaynak, her adımda gönder ve yayınla, önce/sonra ekran görüntüleri `docs/progress_shots/` altına, sabah özeti.
- **Önemli:** Bir adımı yetiştiremeyeceksen yarım bırakma; bitmiş adımları kaliteli yayınla, kalanı PROGRESS.md'de "sıradaki" olarak yaz.

## 17. Build 47 sonrası (10 Aralık sabahı)

**Onaylananlar:**
- 16-1, 16-2 ve 16-5 yapıldı.
- Tempo tablosu Mehmet'in onayına sunuldu (sayılar aşağıda yorumlanırsa uygulanır).
- Sıra: **16-3, 16-4 ve 16-6 devam ediyor.** Bu bölümdeki yeni maddeler onlarla birlikte yapılır.

### 1. Çift yükleme ekranı → tek, güzel açılış ekranı
**Sorun:** Önce Unity'nin yükleme ekranı çıkıyor, ardından gri bir "Veriler yükleniyor…" ekranı geliyor (ekran görüntüsü: `docs/ref/test038/veriler_yukleniyor.png`). Siyah bantlar var ve iki ayrı ekran rahatsız ediyor.

**Çözüm:**
- **Tek bir açılış ekranı:**
  - Logo "Transportmeister" (rozet stili).
  - Altında bir yolda ilerleyen kamyon animasyonu, ilerleme çubuğu, dönen ipuçları ("İpucu: Kapıya yakın kutular ilk durağa iner").
  - Arkada harita ya da depo görseli. Siyah bant yok, ekranın tamamı.
- **Veriler ayrıca beklenmesin:**
  - JSON verileri ya build'e gömülür ya da Unity yüklenirken paralel çekilir.
  - Oyun açıldığında ikinci bir bekleme ekranı olmamalı.
  - Gerekirse aynı açılış ekranı tek bir ilerleme çubuğuyla devam eder.
- HTML yükleyici ile oyun içindeki ilk ekran **aynı görsel** olsun, geçiş fark edilmesin.

### 2. Güçlendirici birleşmeleri: koreografi (Mehmet: "akıcı değil")
Birleşim efektleri var, ama "bir anda patlıyor" hissi veriyor. Her birleşim kısa bir **koreografiyle** oynanmalı. Toplam süre 0,8–1,4 sn; dokunuş çok hızlı tekrarlanırsa hızlansın.

- **Roket + roket:**
  1. İki roket birbirine doğru kayar ve iç içe girer.
  2. Ortada birlikte dönerek hızlanır (0,4 sn, artan vınlama).
  3. Kısa bir parlamayla biri satır, diğeri sütun boyunca iz bırakarak fırlar.
  4. Geçtikleri parçalar sırayla (dalga gibi) patlar.
- **Roket + bomba:** Bomba roketleri yutar, büyüyerek titrer (0,4 sn), sonra 3 satır ve 3 sütun boyunca kalın roket demetleri aynı anda fırlar.
- **Bomba + bomba:** İki bomba birleşip büyük bir bombaya dönüşür, ekran hafifçe kararır, şişer, sonra 5×5 şok dalgası halka halka yayılır.
- **Forklift + roket/bomba:** Forklift o renkteki parçalara tek tek ışın atar. Her biri sırayla rokete/bombaya dönüşür (hızlı tıklama sesleri), sonra hepsi sırayla ateşlenir.
- **Forklift + forklift:** İki forklift birleşir ve tahtanın bir kenarından diğerine **süpürge gibi** geçer. Önünde parçalar dalga dalga patlar, arkasında parıltı bırakır. Sonunda "Tahta temiz!" yazısı ve büyük kutlama.
- **Genel:**
  - Parçalar patlarken birden değil dalga hâlinde kaybolsun (merkezden dışarı ya da güzergâh boyunca, 20–40 ms aralıkla).
  - Kıvılcım, toz ve küçük kutu parçaları saçılsın.
  - Düşüş sonrasında hafif esneme olsun.
  - Kombinasyon sırasında yeni giriş kilitlenir. Bittiğinde tahta akıcı şekilde dolar.

### 3. Yükleme sahnesi hâlâ aynı (16-3)
- Mehmet'in build 47 görüntüsü: `docs/ref/test038/yukleme_build47.png`. Sahne neredeyse değişmemiş; bu, bir sonraki işin **ilk** maddesi.
- 16-3'teki tarif geçerli. Ek gözlemler:
  - **Tavan:** Üst kısımda anlamsız gri şeritler ve askılar var. Ya gerçek bir depo tavanı olsun ya da hiç olmasın; kamera kamyona yaklaşsın.
  - **Bantlar ve ara alan:** Alt bant alanı hâlâ ekranın üçte birini kaplıyor ve çoğu boş gri. Boş bantlar gizlensin. Ara alan iki küçük slot olarak kamyonun yanına alınsın.
  - **Kamyon:** Kasanın içi düz turuncu bloklarla dolu, kamyon ise ekranın ancak üçte biri. Kamyon ekranın en az %60'ını kaplasın ve içindeki parçalar gerçek nesneler gibi görünsün.

### Sıra
1. 17-1 Tek açılış ekranı (kısa iş).
2. 16-3 + 17-3 Yükleme sahnesi.
3. 17-2 Birleşim koreografileri.
4. 16-4 Merge tahtası.
5. 16-6 Kazanma hissi (sözleşmeler → günlük giriş ödülü → günlük görevler → kilometre taşları).

Kurallar aynen geçerli.

## 18. Test notları (10 Aralık öğlen, Mehmet)

### 1. HATA: Zor bölümlerden sonra eksik kargo gönderimi
- Zor (ve bazen Orta) siparişlerde bölüm **kazanıldığı hâlde** yükleme eksik gönderimle bitiyor ("Eksik gönder %9x").
- **Şüphe:** Zorlukla blast'a eklenen ek kasalar (`extraCrates` 1/3) ya da kamyon büyüklüğüne göre artan kasa hedefi ile kamyon kapasitesi ve yükleme parçaları arasında uyumsuzluk var.
- **Kural:** Bulmaca kazanıldıysa yükleme **her zaman %100** sığar, eksik gönderim çıkmaz. "Eksik gönder" sadece oyuncu Ağır Yük'te kendisi yarım bırakmayı seçerse vardır.
- Bütün zorluk × araç × durak sayısı kombinasyonları için otomatik bir kontrol yaz: bölüm hedefi = yüklenen parçalar = kamyona sığan.

### 2. Merge: hedefler net görünsün
- Üstteki hedef şeridinde her hedef büyük ve net olsun: ürünün kendisi (eşya ikonuyla aynı), altında "0/2" sayacı.
- Tamamlanan hedef yeşil tik alsın, sıradaki öne çıksın.
- **Hedefler gizli olmasın:** silüet, gri, "?" ya da kapalı kart kullanma. Ürün baştan tam renkli ve açıkça görünsün.
- Hedef şeridi tahtanın ya da başka bir panelin arkasında kalmasın; küçük ekranda (iPhone) da tam görünsün.

### 3. Merge: tamamlanan ürün tahtadan gitsin
- Hedefteki ürün üretildiği anda **tahtadan kalkar** ve kavisli bir uçuşla üstteki hedef kartına gider (kart "pop" yapar, sayaç artar).
- Hücre boşalır. Şu an ürün tahtada kalıp yer kaplıyor.

### 4. Merge: somun ve vida tahtada hazır durmasın
- Yan zincir eşyaları (vida → somun → 🔧) başlangıçta tahtaya konmaz.
- Ana zincirde her birleştirmede küçük bir şansla (örneğin %15) birleşmenin yanına bir **vida** düşer. Vidalar birleşerek somun, somunlar birleşerek İngiliz anahtarı olur. Anahtar oluşunca tahtadan kalkar ve sayaca uçar.
- Yani anahtar, birleştirdikçe "çalışarak" kazanılır.

### 5. Merge: başlangıçtaki anlamsız eşyalar
- Bazen başlangıçta hazır bir **posta çuvalı** (zincirin en üstü) duruyor: ne birleşiyor ne hedefe yarıyor. Bu yasak:
  - Başlangıç tahtasındaki her eşya ya bir hedef zincirine ait ve birleştirilebilir (o zincirin en üst basamağı değil) olmalı, ya da hedefin kendisi olmalı ve hemen hedefe uçmalı.
  - Zincirin en üst basamağı hedef değilse tahtaya hiç konmaz.
  - Ödül eşyaları (para destesi gibi) dokununca toplanır ve tahtadan kalkar.
- Bunu da bölüm üretici kontrolüne ekle: tahtada "işe yaramayan" eşya kalmasın.

### Sıra
§18'in 1. maddesi bir hata olduğu için **önce** yapılır. Sonra 18-2…5. Ardından 17'den kalanlar ve 16-6 (kazanma hissi, arayüz).
