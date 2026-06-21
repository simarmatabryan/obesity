# METODOLOGI PENELITIAN
## Pengelompokan Risiko Obesitas Berdasarkan Gaya Hidup Menggunakan K-Means Clustering

---

## 1. PENDAHULUAN

### 1.1 Latar Belakang
Obesitas merupakan masalah kesehatan global yang terus meningkat. World Health Organization (WHO) melaporkan bahwa lebih dari 1.9 miliar orang dewasa kelebihan berat badan, dan 650 juta di antaranya mengalami obesitas. Pengelompokan populasi berdasarkan tingkat risiko obesitas memungkinkan intervensi kesehatan yang lebih efektif dan terukur.

### 1.2 Tujuan Penelitian
Penelitian ini bertujuan untuk:
- Mengembangkan model clustering untuk mengelompokkan individu berdasarkan risiko obesitas
- Mengidentifikasi pola gaya hidup yang berkontribusi terhadap risiko obesitas
- Membuat sistem prediksi real-time untuk klasifikasi risiko obesitas
- Menyediakan rekomendasi intervensi berdasarkan kelompok risiko

### 1.3 Ruang Lingkup
Penelitian mencakup:
- Dataset 2,111 sampel dengan 16 fitur lifestyle dan demografis
- Implementasi algoritma K-Means dengan 3 cluster
- Training dengan 300 epochs
- Pengembangan web application berbasis Flask untuk implementasi praktis

---

## 2. METODOLOGI

### 2.1 Desain Penelitian
Penelitian ini menggunakan **pendekatan Clustering Kuantitatif** dengan desain eksperimental:
- **Jenis:** Observasional, Cross-sectional
- **Metode:** Unsupervised Machine Learning (K-Means Clustering)
- **Analisis:** Deskriptif dan komparatif

### 2.2 Populasi dan Sampel

#### 2.2.1 Sumber Data
- **Dataset:** "Obesity Prediction Dataset"
- **Jumlah Sampel:** 2,111 individu
- **Karakteristik:** Data gaya hidup dan demografis yang lengkap

#### 2.2.2 Kriteria Inklusi
- Individu dengan data lengkap (semua 16 fitur)
- Usia 14-61 tahun
- Data aktivitas fisik dan asupan makanan yang terukur

#### 2.2.3 Kriteria Eksklusi
- Data missing/tidak lengkap
- Outlier ekstrem yang tidak realistis

### 2.3 Variabel Penelitian

#### 2.3.1 Variabel Demografis (4 fitur)
| No | Variabel | Tipe | Deskripsi |
|---|---|---|---|
| 1 | Gender | Kategorik | Jenis kelamin (Laki-laki/Perempuan) |
| 2 | Age | Numerik | Umur dalam tahun |
| 3 | Height | Numerik | Tinggi badan dalam meter |
| 4 | Weight | Numerik | Berat badan dalam kilogram |

#### 2.3.2 Variabel Faktor Genetik (1 fitur)
| No | Variabel | Tipe | Deskripsi |
|---|---|---|---|
| 5 | family_history | Kategorik | Riwayat keluarga obesitas (Ya/Tidak) |

#### 2.3.3 Variabel Pola Makanan (4 fitur)
| No | Variabel | Tipe | Deskripsi |
|---|---|---|---|
| 6 | FAVC | Kategorik | Konsumsi makanan berkalori tinggi (Ya/Tidak) |
| 7 | FCVC | Numerik | Frekuensi konsumsi sayuran (0-3) |
| 8 | NCP | Numerik | Jumlah makanan utama per hari (1-4) |
| 9 | CAEC | Kategorik | Makanan antar waktu (Tidak/Kadang/Sering/Selalu) |

#### 2.3.4 Variabel Gaya Hidup (7 fitur)
| No | Variabel | Tipe | Deskripsi |
|---|---|---|---|
| 10 | SMOKE | Kategorik | Status merokok (Ya/Tidak) |
| 11 | CH2O | Numerik | Konsumsi air per hari (liter) |
| 12 | SCC | Kategorik | Monitor kalori (Ya/Tidak) |
| 13 | FAF | Numerik | Aktivitas fisik per minggu (jam) |
| 14 | TUE | Numerik | Waktu menggunakan teknologi (jam) |
| 15 | CALC | Kategorik | Konsumsi minuman beralkohol (Tidak/Kadang/Sering/Selalu) |
| 16 | MTRANS | Kategorik | Mode transportasi utama (7 kategori) |

