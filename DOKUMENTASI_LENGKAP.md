# 📚 DOKUMENTASI LENGKAP SISTEM PREDIKSI RISIKO OBESITAS

## 📋 Daftar Isi
1. [Pengenalan Sistem](#pengenalan-sistem)
2. [Penjelasan Fitur (Features)](#penjelasan-fitur)
3. [API Endpoints](#api-endpoints)
4. [Cara Penggunaan](#cara-penggunaan)
5. [Tingkat Risiko](#tingkat-risiko)
6. [Troubleshooting](#troubleshooting)

---

## 🎯 Pengenalan Sistem

Sistem ini menggunakan algoritma **K-Means Clustering** untuk memprediksi tingkat risiko obesitas seseorang berdasarkan:
- Data antropometrik (tinggi, berat badan)
- Gaya hidup (aktivitas fisik, konsumsi makanan)
- Riwayat kesehatan keluarga
- Kebiasaan sehari-hari

Sistem membagi hasil prediksi menjadi **3 kategori risiko**:
- 🟢 **Low Risk** (Risiko Rendah)
- 🟡 **Medium Risk** (Risiko Sedang)
- 🔴 **High Risk** (Risiko Tinggi)

---

## 📊 Penjelasan Fitur (Features)

### Data Demografis
| Nama | Kepanjangan | Penjelasan | Contoh |
|------|------------|-----------|---------|
| **Gender** | - | Jenis Kelamin | Male, Female |
| **Age** | - | Usia (tahun) | 25 |
| **Height** | - | Tinggi Badan (cm) | 175.5 |
| **Weight** | - | Berat Badan (kg) | 80.0 |

### Riwayat Kesehatan
| Nama | Kepanjangan | Penjelasan | Contoh |
|------|------------|-----------|---------|
| **family_history** | - | Riwayat Keluarga dengan Overweight | yes, no |

### Kebiasaan Makan & Minum
| Nama | Kepanjangan | Penjelasan | Contoh |
|------|------------|-----------|---------|
| **FAVC** | Frequent consumption of high caloric food | Sering mengkonsumsi makanan berkalori tinggi | yes, no |
| **FCVC** | Frequency of Vegetable Consumption | Frekuensi konsumsi sayuran per minggu | 2.5 |
| **NCP** | Number of main meals per day | Jumlah makan utama per hari | 3 |
| **CAEC** | Between meals food consumption | Konsumsi makanan/snack antar jam utama | Sometimes, Frequently, Always, no |
| **CH2O** | Consumption of water daily | Konsumsi air putih per hari (liter) | 2.5 |
| **CALC** | Alcohol consumption | Konsumsi alkohol | Sometimes, Frequently, Always, no |

### Gaya Hidup
| Nama | Kepanjangan | Penjelasan | Contoh |
|------|------------|-----------|---------|
| **SMOKE** | - | Status Perokok | yes, no |
| **SCC** | Calories counting | Menghitung asupan kalori | yes, no |
| **FAF** | Frequency of physical activity | Frekuensi aktivitas fisik per minggu (jam) | 3.5 |
| **TUE** | Time using technology | Waktu penggunaan perangkat teknologi per hari (jam) | 3.0 |
| **MTRANS** | Transportation used | Mode transportasi yang digunakan | Public_Transportation, Walking, Automobile, Bike, Motorbike |

---

## 🔌 API Endpoints

### 1. **GET** `/` - Halaman Utama
Menampilkan form input untuk prediksi risiko obesitas.

```
URL: http://localhost:5001/
Response: HTML Form
```

---

### 2. **POST** `/predict` - Prediksi Risiko Obesitas
Endpoint utama untuk memprediksi risiko obesitas berdasarkan data input.

**Request Format:**
```json
{
  "Gender": "Male",
  "Age": 25,
  "Height": 175.5,
  "Weight": 80.0,
  "family_history": "no",
  "FAVC": "yes",
  "FCVC": 2.5,
  "NCP": 3,
  "CAEC": "Sometimes",
  "SMOKE": "no",
  "CH2O": 2.5,
  "SCC": "no",
  "FAF": 3.5,
  "TUE": 3.0,
  "CALC": "Sometimes",
  "MTRANS": "Public_Transportation"
}
```

**Response Format (Sukses):**
```json
{
  "success": true,
  "cluster": 0,
  "risk_level": "Low Risk",
  "distance": 2.45,
  "description": "Risiko Obesitas Rendah",
  "color": "success",
  "recommendations": [
    "Pertahankan gaya hidup sehat Anda saat ini",
    "Lanjutkan aktivitas fisik teratur",
    "Jaga konsumsi nutrisi seimbang",
    "Terus pantau berat badan secara berkala"
  ]
}
```

**Response Format (Error):**
```json
{
  "success": false,
  "error": "Missing required fields. Required: ['Gender', 'Age', ...]"
}
```

**Curl Example:**
```bash
curl -X POST http://localhost:5001/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Gender": "Male",
    "Age": 25,
    "Height": 175.5,
    "Weight": 80.0,
    "family_history": "no",
    "FAVC": "yes",
    "FCVC": 2.5,
    "NCP": 3,
    "CAEC": "Sometimes",
    "SMOKE": "no",
    "CH2O": 2.5,
    "SCC": "no",
    "FAF": 3.5,
    "TUE": 3.0,
    "CALC": "Sometimes",
    "MTRANS": "Public_Transportation"
  }'
```

---

### 3. **GET** `/health` - Health Check
Mengecek apakah server sedang berjalan.

```
URL: http://localhost:5001/health
Response: 
{
  "status": "OK",
  "message": "K-Means Obesity Risk Prediction System is running"
}
```

---

### 4. **GET** `/results` - Dashboard Hasil Prediksi
Menampilkan dashboard dengan statistik dan grafik hasil prediksi.

```
URL: http://localhost:5001/results
Response: HTML Dashboard
```

---

### 5. **GET** `/api/analysis` - Data Analisis
Mengembalikan data statistik prediksi dalam format JSON.

**Response Format:**
```json
{
  "total": 42,
  "by_risk": {
    "Low Risk": 15,
    "Medium Risk": 20,
    "High Risk": 7
  },
  "results": [
    {
      "timestamp": "2024-06-14T10:30:45.123456",
      "input": {
        "Gender": "Male",
        "Age": 25,
        ...
      },
      "output": {
        "cluster": 0,
        "risk_level": "Low Risk",
        "distance": 2.45,
        "description": "Risiko Obesitas Rendah",
        ...
      }
    },
    ...
  ]
}
```

---

### 6. **GET** `/api/results-json` - Download Semua Hasil (Raw JSON)
Mengembalikan semua hasil prediksi tanpa modifikasi.

**Response Format:**
```json
{
  "success": true,
  "data": [
    {
      "timestamp": "2024-06-14T10:30:45.123456",
      "input": {...},
      "output": {...}
    },
    ...
  ]
}
```

---

## 💻 Cara Penggunaan

### Langkah 1: Persiapan
```bash
# Masuk ke direktori proyek
cd /Users/brigittathetrasakti/obesity_kmeans

# Aktifkan virtual environment
source venv/bin/activate

# Pastikan model sudah ada (jika belum, jalankan train.py)
python train.py
```

### Langkah 2: Jalankan Server
```bash
python app.py
```

**Output yang diharapkan:**
```
======================================================================
🏥 K-MEANS OBESITY RISK PREDICTION SYSTEM
   Sistem Prediksi Risiko Obesitas Berbasis K-Means Clustering
======================================================================

✅ Model berhasil dimuat!
   📊 Jumlah Cluster: 3 (Low Risk, Medium Risk, High Risk)
   🔢 Jumlah Features: 16
   ⚙️  Algoritma: K-Means Clustering

🚀 Memulai Flask Server...

📌 Akses Aplikasi:
   🌐 URL: http://localhost:5001
   📝 Form Input: http://localhost:5001/
   📊 Dashboard: http://localhost:5001/results
   💊 API Prediksi: POST http://localhost:5001/predict
   📈 API Analisis: GET http://localhost:5001/api/analysis
   🏥 Health Check: GET http://localhost:5001/health

======================================================================
```

### Langkah 3: Gunakan Aplikasi
- **Web Interface:** Buka http://localhost:5001 di browser
- **API Prediksi:** POST ke http://localhost:5001/predict dengan JSON data
- **Dashboard:** Lihat hasil di http://localhost:5001/results

---

## 📈 Tingkat Risiko

### 🟢 Low Risk (Risiko Rendah)
**Deskripsi:** Risiko Obesitas Rendah

**Rekomendasi:**
- ✅ Pertahankan gaya hidup sehat Anda saat ini
- ✅ Lanjutkan aktivitas fisik teratur
- ✅ Jaga konsumsi nutrisi seimbang
- ✅ Terus pantau berat badan secara berkala

---

### 🟡 Medium Risk (Risiko Sedang)
**Deskripsi:** Risiko Obesitas Sedang

**Rekomendasi:**
- ⚠️  Tingkatkan aktivitas fisik menjadi minimal 150 menit per minggu
- ⚠️  Kurangi makanan berkalori tinggi
- ⚠️  Perbanyak konsumsi sayuran dan buah-buahan
- ⚠️  Pantau berat badan secara rutin
- ⚠️  Pertimbangkan konsultasi dengan ahli gizi

---

### 🔴 High Risk (Risiko Tinggi)
**Deskripsi:** Risiko Obesitas Tinggi

**Rekomendasi:**
- 🚨 Segera konsultasi dengan dokter atau ahli gizi
- 🚨 Mulai program diet terstruktur
- 🚨 Tingkatkan aktivitas fisik secara bertahap
- 🚨 Kurangi konsumsi makanan berlemak dan gula
- 🚨 Monitor berat badan dan kesehatan secara berkala

---

## 🔍 Troubleshooting

### ❌ Error: "Model file not found!"
**Solusi:**
```bash
# Jalankan training terlebih dahulu
python train.py
```

### ❌ Error: "Port 5001 already in use"
**Solusi:** Ganti port atau matikan proses lain yang menggunakan port 5001
```bash
# Atau ubah port di app.py pada baris terakhir
app.run(debug=True, host='0.0.0.0', port=5002)
```

### ❌ Error: "Missing required fields"
**Solusi:** Pastikan semua 16 fitur ada di request JSON
- Lihat daftar fitur di bagian "Penjelasan Fitur"
- Periksa contoh request di `/predict` endpoint

### ❌ Server tidak merespons
**Solusi:**
1. Pastikan virtual environment sudah diaktifkan
2. Pastikan semua dependencies sudah terinstall: `pip install -r requirements.txt`
3. Cek apakah port 5001 tersedia

---

## 📁 Struktur File

```
obesity_kmeans/
├── app.py                          # Flask application utama ⭐
├── train.py                        # Script untuk training model
├── evaluate_model.py               # Script untuk evaluasi model
├── requirements.txt                # Dependencies
├── kmeans_model.pkl                # Model yang sudah dilatih
├── prediction_results.csv          # Hasil prediksi (CSV)
├── prediction_results.json         # Hasil prediksi (JSON)
├── Obesity prediction.csv          # Data training
├── templates/
│   ├── index.html                  # Form input
│   └── results.html                # Dashboard hasil
├── DOKUMENTASI_LENGKAP.md          # File ini ⭐
├── README.md
├── PANDUAN_KMEANS_FLASK.md
└── VISUALISASI_KMEANS.md
```

---

## 📞 Informasi Tambahan

**Algoritma:** K-Means Clustering dengan 3 cluster
**Model Library:** scikit-learn
**Web Framework:** Flask
**Database:** CSV & JSON files
**Port Default:** 5001

---

*Last Updated: 2024-06-14*
