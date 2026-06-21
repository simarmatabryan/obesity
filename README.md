# 🏥 Sistem Prediksi Risiko Obesitas K-Means

**Pengelompokan Risiko Obesitas Berdasarkan Gaya Hidup Menggunakan Algoritma K-Means**

Sistem ini menggunakan machine learning (K-Means Clustering) untuk mengelompokkan individu ke dalam kategori risiko obesitas berdasarkan faktor gaya hidup dan data demografis mereka.

## 📋 Fitur Utama

- **Algoritma K-Means**: Mengelompokkan data ke dalam 3 cluster risiko (Rendah, Sedang, Tinggi)
- **Web Interface**: Antarmuka web yang user-friendly dengan Bootstrap 5
- **Prediksi Real-time**: Prediksi instan setelah input data
- **Rekomendasi Kesehatan**: Saran khusus berdasarkan risiko yang diprediksi
- **Preprocessing Otomatis**: Encoding kategoris dan scaling fitur
- **Model Persistence**: Model yang sudah dilatih disimpan untuk prediksi cepat

## 🛠️ Instalasi

### 1. Clone atau Unduh Project
```bash
cd /path/to/obesity_kmeans
```

### 2. Buat Virtual Environment (Opsional tapi Disarankan)
```bash
python3 -m venv venv
source venv/bin/activate  # Di macOS/Linux
# atau
venv\Scripts\activate  # Di Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Cara Penggunaan

### Step 1: Melatih Model K-Means

```bash
python train.py
```

**Output yang Akan Terlihat:**
- Loading data dari CSV
- Encoding categorical features
- Scaling features
- Training K-Means dengan 300 epochs
- Cluster analysis dan risk level mapping
- Model saved sebagai `kmeans_model.pkl`

### Step 2: Menjalankan Flask Web Application

```bash
python app.py
```

**Kemudian:**
1. Buka browser dan akses: `http://localhost:5000`
2. Isi form dengan data Anda
3. Klik "Prediksi Risiko Saya"
4. Lihat hasil prediksi dan rekomendasi

## 📊 Struktur Data

### Input Features (16 fitur):
- **Demografis**: Gender, Age, Height, Weight
- **Genetik & Pola Makan**: family_history, FAVC, FCVC, NCP, CAEC, SCC
- **Gaya Hidup**: SMOKE, CH2O, FAF, TUE, CALC, MTRANS

### Output:
- **Cluster**: 0, 1, atau 2
- **Risk Level**: Low Risk, Medium Risk, atau High Risk
- **Rekomendasi**: Saran kesehatan yang dipersonalisasi

## 🧠 Cara K-Means Mengelompokkan Data

1. **Pra-pemrosesan data**
   - Fitur kategorikal diubah menjadi angka (`LabelEncoder`)
   - Semua fitur diskalakan agar memiliki skala yang sama (`StandardScaler`)

2. **Pelatihan K-Means**
   - Model K-Means dilatih dengan `n_clusters=3`
   - Artinya data dibagi menjadi tiga kelompok utama
   - Setiap kelompok berusaha sejauh mungkin dari kelompok lain dan sedekat mungkin antar anggota kelompoknya

3. **Penentuan cluster**
   - K-Means mencari 3 titik pusat (centroid) di ruang fitur
   - Setiap data input dihitung jaraknya ke ketiga centroid
   - Data dimasukkan ke dalam cluster dengan centroid terdekat

4. **Mapping cluster ke tingkat risiko**
   - Setelah terbentuk 3 cluster, masing-masing cluster diberi label risiko:
     - `Low Risk`
     - `Medium Risk`
     - `High Risk`
   - Label ini didasarkan pada karakteristik rata-rata setiap cluster, seperti berat badan, aktivitas fisik, konsumsi makanan, dan gaya hidup

5. **Prediksi untuk user**
   - Saat user memasukkan data di web app, aplikasi:
     - Meng-encode dan menskalakan input
     - Menggunakan model K-Means yang sudah terlatih untuk menentukan cluster
     - Mengembalikan tingkat risiko dan rekomendasi yang sesuai

## 🎯 Inti Tujuan K-Means di Proyek Ini

- Untuk menemukan pola kelompok dalam data gaya hidup dan demografis
- Untuk membagi pengguna ke dalam tiga tingkat risiko obesitas
- Untuk memberi prediksi risiko berdasarkan kemiripan data pengguna dengan setiap cluster

## 🎯 Interpretasi Hasil