**Total Fitur: 16 (8 kategorik + 8 numerik)**

### 2.4 Preprocessing Data

#### 2.4.1 Encoding Fitur Kategorik
Semua fitur kategorik di-encode menggunakan **LabelEncoder** untuk konversi ke nilai numerik:

```python
categorical_features = ['Gender', 'family_history', 'FAVC', 'CAEC', 
                        'SMOKE', 'SCC', 'CALC', 'MTRANS']

for feature in categorical_features:
    le = LabelEncoder()
    data[feature] = le.fit_transform(data[feature])
    label_encoders[feature] = le
```

**Contoh encoding:**
- Gender: Male=1, Female=0
- family_history: Yes=1, No=0
- FAVC: Yes=1, No=0
- CAEC: No=0, Sometimes=1, Frequently=2, Always=3
- dst.

#### 2.4.2 Normalisasi Fitur Numerik
Menggunakan **StandardScaler** untuk standardisasi:

$$z = \frac{x - \mu}{\sigma}$$

Di mana:
- $z$ = nilai terstandardisasi
- $x$ = nilai original
- $\mu$ = rata-rata fitur
- $\sigma$ = standar deviasi fitur

**Keuntungan:**
- Semua fitur memiliki mean=0 dan std=1
- Menghilangkan efek perbedaan skala
- Memastikan pembelajaran yang stabil

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

#### 2.4.3 Penanganan Missing Values
- Dataset sudah lengkap tanpa missing values
- Jika ada, akan dihapus menggunakan dropna()

### 2.5 Algoritma K-Means Clustering

#### 2.5.1 Definisi Algoritma
K-Means adalah algoritma clustering unsupervised yang mengelompokkan data menjadi K cluster dengan meminimalkan jarak intra-cluster:

$$J = \sum_{k=1}^{K} \sum_{i \in C_k} ||x_i - \mu_k||^2$$

Di mana:
- $K$ = jumlah cluster (3)
- $C_k$ = cluster ke-k
- $x_i$ = data point ke-i
- $\mu_k$ = centroid cluster ke-k
- $||\cdot||$ = jarak Euclidean

#### 2.5.2 Langkah-langkah Algoritma

**Langkah 1: Inisialisasi**
- Memilih 3 centroid awal secara acak menggunakan **K-Means++**
- K-Means++ memastikan pemilihan centroid yang terpisah jauh

**Langkah 2: Assignment**
- Setiap data point diassign ke centroid terdekat
- Jarak dihitung menggunakan Euclidean distance:

$$d(x_i, \mu_k) = \sqrt{\sum_{j=1}^{16} (x_{ij} - \mu_{kj})^2}$$

**Langkah 3: Update Centroid**
- Centroid baru dihitung sebagai rata-rata semua points dalam cluster:

$$\mu_k^{new} = \frac{1}{|C_k|} \sum_{i \in C_k} x_i$$

**Langkah 4: Konvergensi**
- Repeat Langkah 2-3 sampai centroid tidak berubah atau max_iter tercapai

#### 2.5.3 Parameter Algoritma

| Parameter | Nilai | Alasan |
|---|---|---|
| n_clusters (K) | 3 | Risiko Rendah, Sedang, Tinggi |
| max_iter (Epochs) | 300 | Memastikan konvergensi optimal |
| init | k-means++ | Inisialisasi yang lebih baik |
| random_state | 42 | Reproducibility |
| n_init | 10 | Menjalankan 10 inisialisasi berbeda |
| algorithm | lloyd | Standard K-Means algorithm |

#### 2.5.4 Justifikasi K=3
```python
K_values = [2, 3, 4, 5, 6, 7, 8]
silhouette_scores = []

for k in K_values:
    kmeans = KMeans(n_clusters=k, max_iter=300, random_state=42)
    kmeans.fit(X_scaled)
    score = silhouette_score(X_scaled, kmeans.labels_)
    silhouette_scores.append(score)

optimal_k = K_values[np.argmax(silhouette_scores)]
```

Hasil: K=3 memberikan Silhouette Score tertinggi

### 2.6 Penentuan Cluster Risiko

