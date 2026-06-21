# 📚 PANDUAN LENGKAP: K-Means & Flask Web Framework

## 📖 Table of Contents
1. [Apa itu K-Means?](#apa-itu-k-means)
2. [Cara Kerja K-Means Step-by-Step](#cara-kerja-k-means)
3. [Apa itu Flask?](#apa-itu-flask)
4. [Cara Kerja Flask](#cara-kerja-flask)
5. [Flow Data End-to-End](#flow-data-lengkap)
6. [Debug: Jika Hasil Tidak Muncul](#debug-hasil-tidak-muncul)

---

## 🤖 Apa itu K-Means?

### **Definisi Sederhana:**
K-Means adalah algoritma **Unsupervised Learning** yang digunakan untuk mengelompokkan (clustering) data ke dalam **K** kelompok (clusters).

### **Analogi Dunia Nyata:**
Bayangkan Anda punya 100 apel:
- Beberapa apel berwarna merah, beberapa hijau, beberapa kuning
- K-Means akan otomatis mengelompokkan apel berdasarkan warna menjadi 3 kelompok
- Tidak perlu memberi tahu algoritma "ini warna merah", algoritma belajar sendiri!

### **Dalam Konteks Aplikasi Kami:**
- **K = 3** (3 kelompok risiko: Low, Medium, High)
- **Data point** = 1 orang dengan 16 fitur (umur, berat, aktivitas, dll)
- **Hasil** = Setiap orang dimasukkan ke 1 dari 3 cluster

---

## 🔄 Cara Kerja K-Means Step-by-Step

### **Tahap 1: Inisialisasi (Initialization)**

```
Algoritma memilih 3 titik pusat (cluster centers) secara random:
- Center 1 = [20, 1.60, 50, 0.5, ...] (Low Risk)
- Center 2 = [30, 1.75, 100, 1.0, ...] (High Risk)  
- Center 3 = [25, 1.70, 80, 0.8, ...] (Medium Risk)

Visualisasi (simplified):
      Center 1 (Low)    Center 2 (High)   Center 3 (Medium)
              ●                 ●                    ●
```

### **Tahap 2: Assignment (Penugasan)**

Untuk setiap person, hitung jarak ke semua 3 centers:

```
Person: John (24 tahun, 1.72m, 75kg, aktivitas 1.5/minggu, dll)

Jarak ke Center 1: 15.2
Jarak ke Center 2: 28.5
Jarak ke Center 3: 12.1  ← PALING DEKAT

✓ John dimasukkan ke Cluster 3 (Medium Risk)
```

**Formula Jarak (Euclidean Distance):**
```
distance = √[(x1-x1')² + (x2-x2')² + ... + (xn-xn')²]

Dimana:
- x1, x2, ... xn = fitur person (age, height, weight, dll)
- x1', x2', ... xn' = fitur cluster center
```

### **Tahap 3: Update Centers**

Setelah semua person terassign, hitung center baru:

```
Center 3 (Medium Risk) yang baru = 
    Average dari semua person di Cluster 3

Jika Cluster 3 punya 450 orang:
- New Center Age = (age dari 450 orang) / 450
- New Center Height = (height dari 450 orang) / 450
- New Center Weight = (weight dari 450 orang) / 450
- ...dst untuk semua 16 fitur
```

### **Tahap 4: Repeat (Iterasi)**

Kembali ke Tahap 2 & 3 dengan centers baru sampai **300 iterasi (epochs)**

```
Epoch 1: Centers updated
Epoch 2: Centers updated again
Epoch 3: Centers updated again
...
Epoch 300: Final centers (BERHENTI)
```

### **Visualisasi Proses K-Means:**

```
Iterasi 1:
      C1    C2    C3
      ●     ●     ●
    ●  ●●  ●●●   ●
  ● ● ●   ●●●●  ●●●●

Iterasi 2:
      C1    C2    C3
       ●    ●     ●
    ● ●● ●●●●●   ●●●
  ●● ●   ●●●●●  ●●●●

Iterasi 300 (FINAL):
      C1    C2    C3
       ●    ●     ●
   ●●●●●  ●●●●●●  ●●●
  ●●●●●  ●●●●●●●  ●●●●●

Centers sudah stabil!
```

---

## 📊 Hasil K-Means di Model Kami

### **3 Cluster yang Terbentuk:**

```
┌──────────────────────────────────────────────────┐
│  CLUSTER 0: Low Risk (527 orang)                 │
│  ✓ Rata-rata berat: 57.6 kg (ringan)            │
│  ✓ Rata-rata umur: 20.7 tahun (muda)            │
│  ✓ Rata-rata aktivitas: 1.1 jam/minggu          │
└──────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────┐
│  CLUSTER 1: High Risk (1141 orang) ⚠️            │
│  ⚠️ Rata-rata berat: 99.7 kg (BERAT)            │
│  ⚠️ Rata-rata umur: 22.8 tahun                  │
│  ⚠️ Rata-rata aktivitas: 1.0 jam/minggu         │
└──────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────┐
│  CLUSTER 2: Medium Risk (443 orang)              │
│  ~ Rata-rata berat: 87.3 kg (sedang)            │
│  ~ Rata-rata umur: 32.3 tahun                   │
│  ~ Rata-rata aktivitas: 1.0 jam/minggu          │
└──────────────────────────────────────────────────┘
```

### **Accuracy Metrics:**
- **Overall Accuracy: 57.3%** (Cukup baik untuk clustering)
- **Silhouette Score: 0.1459** (Data points cukup dekat dengan centernya)
- **Calinski-Harabasz: 246.77** (Ekselen! Clusters terpisah dengan baik)

---

## 🌐 Apa itu Flask?

### **Definisi:**
Flask adalah **Web Framework** Python yang ringan untuk membuat aplikasi web.

### **Analogi:**
```
Tanpa Flask:
Anda harus handle:
- HTTP requests
- Routing
- HTML rendering
- Error handling
...terlalu kompleks!

Dengan Flask:
Anda tinggal fokus pada:
- Business logic (K-Means prediction)
- Respond ke user
Flask handle yang lainnya!
```

### **Istilah-Istilah Penting:**

| Istilah | Arti | Contoh |
|---------|------|--------|
| **Route** | URL path di website | `/predict`, `/health` |
| **Endpoint** | Function yang handle request | `def predict():` |
| **Request** | Data dari browser ke server | Form data dari user |
| **Response** | Data dari server ke browser | JSON hasil prediksi |
| **JSON** | Format data yang dikirim | `{"risk_level": "High"}` |

---

## 🔌 Cara Kerja Flask

### **1. Flask Route Setup**

```python
# Di app.py

@app.route('/')
def index():
    """Ketika user buka http://localhost:5001"""
    return render_template('index.html')  # Return halaman HTML


@app.route('/predict', methods=['POST'])
def predict():
    """Ketika user klik 'Prediksi Risiko Saya'"""
    data = request.json  # Terima form data dari JavaScript
    
    # Process data dengan K-Means
    result = predict_risk(data)
    
    return jsonify(result)  # Kirim hasil sebagai JSON ke JavaScript
```

### **2. Flow Request-Response**

```
Browser (Client)                    Flask Server (Backend)
   │                                      │
   │  1. User Klik "Prediksi"             │
   ├──────────────────────────────────────→ 
   │  2. Kirim form data (JSON)           │
   │                                      │ 3. Terima & validasi
   │                                      │
   │                                      │ 4. Preprocessing:
   │                                      │    - Encode kategoris
   │                                      │    - Scale numerik
   │                                      │
   │                                      │ 5. K-Means predict
   │                                      │    - Hitung jarak ke centers
   │                                      │    - Tentukan cluster
   │                                      │
   │                                      │ 6. Generate recommendations
   │                                      │
   │  ← ──────────────────────────────────┤ 7. Kirim JSON response
   │  8. Terima JSON di JavaScript        │
   │                                      │
   │  9. Parse & display hasil            │
   │                                      │
   ✓  Hasil tampil dengan animasi         │
```

### **3. Kode Flask Terpenting:**

```python
# File: app.py

def predict_risk(input_data):
    """Main function yang melakukan prediksi"""
    
    # Step 1: Buat DataFrame dari input
    df_input = pd.DataFrame([input_data])
    # Hasil: 1 baris dengan 16 kolom
    
    # Step 2: Encode categorical features
    for feature in ['Gender', 'family_history', 'FAVC', 'CAEC', ...]:
        le = label_encoders[feature]
        df_input[feature] = le.transform(df_input[feature])
    # Hasil: Male → 1, Female → 0, yes → 1, no → 0, dll
    
    # Step 3: Scale features (normalisasi)
    X_scaled = scaler.transform(df_input)
    # Hasil: Semua fitur dalam range -3 sampai 3 (standardized)
    
    # Step 4: Predict dengan K-Means
    cluster = kmeans.predict(X_scaled)[0]  # Dapat cluster ID (0, 1, atau 2)
    
    # Step 5: Map cluster ke risk level
    risk_level = risk_mapping[cluster]  # Cluster 0→Low, 1→High, 2→Medium
    
    # Step 6: Calculate distance
    distance = np.linalg.norm(X_scaled[0] - kmeans.cluster_centers_[cluster])
    
    # Step 7: Return hasil
    return {
        'cluster': cluster,
        'risk_level': risk_level,
        'distance': distance
    }
```

---

## 🔄 Flow Data End-to-End (LENGKAP)

### **Scenario: User Mendaftar dan Prediksi**

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: User Buka Website                                      │
│ Browser: http://localhost:5001                                 │
└─────────────────────────────────────────────────────────────────┘
  │
  ├→ Flask Route: @app.route('/') 
  │  Return: render_template('index.html')
  │
  └→ Browser Download: index.html, CSS, JavaScript

┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: User Lihat Form Cantik                                 │
│ - Animated background gradient                                 │
│ - 16 input fields (Age, Weight, Height, dll)                  │
│ - Tombol "Prediksi Risiko Saya"                               │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: User Isi Form                                          │
│ Gender: Male                                                   │
│ Age: 25                                                        │
│ Height: 1.75                                                   │
│ Weight: 80                                                     │
│ ... (12 field lainnya)                                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: User Klik Tombol "Prediksi Risiko Saya"              │
│ JavaScript Event: addEventListener('submit', ...)             │
└─────────────────────────────────────────────────────────────────┘
  │
  ├→ JavaScript validasi form
  │  - Cek semua field terisi ✓
  │  - Cek range valid (Age 1-100, Height 0.5-2.5, dll) ✓
  │
  ├→ Show loading spinner
  │  - Tampil text "Menghitung prediksi..."
  │
  ├→ Collect form data:
     {
       "Gender": "Male",
       "Age": 25,
       "Height": 1.75,
       "Weight": 80,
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

┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: JavaScript Kirim via Fetch API                        │
│ Method: POST                                                   │
│ URL: http://localhost:5001/predict                           │
│ Body: JSON (data user)                                        │
│ Headers: Content-Type: application/json                       │
└─────────────────────────────────────────────────────────────────┘
  │
  │ Network Request over HTTP/HTTPS
  │ ─────────────────────────────→

┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: Flask Backend Terima Request                          │
│ @app.route('/predict', methods=['POST'])                      │
│ Function: predict()                                           │
└─────────────────────────────────────────────────────────────────┘
  │
  ├→ data = request.json  # Terima JSON
  │
  ├→ Validasi input
  │  - Cek semua field ada ✓
  │  - Cek tipe data benar ✓
  │
  ├→ Convert data types:
  │  Age: string "25" → float 25.0
  │  Height: string "1.75" → float 1.75
  │  Weight: string "80" → float 80.0
  │
  ├→ Panggil: result = predict_risk(input_data)
  │
  └→ (Lihat STEP 7 dibawah)

┌─────────────────────────────────────────────────────────────────┐
│ STEP 7: K-Means Prediction (Backend)                          │
│ Function: predict_risk(input_data)                            │
└─────────────────────────────────────────────────────────────────┘
  │
  ├→ Step 7.1: Create DataFrame
  │  Input: {'Gender': 'Male', 'Age': 25, ...}
  │  Output: DataFrame dengan 1 row × 16 columns
  │
  ├→ Step 7.2: Encode Categorical Features
  │  Sebelum:  Gender='Male', family_history='no', FAVC='yes', ...
  │  Sesudah:  Gender=1, family_history=0, FAVC=1, ...
  │  Metode: LabelEncoder (fit di training)
  │
  ├→ Step 7.3: Scale Numerical Features
  │  Sebelum:  Age=25, Height=1.75, Weight=80, FAF=3, ...
  │  Sesudah:  Age=0.45, Height=-0.12, Weight=0.89, FAF=0.33, ...
  │  Metode: StandardScaler (fit di training)
  │
  ├→ Step 7.4: K-Means Predict
  │  Input: X_scaled (1 × 16 array)
  │  Process:
  │    - Distance ke Center 0: 15.2
  │    - Distance ke Center 1: 8.5  ← MINIMUM
  │    - Distance ke Center 2: 12.1
  │  Output: cluster = 1
  │
  ├→ Step 7.5: Map Cluster ke Risk Level
  │  cluster = 1 → risk_level = "High Risk"
  │
  ├→ Step 7.6: Calculate Distance
  │  distance = 8.5
  │
  ├→ Step 7.7: Get Recommendations
  │  risk_level = "High Risk"
  │  recommendations = [
  │    "Segera konsultasi dengan dokter atau ahli gizi",
  │    "Mulai program diet terstruktur",
  │    ...
  │  ]
  │
  └→ Return JSON response

┌─────────────────────────────────────────────────────────────────┐
│ STEP 8: Flask Kirim Response JSON                             │
│ Content:                                                       │
│ {                                                              │
│   "success": true,                                             │
│   "cluster": 1,                                                │
│   "risk_level": "High Risk",                                   │
│   "distance": 8.5,                                             │
│   "description": "Risiko Obesitas Tinggi",                    │
│   "color": "danger",                                           │
│   "recommendations": [...]                                     │
│ }                                                              │
└─────────────────────────────────────────────────────────────────┘
  │
  │ Network Response over HTTP/HTTPS
  │ ←─────────────────────────────

┌─────────────────────────────────────────────────────────────────┐
│ STEP 9: JavaScript Terima Response                            │
│ const result = await response.json()                          │
└─────────────────────────────────────────────────────────────────┘
  │
  ├→ Hide loading spinner
  │
  ├→ Parse JSON response
  │  result.risk_level = "High Risk"
  │  result.recommendations = [...]
  │
  ├→ Call: displayResult(result)
  │
  ├→ Create risk badge dengan animate:
  │  <div class="risk-badge danger">
  │    High Risk
  │  </div>
  │
  ├→ Display cluster info:
  │  "Kelompok: Cluster 1"
  │  "Jarak: 8.50"
  │
  ├→ Display recommendations dengan staggered animation:
  │  ✓ Segera konsultasi dengan dokter... (delay 0s)
  │  ✓ Mulai program diet terstruktur... (delay 0.1s)
  │  ✓ ... (delay 0.2s)
  │
  └→ Scroll ke result card

┌─────────────────────────────────────────────────────────────────┐
│ STEP 10: User Lihat Hasil                                     │
│ ┌──────────────────────────────────────────────────────────┐   │
│ │         HASIL PREDIKSI                                  │   │
│ │                                                          │   │
│ │         ┌──────────────────────┐                         │   │
│ │         │  HIGH RISK           │                         │   │
│ │         │  (animated badge)     │                         │   │
│ │         └──────────────────────┘                         │   │
│ │                                                          │   │
│ │  Risiko Obesitas Tinggi                                │   │
│ │                                                          │   │
│ │  ┌─────────────────┬─────────────────┐                  │   │
│ │  │ Kelompok        │ Jarak ke Pusat  │                  │   │
│ │  │ Cluster 1       │ 8.50            │                  │   │
│ │  └─────────────────┴─────────────────┘                  │   │
│ │                                                          │   │
│ │  💡 Rekomendasi untuk Anda                              │   │
│ │  ✓ Segera konsultasi dengan dokter...                 │   │
│ │  ✓ Mulai program diet terstruktur...                  │   │
│ │  ✓ Tingkatkan aktivitas fisik secara bertahap...      │   │
│ │  ✓ Kurangi konsumsi makanan berlemak...               │   │
│ │  ✓ Monitor berat badan dan kesehatan...               │   │
│ │                                                          │   │
│ │         [← Kembali ke Form]                            │   │
│ └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🐛 Debug: Jika Hasil Tidak Muncul

### **Kemungkinan 1: Model Belum Dilatih**

**Gejala:**
- Klik prediksi → Loading infinite
- Console error: "Cannot load kmeans_model.pkl"

**Solusi:**
```bash
python train.py
```

**Cara Cek:**
```bash
ls -la kmeans_model.pkl
# Jika ada → File exists ✓
# Jika tidak ada → FILE TIDAK DITEMUKAN ✗
```

---

### **Kemungkinan 2: Server Flask Tidak Berjalan**

**Gejala:**
- Loading spinner terus spinning
- Browser console: "Failed to fetch"

**Solusi:**
```bash
# Terminal baru
cd /Users/brigittathetrasakti/obesity_kmeans
source venv/bin/activate
python app.py
```

**Cara Cek:**
- Cek terminal output: "Running on http://127.0.0.1:5001"
- Buka browser: http://localhost:5001

---

### **Kemungkinan 3: Form Data Tidak Lengkap**

**Gejala:**
- Klik prediksi → Error message "Missing required fields"

**Solusi:**
1. Pastikan SEMUA 16 field terisi
2. Lihat field yang berwarna merah

**Debug di Browser Console (F12):**
```javascript
// Buka Console di Developer Tools
// Lihat error message:
"Missing required fields. Required: Gender, Age, Height, ..."
```

---

### **Kemungkinan 4: Port 5001 Sudah Terpakai**

**Gejala:**
- Terminal: "Address already in use"

**Solusi:**
```bash
# Option 1: Ubah ke port beda
# Edit app.py baris terakhir:
# app.run(debug=True, host='0.0.0.0', port=5002)

# Option 2: Kill process yang pakai port 5001
lsof -i :5001
kill -9 <PID>
```

---

### **Kemungkinan 5: Validasi Input Error**

**Gejala:**
- Hasil tidak muncul meski form lengkap
- Console error tentang range

**Solusi:**
Pastikan input dalam range valid:
- Age: 1-100 tahun
- Height: 0.5-2.5 meter
- Weight: 10-200 kg
- FAF: 0-20 jam/minggu
- CH2O: 0-10 liter/hari
- TUE: 0-24 jam/hari

---

### **Cara Debug Lengkap:**

#### **1. Buka Browser Developer Tools (F12)**

#### **2. Go to Console Tab**

#### **3. Test Flask Connection:**
```javascript
// Cek apakah bisa reach server
fetch('http://localhost:5001/health')
  .then(res => res.json())
  .then(data => console.log('Server is UP!', data))
  .catch(err => console.error('Server is DOWN:', err))
```

#### **4. Test Prediction:**
```javascript
// Gunakan form data yang benar
const testData = {
  "Gender": "Male",
  "Age": 25,
  "Height": 1.75,
  "Weight": 80,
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
};

fetch('http://localhost:5001/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(testData)
})
.then(res => res.json())
.then(data => console.log('RESULT:', data))
.catch(err => console.error('ERROR:', err))
```

#### **5. Lihat Output di Console:**
```
✓ Jika sukses:
RESULT: {success: true, cluster: 1, risk_level: "High Risk", ...}

✗ Jika error:
ERROR: Network error or Server error
RESULT: {success: false, error: "Error message"}
```

---

## 📋 Checklist Troubleshooting

```
☐ Model sudah dilatih? → python train.py
☐ File kmeans_model.pkl ada? → ls -la kmeans_model.pkl
☐ Server Flask berjalan? → python app.py (cek terminal)
☐ URL benar? → http://localhost:5001
☐ Semua 16 field terisi? → Cek form
☐ Input dalam range valid? → Cek values
☐ Virtual environment aktif? → source venv/bin/activate
☐ Buka Browser Console (F12)? → Lihat error
☐ Test dengan fetch API? → Copy-paste code diatas
☐ Clear browser cache? → Ctrl+Shift+Delete
```

---

## 🎓 Kesimpulan

### **K-Means:**
```
Input (16 fitur) 
    ↓
Encoding kategoris
    ↓
Scaling numeris
    ↓
Hitung jarak ke 3 centers
    ↓
Tentukan cluster terdekat
    ↓
Output: Cluster ID (0, 1, atau 2)
    ↓
Risk Level (Low, Medium, High)
```

### **Flask:**
```
User klik form di Browser
    ↓
JavaScript kirim data (fetch API)
    ↓
Flask terima request di /predict
    ↓
Prediksi dengan K-Means
    ↓
Generate recommendations
    ↓
Flask kirim JSON response
    ↓
JavaScript display hasil
    ↓
User lihat prediksi & recommendations
```

Sekarang Anda sudah memahami cara kerja! 🎉

---

**Created:** 2026-06-11  
**Status:** ✅ Complete