### Low Risk (Risiko Rendah)
- ✅ Status kesehatan baik
- 💡 Pertahankan gaya hidup sehat
- 🎯 Terus pantau berat badan

### Medium Risk (Risiko Sedang)
- ⚠️ Perlu perhatian lebih
- 💡 Tingkatkan aktivitas fisik
- 🎯 Kurangi makanan berkalori tinggi

### High Risk (Risiko Tinggi)
- 🚨 Konsultasi dengan dokter
- 💡 Mulai program diet terstruktur
- 🎯 Monitor kesehatan secara berkala

## 📁 File Struktur

```
obesity_kmeans/
├── app.py                    # Flask application
├── train.py                  # Training script
├── requirements.txt          # Python dependencies
├── Obesity prediction.csv    # Dataset
├── kmeans_model.pkl         # Model yang sudah dilatih (setelah run train.py)
├── templates/
│   └── index.html           # Web interface
└── README.md                # File ini
```

## ⚙️ Hyperparameter K-Means

- **Number of Clusters**: 3
- **Max Iterations (Epochs)**: 300
- **n_init**: 10 (jumlah inisialisasi)
- **Random State**: 42 (untuk reproducibility)

## 🔬 Teknik Preprocessing

1. **Label Encoding**: Mengkonversi fitur kategoris ke numerik
2. **StandardScaler**: Normalisasi fitur numerik (mean=0, std=1)
3. **Feature Selection**: Menggunakan 16 fitur terbaik

## 📈 Evaluasi Model

- **Inertia**: Jumlah kuadrat jarak dalam cluster
- **Silhouette Score**: Mengukur kepadatan dan pemisahan cluster
- **Cluster Analysis**: Statistik deskriptif untuk setiap cluster

## 🐛 Troubleshooting

### Error: "Model file not found"
**Solusi:** Jalankan `python train.py` terlebih dahulu

### Port 5000 sudah terpakai
**Solusi:** Ubah port di `app.py` pada baris `app.run(port=5001)`

### ModuleNotFoundError
**Solusi:** Pastikan sudah activate virtual environment dan install requirements:
```bash
pip install -r requirements.txt
```

## 📝 Catatan Penting

- Aplikasi ini adalah **tool edukasi dan pembantu analisis**, bukan pengganti diagnosis medis
- Untuk hasil medis yang akurat, **konsultasikan dengan dokter profesional**
- Akurasi prediksi bergantung pada kualitas dan keragaman dataset

## 🔐 API Endpoints

### 1. GET `/`
Menampilkan halaman utama (web interface)

### 2. POST `/predict`
Endpoint untuk prediksi
**Request Body** (JSON):
```json
{
  "Gender": "Male",
  "Age": 25,
  "Height": 1.75,
  "Weight": 75,
  "family_history": "no",
  "FAVC": "yes",
  "FCVC": 2.5,
  "NCP": 3,
  "CAEC": "Sometimes",
  "SMOKE": "no",
  "CH2O": 2.5,
  "SCC": "no",
  "FAF": 3,
  "TUE": 2,
  "CALC": "Sometimes",
  "MTRANS": "Public_Transportation"
}
```

**Response** (JSON):
```json
{
  "success": true,
  "cluster": 1,
  "risk_level": "Medium Risk",
  "distance": 2.34,
  "description": "Risiko Obesitas Sedang",
  "color": "warning",
  "recommendations": [...]
}
```

### 3. GET `/health`
Health check endpoint
**Response**: `{"status": "OK", "message": "..."}`

## 👨‍💻 Pengembangan Lebih Lanjut

Ide untuk improvement:
1. Tambah lebih banyak fitur kesehatan
2. Implementasi algoritma lain (GMM, DBSCAN)
3. Dashboard dengan visualisasi data
4. Database untuk menyimpan history prediksi
5. Authentication dan user management
6. API documentation dengan Swagger

## 📚 Referensi

- **Scikit-learn K-Means**: https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Pandas Documentation**: https://pandas.pydata.org/

## 📞 Support

Jika ada pertanyaan atau masalah, silakan periksa:
1. Logs dari terminal saat menjalankan script
2. Browser console untuk error JavaScript
3. Pastikan semua dependencies sudah terinstall

---

**Dibuat untuk**: Sistem Pengelompokan Risiko Obesitas  
**Framework**: Flask + Scikit-learn + Bootstrap 5  
**Language**: Python 3.8+  
**License**: Open Source
# Machine-Learning_obesity
# obesity
