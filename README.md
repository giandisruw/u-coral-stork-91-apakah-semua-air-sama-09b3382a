# Apakah Semua Air Sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/giandisruw/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/giandisruw/u-coral-stork-91-apakah-semua-air-sama-09b3382a/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Satu baris yang menjawab apakah semua air sama, dan kenapa — dengan pertanyaan balik yang tajam: kalau semua air sama, kenapa air mata asin, air hujan gratis, dan air botol berani minta Rp30 ribu?

## Entry

> Tidak. Kalau semua air sama, kenapa air mata asin, air hujan gratis, dan air botol berani minta Rp30 ribu?

(106 karakter, satu baris.)

## Cara memilih

Enam kandidat dinilai terhadap brief juri (menjawab pertanyaan + alasan, lucu, tajam, jelas, orisinal):

1. "Tidak — H2O-nya sama, tapi air matamu asin, air hujan tawar, dan air botol berani minta Rp30 ribu." — jawaban langsung, tapi datar; pernyataan, bukan pukulan.
2. "Tidak. Kalau semua air sama, kenapa air mata asin, air hujan tawar, dan air botol berani minta Rp30 ribu?" — pertanyaan balik yang tajam, tiga kontras rasa/harga.
3. "Tidak — semua air itu H2O, cuma yang satu diminum raja, yang satu diminum kuli, dan yang satu dijual Rp50 ribu." — kontras status bagus, tapi "raja vs kuli" terasa klise.
4. "Tidak. Air keran dan air gunung sama-sama H2O — bedanya yang satu bikin haus hilang, yang satu bikin gengsi naik." — lucu, tapi "gengsi" melemahkan punchline.
5. "Tidak — air yang sama membasahi raja dan kuli, tapi cuma air matamu yang tahu kenapa ia asin." — puitis, tapi alasannya samar; tidak langsung menjawab.
6. "Tidak. Sama-sama H2O, tapi air hujan jatuh gratis, air botol dijual mahal, dan air mata dibayar dengan rindu." — puitis dan manis, tapi "dibayar dengan rindu" kabur sebagai alasan.

**Pemenang: kandidat #2**, direvisi menjadi "air hujan gratis" (bukan "tawar") supaya kontras ketiganya makin tajam: asin (rasa) vs gratis (harga nol) vs Rp30 ribu (harga absurd). Bentuk pertanyaan memaksa juri menjawab sendiri — dan jawabannya sudah jelas: tidak sama.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only, deterministik, tanpa network, tanpa API key) menulis jawaban ke `/output/entry.txt` (fallback ke `./output/entry.txt` bila `/output` tidak bisa ditulis) dan memverifikasi byte yang tertulis sama persis dengan entry, panjang 1–140 karakter, satu baris.

## Reproducibility

- Jalankan `python3 main.py` dua kali: isi `/output/entry.txt` identik setiap kali (tidak ada randomness, tanggal, atau network).
- Verifikasi: `python3 -c "t=open('/output/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"` — harus mencetak 106 karakter, satu baris, tanpa newline.
- Tidak ada dependensi di luar Python 3 stdlib; tidak ada secret atau environment variable yang dibutuhkan.