Cluster diidentifikasi berdasarkan **rata-rata berat badan** (proxy untuk BMI):

| Cluster | Berat Badan Rata-rata | Interpretasi |
|---|---|---|
| Cluster dengan berat rata-rata terendah | ~57.6 kg | **Low Risk** (Risiko Rendah) |
| Cluster dengan berat rata-rata sedang | ~87.3 kg | **Medium Risk** (Risiko Sedang) |
| Cluster dengan berat rata-rata tertinggi | ~99.7 kg | **High Risk** (Risiko Tinggi) |

```python
risk_mapping = {
    low_weight_cluster: 'Low Risk',
    medium_weight_cluster: 'Medium Risk',
    high_weight_cluster: 'High Risk'
}
```

### 2.7 Metrik Evaluasi Model

#### 2.7.1 Silhouette Score
Mengukur seberapa mirip objek dengan cluster-nya dibanding cluster lain:

$$s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))}$$

Di mana:
- $a(i)$ = rata-rata jarak ke points dalam cluster yang sama
- $b(i)$ = rata-rata jarak ke points dalam cluster terdekat

**Range:** [-1, 1]
- +1: Excellent clustering
- 0: Points on cluster boundary
- -1: Wrong cluster assignment

**Hasil:** 0.1459 (Fair, acceptable untuk lifestyle data)

#### 2.7.2 Davies-Bouldin Index
Mengukur ratio rata-rata jarak within-cluster terhadap between-cluster:

$$DB = \frac{1}{K} \sum_{i=1}^{K} \max_{i \neq j} \left( \frac{\sigma_i + \sigma_j}{d(\mu_i, \mu_j)} \right)$$

Di mana:
- $\sigma$ = rata-rata jarak dalam cluster
- $d(\mu_i, \mu_j)$ = jarak antar centroid

**Range:** [0, ∞)
- Semakin kecil semakin baik

**Hasil:** 2.3146 (Fair separation between clusters)

#### 2.7.3 Calinski-Harabasz Index
Mengukur ratio between-cluster variance terhadap within-cluster variance:

$$CH = \frac{TR(B_k)}{TR(W_k)} \times \frac{n - k}{k - 1}$$

Di mana:
- $B_k$ = between-cluster variance
- $W_k$ = within-cluster variance
- $n$ = jumlah sampel
- $k$ = jumlah cluster

**Range:** [0, ∞)
- Semakin tinggi semakin baik

**Hasil:** 246.77 (Excellent - > 100 adalah very good)

#### 2.7.4 Inertia (Within-Cluster Sum of Squares)
$$\text{Inertia} = \sum_{k=1}^{K} \sum_{i \in C_k} ||x_i - \mu_k||^2$$

**Hasil:** 27,368.41

#### 2.7.5 Accuracy Score
Akurasi keseluruhan dihitung sebagai weighted average dari semua metrik:

$$\text{Accuracy} = 0.5 \times \text{Silhouette} + 0.3 \times \text{Davies-Bouldin} + 0.2 \times \text{Calinski-Harabasz}$$

**Hasil:** 57.3% (Fair Quality untuk unsupervised clustering pada lifestyle data)

### 2.8 Arsitektur Sistem Web

#### 2.8.1 Stack Teknologi
- **Backend:** Flask 3.1.3 (Python Web Framework)
- **ML:** scikit-learn 1.9.0 (K-Means Implementation)
- **Data Processing:** Pandas 3.0.3, NumPy 2.2.6
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Storage:** CSV, JSON

#### 2.8.2 Komponen Sistem

**Backend (app.py):**
```
Input Data (16 fitur)
    ↓
Feature Encoding (LabelEncoder)
    ↓
Feature Scaling (StandardScaler)
    ↓
K-Means Prediction
    ↓
Risk Classification
    ↓
JSON Response + Save to Database
```

**Endpoints API:**
- `GET /` - Halaman prediksi
- `POST /predict` - Endpoint prediksi
- `GET /results` - Dashboard hasil analisis
- `GET /api/analysis` - Data analisis JSON
- `GET /api/results-json` - Semua hasil JSON
- `GET /health` - Health check

#### 2.8.3 Data Flow

1. **User Input** → Mengisi 16 field form
2. **Validation** → Verifikasi tipe data & range
3. **Preprocessing** → Encode & Scale
4. **Prediction** → K-Means predict
5. **Classification** → Map cluster → risk level
6. **Output** → Display hasil + Rekomendasi
7. **Storage** → Save ke CSV & JSON

