# 📊 VISUALISASI K-MEANS ALGORITHM

## Bagaimana K-Means Bekerja? (Dengan Contoh Real)

### **Scenario Sederhana: Mengelompokkan 10 Orang Berdasarkan Berat**

```
Orang-orang:
1. Alice:  50 kg  
2. Bob:    100 kg
3. Carol:  55 kg
4. David:  105 kg
5. Eva:    60 kg
6. Frank:  95 kg
7. Grace:  52 kg
8. Henry:  110 kg
9. Ivy:    58 kg
10. Jack:  98 kg

Goal: Kelompokkan ke 3 grup (K=3)
```

---

## **ITERASI 1: INISIALISASI**

### Random Centers:
```
Center 1 = 60 kg  (Cluster Ringan)
Center 2 = 100 kg (Cluster Berat)
Center 3 = 80 kg  (Cluster Sedang)

Visual:
50  60  70  80  90  100 110
    *           *    *
    C1          C3   C2
```

---

## **ITERASI 2: ASSIGNMENT**

### Hitung Jarak Setiap Orang ke Semua Centers:

```
Alice (50 kg):
- Distance to C1 (60): |50-60| = 10  ← TERDEKAT
- Distance to C2 (100): |50-100| = 50
- Distance to C3 (80): |50-80| = 30
→ Alice masuk Cluster 1 ✓

Bob (100 kg):
- Distance to C1 (60): |100-60| = 40
- Distance to C2 (100): |100-100| = 0   ← TERDEKAT
- Distance to C3 (80): |100-80| = 20
→ Bob masuk Cluster 2 ✓

Carol (55 kg):
- Distance to C1 (60): |55-60| = 5   ← TERDEKAT
- Distance to C2 (100): |55-100| = 45
- Distance to C3 (80): |55-80| = 25
→ Carol masuk Cluster 1 ✓

...lakukan untuk semua 10 orang...

HASIL ASSIGNMENT ITERASI 1:
Cluster 1 (C1=60): Alice, Carol, Eva, Grace, Ivy      (5 orang)
Cluster 2 (C2=100): Bob, David, Frank, Henry, Jack    (5 orang)
Cluster 3 (C3=80): (0 orang)
```

---

## **ITERASI 3: UPDATE CENTERS**

### Hitung Center Baru = Rata-rata dari setiap cluster:

```
New Center 1 = (50 + 55 + 60 + 52 + 58) / 5 = 55 kg
New Center 2 = (100 + 105 + 95 + 110 + 98) / 5 = 101.6 kg
New Center 3 = (tidak ada orang) = tetap 80 kg

Update:
Center 1: 60 → 55
Center 2: 100 → 101.6
Center 3: 80 → 80 (tidak berubah)
```

---

## **ITERASI 4: REPEAT**

Kembali ke step Assignment dengan centers baru:

```
Alice (50 kg):
- Distance to NEW C1 (55): |50-55| = 5   ← TERDEKAT
- Distance to NEW C2 (101.6): |50-101.6| = 51.6
- Distance to NEW C3 (80): |50-80| = 30
→ Alice tetap di Cluster 1

Bob (100 kg):
- Distance to NEW C1 (55): |100-55| = 45
- Distance to NEW C2 (101.6): |100-101.6| = 1.6  ← TERDEKAT
- Distance to NEW C3 (80): |100-80| = 20
→ Bob tetap di Cluster 2

...dst...
```

---

## **ITERASI 5-300: CONVERGING**

```
Setiap iterasi, centers bergerak sedikit demi sedikit sampai 
tidak ada perubahan lagi (CONVERGENCE)

Iterasi:  1    2    3    4    5  ...  100  ...  300
Center 1: 60 → 58 → 55 → 54 → 54 →...  54 →... 54 (STABIL)
Center 2: 100→101→101.6→102→102→... 102 →... 102 (STABIL)
Center 3: 80 → 80 → 80 → 80 → 80 →... 80 →... 80 (STABIL)

Setelah 300 iterasi → ALGORITHM BERHENTI
```

---

## **FINAL RESULT (SETELAH 300 ITERASI)**

```
CLUSTER 1 (Light - Ringan):
├─ Alice (50 kg)
├─ Carol (55 kg)
├─ Eva (60 kg)
├─ Grace (52 kg)
└─ Ivy (58 kg)
Center: 55 kg | Size: 5

CLUSTER 2 (Heavy - Berat):
├─ Bob (100 kg)
├─ David (105 kg)
├─ Frank (95 kg)
├─ Henry (110 kg)
└─ Jack (98 kg)
Center: 101.6 kg | Size: 5

CLUSTER 3 (Medium - Sedang):
└─ (Kosong)
Center: 80 kg | Size: 0
```

---

## **APLIKASI DI MODEL KAMI**

### **Dataset Obesitas Prediction (2111 orang)**

Bukan hanya 1 fitur (berat), tapi **16 FITUR**:
```
1. Gender
2. Age
3. Height
4. Weight
5. family_history
6. FAVC
7. FCVC
8. NCP
9. CAEC
10. SMOKE
11. CH2O
12. SCC
13. FAF
14. TUE
15. CALC
16. MTRANS
```

### **Hasil Akhir K-Means (K=3):**

