# Transportmeister — Unity planı

Bu belge, PC'deki Claude Code oturumunun Unity sürümünü kurarken okuyacağı kaynak. Kurallar ve sayılar web prototipinde (bu repo) denendi. Unity sürümü aynı veri dosyalarını kullanır.

## Kararlar (Mehmet ile, Aralık 2026)

- **Tür:** Sort bulmaca ("emek") + nakliye şirketi yönetimi ("büyüme"). Oyuncu sıfırdan bir imparatorluk kurduğunu hissetmeli. Oyun zorlaşmalı ama oyuncuyu bıraktırmamalı.
- **Hedef pazar:** Mobil, dikey ekran. Önce Android, hedef bölge ABD. Bölge haritaları seçilebilir; ilk harita Almanya.
- **İsim:** Mağazada "Transportmeister" kalır, "Transport Master" değil. Alt başlık örneği: "Transportmeister: Truck Loading Tycoon".
- **Yükleme = ters Tetris:**
  - Kasa üstten görünür: kabin üstte, kapı altta.
  - Kutu kapıdan girer, kabine doğru kayar ve bir engele çarpınca durur.
  - Parçalar Tetris şekilli: 1x1, 1x2, I3, L3, 2x2, T4, L4, S4, I4. Oyuncu parçayı döndürüp sütunu seçer.
- **Durak kuralı:** Her katın her sütununda, kapıdan içeri doğru durak numarası azalamaz. Kapıya yakın kutular ilk durağa iner; dolayısıyla en son inecek kutular önce yüklenir.
- **Katlar:** Bir kat dolunca yeşil ve yarı saydam olur, yükleme üst kata geçer. Her dolu kat +%5 bonus getirir.
- **Bantlar:** 4 bant var ve her bantta sadece öndeki parça alınabilir. 2 kutuluk ara alan var. "Geri al" son yerleştirilen parçayı banda döndürür, ama kusursuz yükleme bonusunu (+%10) kaybettirir.
- **Ekspres siparişler:** İsteğe bağlı ve süreli. Süresinde yüklenirse ×1,5 ödenir; süre kaçarsa ceza yok, normal ücret ödenir.
- **Öğretici:** İlk yüklemede oyun kendini oynatarak gösterir. Hedef kitle deneyimli mobil oyuncu olduğu için kısa tutulur.
- **Şoförler 1–5 yıldız:**
  - Yıldız hızı, yakıtı, gecikme riskini ve maaşı belirler.
  - Tecrübe kazanarak ya da şirkette eğitilerek yıldız artar.
  - 5 yıldızlı şoför yüklemeyi otomatik yapar; oyuncu isterse yine oynar.
- **Ucuz şoför:** Yükü asla kaybetmez. Sadece daha yavaş gider ve daha çok yakıt harcar.
- **Çevrimdışı kazanç:** Yolculuklar zaman damgasıyla ilerler, oyuncu yokken de teslimat yapılır.
- **Şube:** Şube olan şehirde daha çok ve tam ücretli sipariş çıkar.
- **İleride:** Uçak ve gemi, yönetici kadrosu, borsaya açılma, yeni bölgeler.
- **Görsel hedef:** Low-poly, sıcak ve sade bir stil; gerçek harita verisi oyunun stiline uydurulur.
  - Harita için aday paketler: Real World Terrain veya Global Roads & Traffic.
  - Yollar için: EasyRoads3D (Vali projesinde de kullanılacak).
  - OpenStreetMap kullanıldığı için oyunda "© OpenStreetMap" yazısı gösterilmeli.

## Veri (tek kaynak)

- `data/map_de.json`: şehirler, otoyollar, km değerleri, ana hat. Haritadaki konum: `x = (lon - minLon) * cos(49.4°)`, `y = maxLat - lat`.
- `data/balance.json`: ekonomi, araçlar (w, h, layers), şoför yıldız tabloları, aşamalar, parça şekilleri.
- Unity tarafında bu dosyalar `Assets/StreamingAssets/data/` klasörüne kopyalanır (ya da TextAsset olarak okunur). Değerler koda gömülmez.

## Web prototipinde kanıtlanmış mantık (C#'a taşınacak)

Referans dosya: `src/index.template.html`.

- **`genPuzzle(W, H, NL, stops, target, shapes)`:**
  - Her kat için satırları duraklara bantlar halinde böler; 1. durak kapı tarafına düşer.
  - Satır sırasıyla açgözlü (greedy) döşeme yapar ve 1x1 parçayı yedek olarak kullanır.
  - Doluluk hedefe inene kadar üst katın kapı tarafındaki parçaları çıkarır.
  - Parçaları yükleme sırasına yakın dizer ve hafifçe karıştırır.
- **`slide(x)`:** Parça kapı konumundan girer ve sığdığı sürece bir sıra yukarı kayar.
- **`lifoOK`:** Her sütunda kapıdan içeri doğru durak numarası azalmamalı.
- **Ekonomi:**
  - Ödeme = birim × km × `payPerCellKm` × (şube varsa 1, yoksa 0,8).
  - Yolculuk süresi = km / (hız × yıldız hız çarpanı).
  - Çarpanlar: eksik yük ×0,9, kusursuz ×1,1, her dolu kat +%5, ekspres ×1,5.

## Unity kurulumu

- Unity 6.6 ve URP kullanılır. Proje yolu: `C:\Users\nisam\Desktop\Meister_games\Transportmeister`.
- Kaynak kod ayrı ve **gizli** bir repoda tutulur: `mehmetustattsc/transportmeister-unity`. Unity `.gitignore` eklenir, büyük dosyalar için Git LFS kullanılır.
- Klasör yapısı:
  - `Assets/_Project/Scripts/{Core,Data,Map,Loading,Economy,Drivers,UI}`
  - `Assets/_Project/Scenes`
  - `Assets/_Project/Prefabs`
- Sentry kullanılmayacak.

## İlk kilometre taşı (bu akşam)

1. Proje kurulur, JSON verileri okunur (`GameData`).
2. Yükleme sahnesi hazırlanır:
   - Kamera üstten ve hafif açılı bakar.
   - Kasa ızgarası ve kutular yer tutucu 3D kutularla çizilir.
   - 4 bant, ara alan, döndürme, kayma animasyonu, kat geçişi ve yeşil saydam kat çalışır.
   - Durak kuralı uygulanır, Geri al ve Yola çık düğmeleri çalışır.
3. Sahne Android'de denenir.

Harita, filo ve şoförler 2. kilometre taşına kalır.

## Çalışma tercihi

Mehmet her değişiklikten sonra tam test ya da tarayıcı testi istemiyor. Sadece hızlı kontroller yapılsın; hataları kendisi bildirir.
