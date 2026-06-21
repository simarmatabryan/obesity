# 📖 REFERENSI NAMA FITUR (FEATURE NAMES REFERENCE)

## 🔤 PENJELASAN SETIAP FITUR

### Bagian 1: DATA DEMOGRAFIS

#### `Gender`
- **Kepanjangan:** -
- **Arti:** Jenis Kelamin
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `Male`, `Female`
- **Contoh:** `"Gender": "Male"`
- **Penjelasan:** Menunjukkan jenis kelamin responden

---

#### `Age`
- **Kepanjangan:** -
- **Arti:** Usia
- **Tipe Data:** Angka Integer
- **Range Tipikal:** 1 - 150
- **Contoh:** `"Age": 25`
- **Penjelasan:** Usia responden dalam satuan tahun

---

#### `Height`
- **Kepanjangan:** -
- **Arti:** Tinggi Badan
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Centimeter (cm)
- **Contoh:** `"Height": 175.5`
- **Penjelasan:** Tinggi badan responden dalam cm

---

#### `Weight`
- **Kepanjangan:** -
- **Arti:** Berat Badan
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Kilogram (kg)
- **Contoh:** `"Weight": 80.0`
- **Penjelasan:** Berat badan responden dalam kg

---

### Bagian 2: RIWAYAT KESEHATAN

#### `family_history`
- **Kepanjangan:** Family History of Overweight
- **Arti:** Riwayat Keluarga dengan Overweight
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `yes`, `no`
- **Contoh:** `"family_history": "yes"`
- **Penjelasan:** Apakah ada keluarga (orang tua, kakak, adik) yang pernah mengalami overweight/obesitas?

---

### Bagian 3: KEBIASAAN MAKAN

#### `FAVC`
- **Kepanjangan:** Frequent consumption of high caloric food
- **Arti:** Sering Mengkonsumsi Makanan Berkalori Tinggi
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `yes`, `no`
- **Contoh:** `"FAVC": "yes"`
- **Penjelasan:** Apakah responden sering makan makanan berkalori tinggi? (fast food, gorengan, makanan manis, dll)

---

#### `FCVC`
- **Kepanjangan:** Frequency of Vegetable Consumption
- **Arti:** Frekuensi Konsumsi Sayuran
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Frekuensi per minggu (0.0 - 3.0)
- **Range Tipikal:** 0.0 - 3.0
- **Contoh:** `"FCVC": 2.5`
- **Penjelasan:** Berapa kali per minggu responden mengkonsumsi sayuran?
  - 0.0 = Tidak pernah
  - 1.0 = Sekali per minggu
  - 2.5 = 2-3 kali per minggu
  - 3.0 = Setiap hari

---

#### `NCP`
- **Kepanjangan:** Number of main meals per day
- **Arti:** Jumlah Makan Utama per Hari
- **Tipe Data:** Angka Desimal (Float)
- **Range Tipikal:** 1 - 4
- **Contoh:** `"NCP": 3`
- **Penjelasan:** Berapa kali responden makan makanan utama (pagi, siang, malam) dalam sehari?
  - 1 = Sekali sehari
  - 2 = Dua kali sehari
  - 3 = Tiga kali sehari (normal)
  - 4 = Empat kali sehari

---

#### `CAEC`
- **Kepanjangan:** Between meals food consumption
- **Arti:** Konsumsi Makanan antar Jam Makan Utama
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `no`, `Sometimes`, `Frequently`, `Always`
- **Contoh:** `"CAEC": "Sometimes"`
- **Penjelasan:** Seberapa sering responden makan snack/makanan ringan di luar jam makan utama?
  - `no` = Tidak pernah
  - `Sometimes` = Kadang-kadang
  - `Frequently` = Sering
  - `Always` = Selalu

---

#### `CH2O`
- **Kepanjangan:** Consumption of water daily
- **Arti:** Konsumsi Air Putih per Hari
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Liter (L)
- **Range Tipikal:** 1.0 - 3.0
- **Contoh:** `"CH2O": 2.5`
- **Penjelasan:** Berapa liter air putih yang dikonsumsi responden setiap hari?
  - 1.0 = 1 liter (kurang dari rekomendasi)
  - 2.0 = 2 liter (ideal)
  - 2.5 = 2.5 liter (bagus)
  - 3.0 = 3 liter (sangat bagus)

---

#### `CALC`
- **Kepanjangan:** Alcohol consumption
- **Arti:** Konsumsi Alkohol
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `no`, `Sometimes`, `Frequently`, `Always`
- **Contoh:** `"CALC": "Sometimes"`
- **Penjelasan:** Seberapa sering responden mengkonsumsi minuman beralkohol?
  - `no` = Tidak pernah
  - `Sometimes` = Kadang-kadang (misal 1-2 kali sebulan)
  - `Frequently` = Sering (misal seminggu sekali)
  - `Always` = Selalu/Rutin (misal setiap hari)

