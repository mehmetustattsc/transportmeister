# Transportmeister

Nakliye şirketi kurma oyunu. **Emek** kısmı bir yükleme bulmacası (sort), **büyüme** kısmı şirket yönetimi.

## Prototip (web)

- `data/map_de.json`: bölge dosyası (şehirler, otoyollar, km). Yeni bölge eklemek için `map_xx.json` yeterli.
- `data/balance.json`: ekonomi, araçlar, şoför yıldızları, aşamalar ve bulmaca kuralları.
- `src/index.template.html`: oyunun kendisi.
- `node build.mjs` komutu verileri sayfaya gömer ve `index.html` dosyasını üretir.

**Unity'ye geçişte** `data/*.json` dosyaları aynen kullanılır. Böylece prototipte ayarlanan denge kaybolmaz.

## Temel kurallar

- Kasa üstten görünür: kabin üstte, kapı altta. Kapıya yakın kutular ilk durağa ait olmalı. Her sütunda kapıdan içeri doğru durak numarası azalamaz.
- Bantlarda sadece öndeki kutu alınabilir. Ara alanda 2 kutu bekletilebilir.
- Kusursuz yükleme %10 bonus getirir. Eksik gönderilen yükten daha az para kazanılır.
- Şoförler 1–5 yıldızlıdır. Yıldız hızı, yakıtı, gecikme riskini ve maaşı belirler. Tecrübe ya da eğitimle yıldız artar. 5 yıldız ileride otomatik yüklemeyi açacak.
- Şube olan şehirde daha çok ve tam ücretli sipariş çıkar.
- Yoldaki araçlar oyuncu yokken de ilerler (çevrimdışı kazanç).