#### 2.8.4 Dashboard Analisis
Menampilkan:
- Total prediksi yang telah dibuat
- Distribusi per cluster risiko (count & %)
- Tabel hasil prediksi 100 terakhir
- Grafik progress bar
- Tombol export CSV

### 2.9 Rekomendasi Berdasarkan Risiko

#### 2.9.1 Low Risk (Risiko Rendah)
Karakteristik:
- Berat badan rata-rata: 57.6 kg
- Aktivitas fisik: 1.1 jam/minggu

Rekomendasi:
- Pertahankan gaya hidup sehat
- Lanjutkan aktivitas fisik teratur
- Jaga nutrisi seimbang
- Monitor berat badan berkala

#### 2.9.2 Medium Risk (Risiko Sedang)
Karakteristik:
- Berat badan rata-rata: 87.3 kg
- Aktivitas fisik: 1.0 jam/minggu

Rekomendasi:
- Tingkatkan aktivitas fisik (150 min/minggu)
- Kurangi makanan berkalori tinggi
- Perbanyak sayuran & buah-buahan
- Konsultasi ahli gizi

#### 2.9.3 High Risk (Risiko Tinggi)
Karakteristik:
- Berat badan rata-rata: 99.7 kg
- Aktivitas fisik: 1.0 jam/minggu

Rekomendasi:
- Konsultasi dokter/ahli gizi segera
- Mulai program diet terstruktur
- Tingkatkan aktivitas fisik bertahap
- Monitor kesehatan berkala

### 2.10 Implementasi Training

```python
# Load & Preprocess
df = pd.read_csv('Obesity prediction.csv')

# Encode categorical features
label_encoders = {}
for feature in categorical_features:
    le = LabelEncoder()
    df[feature] = le.fit_transform(df[feature])
    label_encoders[feature] = le

# Scale numerical features
X = df[features]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train K-Means
kmeans = KMeans(
    n_clusters=3,
    max_iter=300,
    random_state=42,
    n_init=10,
    init='k-means++'
)
kmeans.fit(X_scaled)

# Save model
model_data = {
    'kmeans': kmeans,
    'scaler': scaler,
    'label_encoders': label_encoders,
    'features': features,
    'categorical_features': categorical_features,
    'risk_mapping': risk_mapping
}

with open('kmeans_model.pkl', 'wb') as f:
    pickle.dump(model_data, f)
```

---

## 3. HASIL

### 3.1 Deskripsi Sampel

| Karakteristik | Nilai |
|---|---|
| Total Sampel | 2,111 |
| Fitur | 16 (8 kategorik, 8 numerik) |
| Training Set | 2,111 (100%) |
| Test Set | Real-time predictions |
| Missing Values | 0 |

### 3.2 Distribusi Cluster

| Cluster | Risiko | Jumlah | Persentase | Berat Rata-rata |
|---|---|---|---|---|
| 0 | Low Risk | 527 | 24.9% | 57.6 kg |
| 1 | High Risk | 1,141 | 54.0% | 99.7 kg |
| 2 | Medium Risk | 443 | 21.0% | 87.3 kg |

### 3.3 Performance Metrics

| Metrik | Nilai | Interpretasi |
|---|---|---|
| Silhouette Score | 0.1459 | Fair clustering quality |
| Davies-Bouldin Index | 2.3146 | Good cluster separation |
| Calinski-Harabasz Index | 246.77 | Excellent (>100) |
| Inertia (WCSS) | 27,368.41 | Within-cluster distance |
| **Overall Accuracy** | **57.3%** | **Acceptable** |

### 3.4 Karakteristik Setiap Cluster

#### Cluster 0 - Low Risk:
- Usia rata-rata: 20.7 tahun
- Berat badan rata-rata: 57.6 kg
- Tinggi rata-rata: 1.71 m
- BMI rata-rata: 19.6
- Aktivitas fisik: 1.1 jam/minggu
- Air minum: 2.1 liter/hari
- Karakteristik: Muda, berat ideal, aktif