---

### Bagian 4: KEBIASAAN GAYA HIDUP

#### `SMOKE`
- **Kepanjangan:** -
- **Arti:** Status Perokok
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `yes`, `no`
- **Contoh:** `"SMOKE": "no"`
- **Penjelasan:** Apakah responden seorang perokok? (merokok secara rutin)

---

#### `SCC`
- **Kepanjangan:** Calories counting
- **Arti:** Menghitung Asupan Kalori
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** `yes`, `no`
- **Contoh:** `"SCC": "yes"`
- **Penjelasan:** Apakah responden terbiasa menghitung/memantau berapa kalori yang dikonsumsi setiap hari?

---

#### `FAF`
- **Kepanjangan:** Frequency of physical activity
- **Arti:** Frekuensi Aktivitas Fisik
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Jam per minggu (jam/minggu)
- **Range Tipikal:** 0.0 - 2.0 (dalam skala model ini)
- **Contoh:** `"FAF": 3.5`
- **Penjelasan:** Berapa jam per minggu responden melakukan aktivitas fisik/olahraga?
  - 0.0 = Tidak olahraga sama sekali
  - 1.0 = 1 jam per minggu
  - 3.5 = 3-4 jam per minggu (rekomendasi minimal)
  - 5.0+ = Lebih dari 5 jam per minggu (sangat baik)

---

#### `TUE`
- **Kepanjangan:** Time using technology
- **Arti:** Waktu Penggunaan Teknologi
- **Tipe Data:** Angka Desimal (Float)
- **Satuan:** Jam per hari (jam/hari)
- **Range Tipikal:** 0.0 - 4.0
- **Contoh:** `"TUE": 3.0`
- **Penjelasan:** Berapa jam per hari responden menggunakan perangkat teknologi? (smartphone, komputer, TV, dll)
  - 0.0 = Tidak sama sekali
  - 1.0 = 1 jam per hari
  - 3.0 = 3 jam per hari (sedang)
  - 4.0+ = 4 jam atau lebih per hari (banyak/excessive)

---

### Bagian 5: TRANSPORTASI

#### `MTRANS`
- **Kepanjangan:** Transportation used
- **Arti:** Mode Transportasi yang Digunakan
- **Tipe Data:** Kategori (Text)
- **Nilai Valid:** 
  - `Public_Transportation` (Transportasi Umum)
  - `Walking` (Berjalan Kaki)
  - `Automobile` (Mobil Pribadi)
  - `Bike` (Sepeda)
  - `Motorbike` (Sepeda Motor)
- **Contoh:** `"MTRANS": "Walking"`
- **Penjelasan:** Mode transportasi apa yang paling sering digunakan responden?
  - `Public_Transportation` = Naik bis, kereta, taxi, dll
  - `Walking` = Berjalan kaki (paling aktif)
  - `Automobile` = Mobil pribadi (least active)
  - `Bike` = Sepeda (aktif)
  - `Motorbike` = Sepeda motor (moderate)

---

## 📊 RINGKASAN SINGKAT

```
DATA DEMOGRAFIS:
- Gender: Male/Female
- Age: Integer (tahun)
- Height: Desimal (cm)
- Weight: Desimal (kg)

RIWAYAT KESEHATAN:
- family_history: yes/no

KEBIASAAN MAKAN:
- FAVC: yes/no
- FCVC: Desimal (0-3)
- NCP: Desimal (1-4)
- CAEC: no/Sometimes/Frequently/Always
- CH2O: Desimal (1-3 liter)
- CALC: no/Sometimes/Frequently/Always

GAYA HIDUP:
- SMOKE: yes/no
- SCC: yes/no
- FAF: Desimal (jam/minggu)
- TUE: Desimal (jam/hari)

TRANSPORTASI:
- MTRANS: Public_Transportation/Walking/Automobile/Bike/Motorbike
```

---

## ✨ TIPS PENTING

1. **CASE SENSITIVE:** Pastikan nilai kategori sesuai case (Gender: "Male" bukan "male")
2. **DESIMAL:** Gunakan titik (.) bukan koma untuk desimal: `3.5` bukan `3,5`
3. **RENTANG:** Perhatikan rentang nilai yang masuk akal (misal Age: 1-120)
4. **KONSISTENSI:** Gunakan satuan yang sama (cm untuk tinggi, kg untuk berat)

---

*Referensi Fitur - Updated 2024-06-14*