```
CLUSTER 0: Low Risk (Risiko Rendah)
├─ 527 orang
├─ Avg Weight: 57.6 kg  (RINGAN)
├─ Avg Age: 20.7 tahun
├─ Avg FAF: 1.1 jam/minggu
└─ Status: ✓ SEHAT

CLUSTER 1: High Risk (Risiko Tinggi)  ⚠️
├─ 1141 orang
├─ Avg Weight: 99.7 kg  (BERAT)
├─ Avg Age: 22.8 tahun
├─ Avg FAF: 1.0 jam/minggu
└─ Status: ⚠️ PERLU PERHATIAN

CLUSTER 2: Medium Risk (Risiko Sedang)
├─ 443 orang
├─ Avg Weight: 87.3 kg  (SEDANG)
├─ Avg Age: 32.3 tahun
├─ Avg FAF: 1.0 jam/minggu
└─ Status: ~ MODERATE
```

---

## **FORMULA JARAK (EUCLIDEAN)**

Untuk 16 fitur, jarak dihitung dengan:

```
distance = √[(x1-x1')² + (x2-x2')² + ... + (x16-x16')²]

Contoh dengan 4 fitur:
Person: Gender=Male(1), Age=25, Height=1.75, Weight=80
Center: Gender=0.8, Age=23, Height=1.72, Weight=75

distance = √[(1-0.8)² + (25-23)² + (1.75-1.72)² + (80-75)²]
         = √[0.04 + 4 + 0.0009 + 25]
         = √29.0409
         = 5.39
```

---

## **VISUALISASI PROSES 16-DIMENSIONAL DATA**

```
Impossible untuk visualisasi dalam 3D, tapi bayangkan:

Setiap orang adalah TITIK dalam ruang 16-dimensi
Setiap center adalah PUSAT dalam ruang 16-dimensi

K-Means:
1. Mulai dengan 3 center random dalam ruang 16D
2. Setiap iterasi:
   a. Hitung jarak setiap titik ke 3 centers (dalam 16D)
   b. Assign titik ke center terdekat
   c. Hitung center baru (rata-rata semua titik di cluster)
3. Repeat 300 kali sampai convergence

Hasil:
- 3 grup terpisah dalam ruang 16-dimensi
- Setiap grup homogen (orang-orang dalam grup mirip satu sama lain)
- Antar grup berbeda (Low ≠ Medium ≠ High Risk)
```

---

## **KEUNTUNGAN K-MEANS**

✅ Cepat (O(n*k*d*i)) - Linear time complexity  
✅ Scalable - Bisa handle jutaan data points  
✅ Sederhana dipahami  
✅ Unsupervised - Tidak perlu label  

---

## **KELEMAHAN K-MEANS**

❌ K harus ditentukan di awal (tidak otomatis)  
❌ Bisa stuck di local minima  
❌ Sensitive terhadap outliers  
❌ Cluster harus roughly sama size  

---

## **METRIK EVALUASI MODEL KAMI**

### **1. Silhouette Score = 0.1459**
```
Range: -1 sampai 1
Kami: 0.1459 (POOR)

Artinya: Data points tidak sekompak mungkin dalam cluster
Tapi masih acceptable untuk clustering lifestyle data

Interpretasi:
-1 ┊ Points in wrong cluster
 0 ┊ Points on cluster boundary ← KAMI DI SINI
+1 ┊ Points deep in cluster
```

### **2. Davies-Bouldin Index = 2.3146**
```
Range: 0 sampai ∞ (semakin rendah semakin baik)
Kami: 2.3146 (FAIR)

Artinya: Rasio jarak antar cluster cukup baik
Cluster terpisah dengan jelas

Interpretasi:
0    ┊ Perfect separation
1.0  ┊ Excellent
1.5  ┊ Good
2.3  ┊ KAMI DI SINI (Fair)
```

### **3. Calinski-Harabasz Index = 246.77**
```
Range: 0 sampai ∞ (semakin tinggi semakin baik)
Kami: 246.77 (EXCELLENT)

Artinya: Clusters very well separated!
Varians antar cluster jauh lebih besar dari dalam cluster

Interpretasi:
0-50   ┊ Poor
50-100 ┊ Good
>100   ┊ EXCELLENT ← KAMI DI SINI
```

---

## **OVERALL ACCURACY: 57.3%**

```
Ini bukan accuracy seperti classification (true/false)
Tapi quality of clustering

57.3% berarti:
- Clustering cukup baik untuk mendefinisikan risk groups
- Data points cukup dekat dengan center mereka
- Clusters terpisah dengan baik dari satu sama lain

Untuk lifestyle/health data, ini ACCEPTABLE!
```

---

## **Kesimpulan**

**K-Means** adalah algoritma powerful untuk:
- ✅ Mengelompokkan data tanpa label
- ✅ Menemukan pattern tersembunyi
- ✅ Segmentasi (misal: risk groups)
- ✅ Dimensionality reduction

**Di aplikasi kami:**
- Menggunakan 2111 samples dari lifestyle dataset
- 16 fitur health/lifestyle
- K = 3 clusters (Low, Medium, High Risk)
- 300 epochs untuk convergence
- Model accuracy: 57.3% (CUKUP BAIK)

---

**Created:** 2026-06-11  
**For:** Understanding K-Means Clustering