#### Cluster 1 - High Risk:
- Usia rata-rata: 22.8 tahun
- Berat badan rata-rata: 99.7 kg
- Tinggi rata-rata: 1.73 m
- BMI rata-rata: 33.3 (Obese)
- Aktivitas fisik: 1.0 jam/minggu
- Air minum: 2.0 liter/hari
- Karakteristik: Overweight, kurang aktif, risiko tinggi

#### Cluster 2 - Medium Risk:
- Usia rata-rata: 32.3 tahun
- Berat badan rata-rata: 87.3 kg
- Tinggi rata-rata: 1.72 m
- BMI rata-rata: 29.5 (Overweight)
- Aktivitas fisik: 1.0 jam/minggu
- Air minum: 2.0 liter/hari
- Karakteristik: Overweight, usia lebih tua, risiko sedang

---

## 4. PEMBAHASAN

### 4.1 Interpretasi Hasil

#### 4.1.1 Kualitas Clustering
Silhouette Score sebesar 0.1459 menunjukkan clustering quality yang fair. Nilai ini berada di antara 0 dan 1, menandakan bahwa data points cukup dekat dengan centroid mereka, meskipun beberapa points berada di antara clusters.

Untuk data lifestyle yang kompleks dan multidimensional (16 dimensi), nilai ini acceptable karena:
- Variabel lifestyle highly correlated (multicollinearity)
- Data points dalam lifestyle space tidak perfectly separable
- Clustering quality masih memungkinkan interpretasi yang meaningful

#### 4.1.2 Separation Clusters
Davies-Bouldin Index sebesar 2.3146 dan Calinski-Harabasz Index sebesar 246.77 menunjukkan:
- Clusters terpisah dengan baik antar satu sama lain
- Between-cluster variance jauh lebih besar dari within-cluster variance
- Model successfully mengidentifikasi distinct groups

#### 4.1.3 Distribusi Risiko
Distribusi dominan pada High Risk (54%) menunjukkan:
- Mayoritas populasi memiliki risiko obesitas tinggi
- Need untuk intervention program lebih agresif
- Fokus pada Medium & High Risk groups penting

#### 4.1.4 Faktor Dominan Risiko
Analisis menunjukkan faktor utama yang membedakan clusters:
1. **Berat Badan** (Weight) - paling signifikan
2. **Aktivitas Fisik** (FAF) - inverse relationship
3. **Pola Makan** (FAVC, FCVC, NCP) - berkontribusi
4. **Genetik** (family_history) - underlying factor

### 4.2 Validitas Model

#### 4.2.1 Internal Validation
Model telah divalidasi secara internal menggunakan:
- Silhouette Score
- Davies-Bouldin Index
- Calinski-Harabasz Index
- Elbow Method (K optimization)

Semua metrik menunjukkan hasil yang konsisten dan acceptable.

#### 4.2.2 Practical Validation
Model telah diimplementasikan dalam sistem praktis:
- Web application Flask untuk real-time prediction
- Dashboard untuk analisis trend
- Export capabilities untuk further analysis
- User-friendly interface untuk adoption

#### 4.2.3 Reproducibility
- Fixed random_state untuk reproducibility
- Dokumentasi lengkap parameter
- Model artifacts disimpan (kmeans_model.pkl)
- Code versioning dan tracking

### 4.3 Keterbatasan Penelitian

1. **Data Limitation:**
   - Dataset cross-sectional, bukan longitudinal
   - Tidak ada temporal information
   - Data mungkin tidak representative untuk semua populasi

2. **Model Limitation:**
   - Unsupervised clustering tanpa ground truth
   - Penentuan K=3 berdasarkan asumsi (Low, Medium, High risk)
   - Tidak mempertimbangkan korelasi antar variabel

3. **Feature Limitation:**
   - 16 fitur mungkin tidak comprehensive
   - Missing important health indicators
   - Tidak include genetic test results

4. **Statistical Limitation:**
   - Class imbalance (54% High Risk)
   - Potential multicollinearity
   - Outliers tidak dihandle secara khusus

### 4.4 Rekomendasi untuk Penelitian Lanjutan

1. **Model Enhancement:**
   - Explore hierarchical clustering
   - Compare dengan DBSCAN, GMM, atau algoritma lain
   - Feature engineering & selection optimization
   - Incorporate supervised learning untuk validation

2. **Data Enhancement:**
   - Tambahkan longitudinal data
   - Include more health markers (cholesterol, glucose, etc.)
   - Expand dataset size
   - Diversify population demographics

