"""
K-MEANS OBESITY RISK PREDICTION SYSTEM
=====================================
Sistem Prediksi Risiko Obesitas Berbasis K-Means Clustering

Aplikasi ini menggunakan model K-Means yang telah dilatih untuk 
memprediksi tingkat risiko obesitas seseorang berdasarkan 
gaya hidup dan data antropometrik.

Fitur-Fitur (Feature Definitions):
- Gender: Jenis Kelamin (Male/Female)
- Age: Usia (tahun)
- Height: Tinggi Badan (cm)
- Weight: Berat Badan (kg)
- family_history: Riwayat Keluarga dengan Overweight (yes/no)
- FAVC: Konsumsi Makanan Berkalori Tinggi (yes/no) - Frequent consumption of high caloric food
- FCVC: Konsumsi Sayuran (frekuensi per minggu) - Frequency of Vegetable Consumption
- NCP: Jumlah Makan Utama per Hari (Number of main meals per day)
- CAEC: Konsumsi Makanan antar Jam (Between meals food consumption)
- SMOKE: Status Perokok (yes/no)
- CH2O: Konsumsi Air Putih per Hari (Liters of water daily)
- SCC: Menghitung Kalori (yes/no) - Calories counting
- FAF: Frekuensi Aktivitas Fisik (Frequency of physical activity) - per minggu
- TUE: Waktu Penggunaan Teknologi (Time using technology) - jam per hari
- CALC: Konsumsi Alkohol (Alcohol consumption)
- MTRANS: Mode Transportasi (Transportation used)

Hasil Prediksi Dikategorikan Menjadi 3 Tingkat Risiko:
- Low Risk (Rendah): Risiko obesitas rendah
- Medium Risk (Sedang): Risiko obesitas sedang  
- High Risk (Tinggi): Risiko obesitas tinggi
"""

from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os
import json
from datetime import datetime
import csv
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

app = Flask(__name__)

# ============================================
# FILE STORAGE CONFIGURATION
# ============================================
RESULTS_FILE = 'prediction_results.csv'  # File CSV untuk menyimpan hasil prediksi
RESULTS_JSON = 'prediction_results.json'  # File JSON untuk backup hasil prediksi
RESULTS_HEADER = [
    'Timestamp', 'Name', 'Gender', 'Age', 'Height', 'Weight', 'BMI', 'family_history',
    'FAVC', 'FCVC', 'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 'CALC',
    'MTRANS', 'Cluster', 'Risk_Level', 'Distance', 'Description'
]

