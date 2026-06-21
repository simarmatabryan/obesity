# 📄 QUICK REFERENCE - PANDUAN CEPAT

## 🎯 RINGKAS FITUR & NILAI YANG VALID

### 📋 Format JSON untuk /predict API

```json
{
  "Gender": "Male / Female",
  "Age": <angka integer>,
  "Height": <angka desimal (cm)>,
  "Weight": <angka desimal (kg)>,
  "family_history": "yes / no",
  "FAVC": "yes / no",
  "FCVC": <angka desimal>,
  "NCP": <angka desimal>,
  "CAEC": "no / Sometimes / Frequently / Always",
  "SMOKE": "yes / no",
  "CH2O": <angka desimal (liter)>,
  "SCC": "yes / no",
  "FAF": <angka desimal (jam/minggu)>,
  "TUE": <angka desimal (jam/hari)>,
  "CALC": "no / Sometimes / Frequently / Always",
  "MTRANS": "Public_Transportation / Walking / Automobile / Bike / Motorbike"
}
```

---

## 📊 TABEL NILAI VALID UNTUK SETIAP FITUR

| Fitur | Tipe | Nilai Valid | Keterangan |
|-------|------|------------|-----------|
| **Gender** | Kategori | `Male`, `Female` | Jenis Kelamin |
| **Age** | Angka | Integer (misal: 25) | Usia dalam tahun |
| **Height** | Angka | Desimal (misal: 175.5) | Tinggi dalam cm |
| **Weight** | Angka | Desimal (misal: 80.0) | Berat dalam kg |
| **family_history** | Kategori | `yes`, `no` | Ada riwayat keluarga overweight? |
| **FAVC** | Kategori | `yes`, `no` | Sering makan makanan berkalori tinggi? |
| **FCVC** | Angka | Desimal (0.0-3.0) | Frekuensi sayuran per minggu |
| **NCP** | Angka | Desimal (1-4) | Jumlah makan utama per hari |
| **CAEC** | Kategori | `no`, `Sometimes`, `Frequently`, `Always` | Makan snack antar jam? |
| **SMOKE** | Kategori | `yes`, `no` | Status perokok? |
| **CH2O** | Angka | Desimal (1-3) | Konsumsi air putih (liter/hari) |
| **SCC** | Kategori | `yes`, `no` | Menghitung kalori? |
| **FAF** | Angka | Desimal (0-2) | Aktivitas fisik (jam/minggu) |
| **TUE** | Angka | Desimal (0-4) | Waktu teknologi (jam/hari) |
| **CALC** | Kategori | `no`, `Sometimes`, `Frequently`, `Always` | Konsumsi alkohol? |
| **MTRANS** | Kategori | `Public_Transportation`, `Walking`, `Automobile`, `Bike`, `Motorbike` | Mode transportasi |

---

## 🌐 ENDPOINTS TERSEDIA

| Method | URL | Deskripsi |
|--------|-----|----------|
| GET | `/` | Halaman utama dengan form |
| POST | `/predict` | Prediksi risiko obesitas |
| GET | `/health` | Health check server |
| GET | `/results` | Dashboard hasil |
| GET | `/api/analysis` | Data analisis (JSON) |
| GET | `/api/results-json` | Download semua hasil |

---

## 💡 CONTOH REQUEST/RESPONSE

### Contoh 1: Pria Sehat
```bash
curl -X POST http://localhost:5001/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Gender": "Male",
    "Age": 28,
    "Height": 175.0,
    "Weight": 75.0,
    "family_history": "no",
    "FAVC": "no",
    "FCVC": 3.0,
    "NCP": 3,
    "CAEC": "no",
    "SMOKE": "no",
    "CH2O": 2.5,
    "SCC": "yes",
    "FAF": 4.0,
    "TUE": 2.0,
    "CALC": "no",
    "MTRANS": "Walking"
  }'
```

**Response:**
```json
{
  "success": true,
  "cluster": 0,
  "risk_level": "Low Risk",
  "distance": 1.23,
  "description": "Risiko Obesitas Rendah",
  "color": "success",
  "recommendations": [...]
}
```

### Contoh 2: Wanita dengan Risiko Sedang
```bash
curl -X POST http://localhost:5001/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Gender": "Female",
    "Age": 35,
    "Height": 162.0,
    "Weight": 85.0,
    "family_history": "yes",
    "FAVC": "yes",
    "FCVC": 1.5,
    "NCP": 3,
    "CAEC": "Sometimes",
    "SMOKE": "no",
    "CH2O": 1.5,
    "SCC": "no",
    "FAF": 1.0,
    "TUE": 3.5,
    "CALC": "Sometimes",
    "MTRANS": "Automobile"
  }'
```

**Response:**
```json
{
  "success": true,
  "cluster": 1,
  "risk_level": "Medium Risk",
  "distance": 2.56,
  "description": "Risiko Obesitas Sedang",
  "color": "warning",
  "recommendations": [...]
}
```

---

## 🚀 QUICK START (3 LANGKAH)

### 1️⃣ Setup
```bash
cd /Users/brigittathetrasakti/obesity_kmeans
source venv/bin/activate
python train.py  # Jika model belum ada
```

### 2️⃣ Jalankan
```bash
python app.py
```

### 3️⃣ Gunakan
- Browser: http://localhost:5001
- API: POST http://localhost:5001/predict dengan JSON data

---

## ✅ CHECKLIST SEBELUM SUBMIT DATA

- [ ] Semua 16 fitur ada di JSON
- [ ] Gender: `Male` atau `Female` (case-sensitive)
- [ ] Age: angka positif (misal: 25)
- [ ] Height: desimal dalam cm (misal: 175.5)
- [ ] Weight: desimal dalam kg (misal: 80.0)
- [ ] family_history: `yes` atau `no`
- [ ] FAVC: `yes` atau `no`
- [ ] FCVC: desimal 0.0-3.0
- [ ] NCP: desimal 1-4
- [ ] CAEC: `no`, `Sometimes`, `Frequently`, atau `Always`
- [ ] SMOKE: `yes` atau `no`
- [ ] CH2O: desimal 1-3
- [ ] SCC: `yes` atau `no`
- [ ] FAF: desimal 0-2
- [ ] TUE: desimal 0-4
- [ ] CALC: `no`, `Sometimes`, `Frequently`, atau `Always`
- [ ] MTRANS: `Public_Transportation`, `Walking`, `Automobile`, `Bike`, atau `Motorbike`

---

## 📍 ARTI HASIL PREDIKSI

| Risk Level | Cluster | Warna | Arti | Aksi |
|-----------|---------|-------|------|------|
| **Low Risk** | 0 | 🟢 Green | Risiko rendah, gaya hidup baik | Pertahankan |
| **Medium Risk** | 1 | 🟡 Yellow | Risiko sedang, perlu peningkatan | Tingkatkan aktivitas |
| **High Risk** | 2 | 🔴 Red | Risiko tinggi, konsultasi dokter | Segera action |

---

## 🔐 TIPS KEAMANAN

1. ✅ Selalu validasi input sebelum submit
2. ✅ Jangan share API endpoint jika public
3. ✅ Backup file `prediction_results.json` secara berkala
4. ✅ Gunakan HTTPS untuk production

---

**Perlu bantuan? Baca DOKUMENTASI_LENGKAP.md**