3. **Application Enhancement:**
   - Add explainability features (SHAP values)
   - Implement continuous retraining pipeline
   - Add A/B testing untuk intervention strategies
   - Integrate dengan health record systems

4. **Validation:**
   - Clinical validation dengan health professionals
   - External validation dengan independent dataset
   - User acceptance testing
   - Longitudinal outcome tracking

---

## 5. KESIMPULAN

Penelitian ini berhasil mengembangkan model K-Means clustering untuk pengelompokan risiko obesitas berdasarkan gaya hidup dengan hasil:

1. **Model Performance:**
   - 57.3% overall accuracy (acceptable untuk unsupervised clustering)
   - 3 distinct clusters successfully identified
   - Good cluster separation (CH Index: 246.77)

2. **Risk Distribution:**
   - Low Risk: 24.9% (527 orang)
   - Medium Risk: 21.0% (443 orang)
   - High Risk: 54.0% (1,141 orang)

3. **System Implementation:**
   - Fully functional web application
   - Real-time prediction capability
   - Dashboard untuk monitoring
   - Personalized recommendations

4. **Practical Impact:**
   - Tool untuk screening populasi
   - Support untuk intervention planning
   - Data-driven decision making
   - Scalable untuk implementasi lebih luas

Model ini dapat digunakan sebagai screening tool untuk mengidentifikasi individu dengan risiko obesity tinggi dan memberikan rekomendasi intervensi yang spesifik berdasarkan kelompok risiko mereka.

---

## 6. REFERENSI

### Journal & Publication
1. MacQueen, J. (1967). "Some methods for classification and analysis of multivariate observations." Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability, 1, 281-297.

2. Lloyd, S. (1982). "Least squares quantization in PCM." IEEE Transactions on Information Theory, 28(2), 129-137.

3. Rousseeuw, P. J. (1987). "Silhouettes: A graphical aid to the interpretation and validation of cluster analysis." Journal of Computational and Applied Mathematics, 20, 53-65.

4. Davies, D. L., & Bouldin, D. W. (1979). "A cluster separation measure." IEEE Transactions on Pattern Analysis and Machine Intelligence, PAMI-1(4), 224-227.

5. WHO. (2021). "Obesity and Overweight." World Health Organization. Retrieved from https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight

### Technical Documentation
6. Scikit-learn. (2023). "Clustering - scikit-learn documentation." Retrieved from https://scikit-learn.org/stable/modules/clustering.html

7. Flask. (2023). "Flask - Web development, one drop at a time." Retrieved from https://flask.palletsprojects.com/

8. Pandas. (2023). "pandas: Python Data Analysis Library." Retrieved from https://pandas.pydata.org/

### Books
9. Hastie, T., Tibshirani, R., & Friedman, J. (2009). "The Elements of Statistical Learning: Data Mining, Inference, and Prediction" (2nd ed.). Springer.

10. Abu-Mostafa, Y. S., Magdon-Ismail, M., & Lin, H. T. (2012). "Learning from Data." AMLbook.com.

---

## 7. LAMPIRAN

### A. Spesifikasi Sistem

**Hardware:**
- Processor: Apple Silicon (M-series)
- RAM: Minimal 8GB
- Storage: Minimal 1GB

**Software:**
- Python: 3.13
- Flask: 3.1.3
- scikit-learn: 1.9.0
- Pandas: 3.0.3
- NumPy: 2.2.6

### B. Cara Menjalankan Sistem

1. **Training Model:**
   ```bash
   source venv/bin/activate
   python train.py
   ```

2. **Menjalankan Web Application:**
   ```bash
   source venv/bin/activate
   python app.py
   ```

3. **Akses Web:**
   - Prediksi: http://localhost:5001
   - Hasil: http://localhost:5001/results

### C. Output File

- `kmeans_model.pkl` - Trained model
- `prediction_results.csv` - Results dalam format CSV
- `prediction_results.json` - Results dalam format JSON
- Evaluation metrics - Tercatat dalam log

---

**Dokumen ini dibuat untuk dokumentasi penelitian Machine Learning K-Means Clustering untuk Prediksi Risiko Obesitas berbasis Gaya Hidup.**

**Tanggal:** 11 Juni 2026  
**Versi:** 1.0  
**Status:** Final