# ============================================
# INITIALIZE CSV FILE
# ============================================
# Buat file CSV dengan header jika belum ada
if not os.path.exists(RESULTS_FILE) or os.path.getsize(RESULTS_FILE) == 0:
    with open(RESULTS_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(RESULTS_HEADER)

# ============================================
# LOAD TRAINED K-MEANS MODEL
# ============================================
# Muat model yang sudah dilatih dari file pickle (prefer model BMI + RobustScaler)
MODEL_FILE = 'kmeans_model_bmi_robust.pkl'

if not os.path.exists(MODEL_FILE):
    # fallback to original model if new one not present
    MODEL_FILE = 'kmeans_model.pkl'

if not os.path.exists(MODEL_FILE):
    print("❌ ERROR: File model tidak ditemukan!")
    print("💡 Silakan jalankan 'python train.py' atau 'python retrain_bmi_robust.py' terlebih dahulu.")
    exit(1)

print(f"📦 Memuat model K-Means dari {MODEL_FILE} ...")
with open(MODEL_FILE, 'rb') as f:
    model_data = pickle.load(f)

# Extract komponen model dari pickle file
kmeans = model_data['kmeans']  # Model K-Means (dengan 3 cluster)
scaler = model_data['scaler']  # StandardScaler untuk normalisasi data
label_encoders = model_data['label_encoders']  # LabelEncoder untuk features kategori
features = model_data['features']  # Daftar nama features
categorical_features = model_data['categorical_features']  # Daftar features kategori
risk_mapping = model_data['risk_mapping']  # Mapping cluster -> risk level

# Allowed category values untuk validasi input
allowed_categories = {
    feature: list(label_encoders[feature].classes_)
    for feature in categorical_features
}


# ============================================
# RISK LEVEL RECOMMENDATIONS
# ============================================
# Rekomendasi dan deskripsi untuk setiap tingkat risiko
risk_recommendations = {
    'Low Risk': {
        'description': 'Risiko Obesitas Rendah',
        'color': 'success',
        'recommendations': [
            'Pertahankan gaya hidup sehat Anda saat ini',
            'Lanjutkan aktivitas fisik teratur',
            'Jaga konsumsi nutrisi seimbang',
            'Terus pantau berat badan secara berkala'
        ]
    },
    'Medium Risk': {
        'description': 'Risiko Obesitas Sedang',
        'color': 'warning',
        'recommendations': [
            'Tingkatkan aktivitas fisik menjadi minimal 150 menit per minggu',
            'Kurangi makanan berkalori tinggi',
            'Perbanyak konsumsi sayuran dan buah-buahan',
            'Pantau berat badan secara rutin',
            'Pertimbangkan konsultasi dengan ahli gizi'
        ]
    },
    'High Risk': {
        'description': 'Risiko Obesitas Tinggi',
        'color': 'danger',
        'recommendations': [
            'Segera konsultasi dengan dokter atau ahli gizi',
            'Mulai program diet terstruktur',
            'Tingkatkan aktivitas fisik secara bertahap',
            'Kurangi konsumsi makanan berlemak dan gula',
            'Monitor berat badan dan kesehatan secara berkala'
        ]
    }
}

# ============================================
# HELPER FUNCTIONS
# ============================================

def save_result(input_data, result):
    """
    Simpan hasil prediksi ke file CSV dan JSON untuk riwayat lengkap.
    
    Parameters:
    -----------
    input_data : dict
        Data input dari user (Gender, Age, Height, Weight, dll)
    result : dict
        Hasil prediksi dari model K-Means
        
    Menyimpan hasil ke:
    - CSV file: untuk analisis mudah di Excel/spreadsheet
    - JSON file: untuk akses data terstruktur via API
    """
    try:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        row = [
            timestamp,
            input_data.get('Name', 'Anonymous'),
            input_data.get('Gender', 'N/A'),
            input_data.get('Age', 'N/A'),
            input_data.get('Height', 'N/A'),
            input_data.get('Weight', 'N/A'),
            input_data.get('BMI', 'N/A'),
            input_data.get('family_history', 'N/A'),
            input_data.get('FAVC', 'N/A'),
            input_data.get('FCVC', 'N/A'),
            input_data.get('NCP', 'N/A'),
            input_data.get('CAEC', 'N/A'),
            input_data.get('SMOKE', 'N/A'),
            input_data.get('CH2O', 'N/A'),
            input_data.get('SCC', 'N/A'),
            input_data.get('FAF', 'N/A'),
            input_data.get('TUE', 'N/A'),
            input_data.get('CALC', 'N/A'),
            input_data.get('MTRANS', 'N/A'),
            result.get('cluster', 'N/A'),
            result.get('risk_level', 'N/A'),
            result.get('distance', 'N/A'),
            result.get('description', 'N/A')
        ]

        with open(RESULTS_FILE, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)

        all_results = []
        if os.path.exists(RESULTS_JSON):
            with open(RESULTS_JSON, 'r') as f:
                all_results = json.load(f)

        result_entry = {
            'timestamp': datetime.now().isoformat(),
            'input': input_data,
            'output': result
        }
        all_results.append(result_entry)

        with open(RESULTS_JSON, 'w') as f:
            json.dump(all_results, f, indent=2)
            
    except Exception as e:
        print(f"Error saving result: {str(e)}")

def load_results_analysis():
    """
    Muat dan analisis semua hasil prediksi yang telah disimpan.
    
    Returns:
    --------
    dict : {
        'total': int - Total jumlah prediksi
        'by_risk': dict - Pengelompokan hasil berdasarkan tingkat risiko
        'results': list - 100 hasil prediksi terakhir
    }
    
    Fungsi ini menganalisis file JSON hasil prediksi untuk 
    menampilkan statistik dan riwayat prediksi.
    """
    try:
        if not os.path.exists(RESULTS_JSON):
            return {
                'total': 0,
                'by_risk': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                'results': []
            }
        
        with open(RESULTS_JSON, 'r') as f:
            results = json.load(f)
        
        # Count by risk level
        by_risk = {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0}
        for r in results:
            risk = r.get('output', {}).get('risk_level', 'Unknown')
            if risk in by_risk:
                by_risk[risk] += 1
        
        return {
            'total': len(results),
            'by_risk': by_risk,
            'results': results[-100:]  # Last 100 results
        }
    except Exception as e:
        print(f"Error loading results: {str(e)}")
        return {'total': 0, 'by_risk': {}, 'results': []}

def validate_input_data(input_data):
    """
    Validasi data input sebelum diproses oleh model.
    """
    errors = []

    numeric_ranges = {
        'Age': (1, 120),
        # Accept Height in meters or centimeters (e.g. 1.7 or 170)
        'Height': (0.5, 250),
        'Weight': (10, 300),
        'FCVC': (0, 20),
        'NCP': (1, 10),
        'CH2O': (0, 10),
        'FAF': (0, 20),
        'TUE': (0, 24)
    }

    for field, (min_value, max_value) in numeric_ranges.items():
        value = input_data.get(field)
        if value is None:
            errors.append(f'Field {field} tidak boleh kosong.')
            continue
        try:
            value = float(value)
            if value < min_value or value > max_value:
                errors.append(f'{field} harus berada di antara {min_value} dan {max_value}.')
        except (ValueError, TypeError):
            errors.append(f'{field} harus berupa angka.')

    for feature in categorical_features:
        value = input_data.get(feature)
        if value is None:
            errors.append(f'Field {feature} tidak boleh kosong.')
            continue

        allowed = allowed_categories.get(feature, [])
        if str(value) not in allowed:
            errors.append(
                f'Field {feature} harus salah satu dari: {allowed}. Nilai saat ini: {value}'
            )

    if errors:
        return False, '; '.join(errors)
    return True, ''


def predict_risk(input_data):
    """
    Prediksi tingkat risiko obesitas berdasarkan data input.
    
    Pipeline Prediksi:
    1. Encode fitur kategori (Gender, FAVC, SMOKE, dll)
    2. Seleksi fitur yang sama dengan training data
    3. Normalisasi data menggunakan scaler
    4. Prediksi cluster menggunakan K-Means
    5. Mapping cluster ke tingkat risiko
    6. Hitung jarak ke pusat cluster
    
    Parameters:
    -----------
    input_data : dict
        Data dengan semua 16 fitur yang diperlukan
        
    Returns:
    --------
    dict : {
        'success': bool,
        'cluster': int (0, 1, atau 2),
        'risk_level': str (Low Risk, Medium Risk, atau High Risk),
        'distance': float (jarak ke pusat cluster)
    }
    """
    try:
        # Create DataFrame from input
        df_input = pd.DataFrame([input_data])
        
        # Encode categorical features
        for feature in categorical_features:
            if feature in df_input.columns:
                le = label_encoders[feature]
                df_input[feature] = le.transform(df_input[feature])
        
        # Select only the features used in training
        df_input = df_input[features]
        
        # Scale features
        X_scaled = scaler.transform(df_input)
        
        # Predict cluster
        cluster = kmeans.predict(X_scaled)[0]
        
        # Get risk level
        risk_level = risk_mapping[cluster]
        
        # Calculate distance to cluster center
        distance = np.linalg.norm(X_scaled[0] - kmeans.cluster_centers_[cluster])
        
        return {
            'success': True,
            'cluster': int(cluster),
            'risk_level': risk_level,
            'distance': float(distance)
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }
    
# ============================================
# FLASK ROUTES / API ENDPOINTS
# ============================================

def get_model_analysis():
    """
    Hitung metrik evaluasi model K-Means
    
    Returns:
    --------
    dict : {
        'silhouette': float,
        'davies_bouldin': float,
        'calinski_harabasz': float,
        'quality_score': float,
        'quality_status': str
    }
    """
    try:
        # Load original data
        df = pd.read_csv('Obesity prediction.csv')
        
        # Encode categorical features
        data = df.copy()
        label_encoders_temp = {}
        for feature in categorical_features:
            le = LabelEncoder()
            data[feature] = le.fit_transform(data[feature])
            label_encoders_temp[feature] = le
        
        # Extract and scale features
        X = data[features]
        X_scaled = scaler.transform(X)
        
        # Get predictions from kmeans
        labels = kmeans.labels_
        
        # Calculate metrics
        silhouette = silhouette_score(X_scaled, labels)
        davies_bouldin = davies_bouldin_score(X_scaled, labels)
        calinski_harabasz = calinski_harabasz_score(X_scaled, labels)
        
        # Calculate overall accuracy
        accuracy_silhouette = ((silhouette + 1) / 2) * 100
        accuracy_davies_bouldin = max(0, (1 - davies_bouldin / 2) * 100)
        accuracy_calinski = min(100, (calinski_harabasz / 150) * 100)
        overall_accuracy = (accuracy_silhouette * 0.5 + accuracy_davies_bouldin * 0.3 + accuracy_calinski * 0.2)
        
        # Determine quality status
        if overall_accuracy >= 85:
            quality_status = '⭐⭐⭐⭐⭐ EXCELLENT (>85%)'
        elif overall_accuracy >= 70:
            quality_status = '⭐⭐⭐⭐ VERY GOOD (70-85%)'
        elif overall_accuracy >= 60:
            quality_status = '⭐⭐⭐ GOOD (60-70%)'
        elif overall_accuracy >= 50:
            quality_status = '⭐⭐ FAIR (50-60%)'
        else:
            quality_status = '⭐ POOR (<50%)'
        
        return {
            'silhouette': float(silhouette),
            'davies_bouldin': float(davies_bouldin),
            'calinski_harabasz': float(calinski_harabasz),
            'quality_score': float(overall_accuracy),
            'quality_status': quality_status,
            'inertia': float(kmeans.inertia_),
            'n_clusters': 3,
            'n_samples': len(X),
            'n_features': len(features)
        }
    except Exception as e:
        print(f"Error calculating model analysis: {str(e)}")
        return {}

@app.route('/')
def index():
    """
    Halaman utama (Home Page)
    Menampilkan form input untuk prediksi risiko obesitas
    """
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    API Endpoint untuk Prediksi Risiko Obesitas
    
    Method: POST
    Content-Type: application/json
    
    Request JSON harus berisi semua 16 fitur:
    {
        "Gender": "Male" atau "Female",
        "Age": 25,
        "Height": 175.5,
        "Weight": 80.0,
        "family_history": "yes" atau "no",
        "FAVC": "yes" atau "no",
        "FCVC": 2.5,
        "NCP": 3,
        "CAEC": "Sometimes" / "Frequently" / "Always" / "no",
        "SMOKE": "yes" atau "no",
        "CH2O": 2.5,
        "SCC": "yes" atau "no",
        "FAF": 3.5,
        "TUE": 3.0,
        "CALC": "Sometimes" / "Frequently" / "Always" / "no",
        "MTRANS": "Public_Transportation" / "Walking" / "Automobile" / "Bike" / "Motorbike"
    }
    
    Response: JSON dengan hasil prediksi dan rekomendasi
    """
    try:
        data = request.json
        
        # Validate input
        # If model expects BMI, compute it from Height/Weight; do not require BMI from client
        required_fields = [f for f in features if f != 'BMI']
        if not isinstance(data, dict) or not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'error': f'Missing required fields. Required: {required_fields}'
            }), 400

        input_data = {
            'Name': str(data.get('Name', 'Anonymous')),
            'Gender': data.get('Gender'),
            'Age': data.get('Age'),
            'Height': data.get('Height'),
            'Weight': data.get('Weight'),
            'family_history': data.get('family_history'),
            'FAVC': data.get('FAVC'),
            'FCVC': data.get('FCVC'),
            'NCP': data.get('NCP'),
            'CAEC': data.get('CAEC'),
            'SMOKE': data.get('SMOKE'),
            'CH2O': data.get('CH2O'),
            'SCC': data.get('SCC'),
            'FAF': data.get('FAF'),
            'TUE': data.get('TUE'),
            'CALC': data.get('CALC'),
            'MTRANS': data.get('MTRANS')
        }

        is_valid, validation_message = validate_input_data(input_data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': validation_message
            }), 400

        # Convert numeric fields after validation
        try:
            input_data['Age'] = float(input_data['Age'])
            input_data['Height'] = float(input_data['Height'])
            input_data['Weight'] = float(input_data['Weight'])
            input_data['FCVC'] = float(input_data['FCVC'])
            input_data['NCP'] = float(input_data['NCP'])
            input_data['CH2O'] = float(input_data['CH2O'])
            input_data['FAF'] = float(input_data['FAF'])
            input_data['TUE'] = float(input_data['TUE'])
        except (ValueError, TypeError) as e:
            return jsonify({
                'success': False,
                'error': 'Field numeric tidak valid. Pastikan semua angka benar.'
            }), 400

        # Normalize categorical values as strings
        for feature in categorical_features:
            input_data[feature] = str(input_data[feature])

        # Compute BMI (dataset uses Height in meters)
        # If users provide Height in cm, convert to meters when it's > 3
        h = input_data['Height']
        if h > 3:  # input likely in cm
            h = h / 100.0
        input_data['Height'] = h
        input_data['BMI'] = input_data['Weight'] / (h ** 2)

        result = predict_risk(input_data)
        
        if result['success']:
            risk_level = result['risk_level']
            result['description'] = risk_recommendations[risk_level]['description']
            result['color'] = risk_recommendations[risk_level]['color']
            result['recommendations'] = risk_recommendations[risk_level]['recommendations']
            
            # Save result to file
            save_result(input_data, result)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health():
    """
    Health Check Endpoint
    Digunakan untuk mengecek status server apakah sedang berjalan
    
    Response: {"status": "OK", "message": "..."}
    """
    return jsonify({'status': 'OK', 'message': 'K-Means Obesity Risk Prediction System is running'})

@app.route('/results')
def results():
    """
    Halaman Dashboard Hasil Prediksi
    Menampilkan grafik dan statistik semua prediksi yang telah dilakukan
    - Total prediksi
    - Jumlah per tingkat risiko (Low, Medium, High)
    - Riwayat 100 prediksi terakhir
    - Metrik evaluasi model
    """
    analysis = load_results_analysis()
    model_analysis = get_model_analysis()
    return render_template('results.html', analysis=analysis, model_analysis=model_analysis)

@app.route('/api/analysis')
def api_analysis():
    """
    API Endpoint untuk Data Analisis
    Mengembalikan statistik prediksi dan metrik model dalam format JSON
    
    Response: {
        'prediction_analysis': {
            'total': int,
            'by_risk': {...},
            'results': list
        },
        'model_analysis': {
            'silhouette': float,
            'davies_bouldin': float,
            'calinski_harabasz': float,
            'overall_accuracy': float,
            'quality_status': str
        }
    }
    """
    analysis = load_results_analysis()
    model_analysis = get_model_analysis()
    return jsonify({
        'prediction_analysis': analysis,
        'model_analysis': model_analysis
    })

@app.route('/api/results-json')
def api_results_json():
    """
    API Endpoint untuk Mengambil Semua Hasil Prediksi (Raw JSON)
    Mengembalikan data mentah tanpa pemrosesan tambahan
    
    Response: {
        'success': bool,
        'data': [
            {
                'timestamp': ISO datetime,
                'input': {semua input features},
                'output': {hasil prediksi}
            },
            ...
        ]
    }
    """
    try:
        if os.path.exists(RESULTS_JSON):
            with open(RESULTS_JSON, 'r') as f:
                results = json.load(f)
            return jsonify({'success': True, 'data': results})
        else:
            return jsonify({'success': True, 'data': []})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/model-analysis')
def model_analysis_page():
    """
    Halaman Analisis Model K-Means
    Menampilkan metrik evaluasi dan detail model
    """
    model_analysis = get_model_analysis()
    return render_template('model_analysis.html', model_analysis=model_analysis)

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🏥 K-MEANS OBESITY RISK PREDICTION SYSTEM")
    print("   Sistem Prediksi Risiko Obesitas Berbasis K-Means Clustering")
    print("="*70)
    print("\n✅ Model berhasil dimuat!")
    print("   📊 Jumlah Cluster: 3 (Low Risk, Medium Risk, High Risk)")
    print("   🔢 Jumlah Features: 16")
    print("   ⚙️  Algoritma: K-Means Clustering")
    print("\n🚀 Memulai Flask Server...")
    print("\n📌 Akses Aplikasi:")
    print("   🌐 URL: http://localhost:5001")
    print("   📝 Form Input: http://localhost:5001/")
    print("   📊 Dashboard: http://localhost:5001/results")
    print("   💊 API Prediksi: POST http://localhost:5001/predict")
    print("   📈 API Analisis: GET http://localhost:5001/api/analysis")
    print("   🏥 Health Check: GET http://localhost:5001/health")
    print("\n" + "="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
