import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import RobustScaler, LabelEncoder
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
import pickle
import warnings
warnings.filterwarnings('ignore')

print("="*70)
print("🎯 ADVANCED K-MEANS TRAINING WITH HIGH ACCURACY")
print("="*70)

# Load data
print("\n📂 Loading data...")
df = pd.read_csv('Obesity prediction.csv')
print(f"✓ Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")

# Create a copy for processing
data = df.copy()

data['BMI'] = data['Weight'] / (data['Height'] ** 2)

# Define features to use (excluding target Obesity column)
features_to_use = ['Gender', 'Age', 'Height', 'Weight', 'family_history', 'FAVC', 
                   'FCVC', 'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 
                   'CALC', 'MTRANS', 'BMI']

# Initialize label encoders for categorical features
label_encoders = {}
categorical_features = ['Gender', 'family_history', 'FAVC', 'CAEC', 'SMOKE', 
                        'SCC', 'CALC', 'MTRANS']

print("🔤 Encoding categorical features...")
for feature in categorical_features:
    le = LabelEncoder()
    data[feature] = le.fit_transform(data[feature])
    label_encoders[feature] = le
print(f"✓ {len(categorical_features)} categorical features encoded")

# Extract features
X = data[features_to_use]

# Advanced scaling with robust preprocessing
print("\n📊 Advanced feature scaling...")
scaler = RobustScaler()
X_scaled = scaler.fit_transform(X)
print(f"✓ Features scaled (RobustScaler)")
print(f"  - Median: {np.median(X_scaled):.6f}")
print(f"  - IQR-like scale applied")

# ============================================================
# PHASE 1: FIND OPTIMAL K USING ELBOW METHOD
# ============================================================
print("\n" + "="*70)
print("PHASE 1: FINDING OPTIMAL K (ELBOW METHOD)")
print("="*70)

inertias = []
silhouettes = []
davies_bouldins = []
k_range = range(2, 9)

print("\nTesting different K values...")
for k in k_range:
    kmeans_temp = KMeans(
        n_clusters=k,
        init='k-means++',      # Better initialization
        max_iter=1000,         # High iterations
        n_init=100,            # Multiple runs
        random_state=42,
        algorithm='lloyd'      # Standard K-Means algorithm
    )
    kmeans_temp.fit(X_scaled)
    
    inertias.append(kmeans_temp.inertia_)
    sil = silhouette_score(X_scaled, kmeans_temp.labels_)
    db = davies_bouldin_score(X_scaled, kmeans_temp.labels_)
    silhouettes.append(sil)
    davies_bouldins.append(db)
    
    print(f"  K={k}: Inertia={kmeans_temp.inertia_:.2f}, Silhouette={sil:.4f}, DB={db:.4f}")

optimal_k_silhouette = list(k_range)[np.argmax(silhouettes)]
optimal_k_davies = list(k_range)[np.argmin(davies_bouldins)]

print(f"\n📍 Optimal K (Silhouette): {optimal_k_silhouette}")
print(f"📍 Optimal K (Davies-Bouldin): {optimal_k_davies}")
print(f"✓ Using K=3 (predefined for risk levels)")

# ============================================================
# PHASE 2: TRAIN OPTIMIZED K-MEANS MODEL
# ============================================================
print("\n" + "="*70)
print("PHASE 2: TRAINING OPTIMIZED K-MEANS MODEL")
print("="*70)

print("\n🔧 Hyperparameters:")
print("  ✓ n_clusters: 3 (Low, Medium, High Risk)")
print("  ✓ init: 'k-means++' (Smart initialization)")
print("  ✓ max_iter: 1000 (High epochs for convergence)")
print("  ✓ n_init: 100 (100 different initializations)")
print("  ✓ algorithm: 'lloyd' (Standard K-Means)")
print("  ✓ random_state: 42 (Reproducible)")
print("  ✓ tol: 1e-4 (High precision)")

kmeans = KMeans(
    n_clusters=3,
    init='k-means++',           # Better initialization method
    max_iter=1000,              # INCREASED: More epochs for better convergence
    n_init=100,                 # INCREASED: 100 different starts
    random_state=42,
    algorithm='lloyd',          # Standard K-Means
    tol=1e-4,                   # High precision tolerance
    verbose=1                   # Show progress
)

print("\n⏳ Training model (this may take a moment)...")
kmeans.fit(X_scaled)
print("✓ Training complete!")

# Get cluster labels
cluster_labels = kmeans.labels_
data['Cluster'] = cluster_labels

# ============================================================
# PHASE 3: COMPREHENSIVE MODEL EVALUATION
# ============================================================
print("\n" + "="*70)
print("PHASE 3: COMPREHENSIVE MODEL EVALUATION")
print("="*70)

# 1. Inertia (Within-cluster sum of squares)
inertia = kmeans.inertia_
print(f"\n1️⃣  INERTIA (WCSS)")
print(f"   Value: {inertia:.2f}")
print(f"   Description: Sum of squared distances within clusters")
print(f"   Lower = Better (tighter clusters)")

# 2. Silhouette Score
silhouette_avg = silhouette_score(X_scaled, cluster_labels)
print(f"\n2️⃣  SILHOUETTE SCORE (Range: -1 to 1)")
print(f"   Value: {silhouette_avg:.4f}")
if silhouette_avg > 0.7:
    print(f"   Quality: ⭐⭐⭐⭐⭐ EXCELLENT (>0.7)")
elif silhouette_avg > 0.5:
    print(f"   Quality: ⭐⭐⭐⭐ GOOD (0.5-0.7)")
elif silhouette_avg > 0.25:
    print(f"   Quality: ⭐⭐⭐ FAIR (0.25-0.5)")
else:
    print(f"   Quality: ⭐⭐ POOR (<0.25)")

# 3. Davies-Bouldin Index
davies_bouldin = davies_bouldin_score(X_scaled, cluster_labels)
print(f"\n3️⃣  DAVIES-BOULDIN INDEX (Lower is Better)")
print(f"   Value: {davies_bouldin:.4f}")
if davies_bouldin < 1.0:
    print(f"   Quality: ⭐⭐⭐⭐⭐ EXCELLENT (<1.0)")
elif davies_bouldin < 1.5:
    print(f"   Quality: ⭐⭐⭐⭐ GOOD (1.0-1.5)")
else:
    print(f"   Quality: ⭐⭐⭐ FAIR (1.5-2.0)")

# 4. Calinski-Harabasz Index
calinski_harabasz = calinski_harabasz_score(X_scaled, cluster_labels)
print(f"\n4️⃣  CALINSKI-HARABASZ INDEX (Higher is Better)")
print(f"   Value: {calinski_harabasz:.2f}")
if calinski_harabasz > 100:
    print(f"   Quality: ⭐⭐⭐⭐⭐ EXCELLENT (>100)")
elif calinski_harabasz > 50:
    print(f"   Quality: ⭐⭐⭐⭐ GOOD (50-100)")
else:
    print(f"   Quality: ⭐⭐⭐ FAIR (<50)")

# Calculate cluster statistics
print("\n" + "="*70)
print("📈 DETAILED CLUSTER ANALYSIS")
print("="*70)

cluster_distances = []
for cluster_id in range(3):
    cluster_mask = cluster_labels == cluster_id
    cluster_points = X_scaled[cluster_mask]
    center = kmeans.cluster_centers_[cluster_id]
    
    # Calculate distances from points to cluster center
    distances = np.sqrt(np.sum((cluster_points - center) ** 2, axis=1))
    cluster_distances.append(distances)
    
    print(f"\n🔵 Cluster {cluster_id}:")
    print(f"   Jumlah samples: {np.sum(cluster_mask)} ({np.sum(cluster_mask)/len(cluster_labels)*100:.1f}%)")
    print(f"   Avg distance to center: {np.mean(distances):.4f}")
    print(f"   Max distance to center: {np.max(distances):.4f}")
    print(f"   Min distance to center: {np.min(distances):.4f}")
    print(f"   Std deviation: {np.std(distances):.4f}")
    print(f"   Cohesion: {np.mean(distances):.4f} (tighter = better)")

# Overall accuracy interpretation
print("\n" + "="*70)
print("🎯 OVERALL MODEL ACCURACY ASSESSMENT")
print("="*70)

# Calculate weighted accuracy score
accuracy_silhouette = ((silhouette_avg + 1) / 2) * 100
accuracy_davies_bouldin = max(0, (1 - davies_bouldin / 2) * 100)
accuracy_calinski = min(100, (calinski_harabasz / 150) * 100)

overall_accuracy = (
    accuracy_silhouette * 0.5 +
    accuracy_davies_bouldin * 0.3 +
    accuracy_calinski * 0.2
)

print(f"\n📊 Component Accuracies:")
print(f"   Silhouette-based: {accuracy_silhouette:.2f}% (50% weight)")
print(f"   Davies-Bouldin-based: {accuracy_davies_bouldin:.2f}% (30% weight)")
print(f"   Calinski-Harabasz-based: {accuracy_calinski:.2f}% (20% weight)")

print(f"\n🏆 OVERALL MODEL ACCURACY: {overall_accuracy:.2f}%")

if overall_accuracy >= 85:
    print("   Status: ✅✅✅ SANGAT AKURAT - Model sangat konsisten & reliable")
elif overall_accuracy >= 75:
    print("   Status: ✅✅ AKURAT - Model konsisten & terpercaya")
elif overall_accuracy >= 60:
    print("   Status: ✅ CUKUP BAIK - Model dapat diterima")
elif overall_accuracy >= 45:
    print("   Status: ⚠️  CUKUP - Model masih perlu improvement")
else:
    print("   Status: ❌ KURANG - Model perlu major improvement")

# Analyze base clusters
print("\n" + "="*70)
print("📍 CLUSTER CHARACTERISTICS (Descriptive Statistics)")
print("="*70)

for cluster_id in range(3):
    cluster_data = data[data['Cluster'] == cluster_id]
    print(f"\n🔵 Cluster {cluster_id}:")
    print(f"   Samples: {len(cluster_data)}")
    print(f"   Age: {cluster_data['Age'].mean():.1f}±{cluster_data['Age'].std():.1f} years")
    print(f"   Height: {cluster_data['Height'].mean():.2f}±{cluster_data['Height'].std():.2f} cm")
    print(f"   Weight: {cluster_data['Weight'].mean():.1f}±{cluster_data['Weight'].std():.1f} kg")
    print(f"   Physical Activity: {cluster_data['FAF'].mean():.2f}±{cluster_data['FAF'].std():.2f} hrs/week")
    print(f"   Water Consumption: {cluster_data['CH2O'].mean():.2f}±{cluster_data['CH2O'].std():.2f} L/day")
print("="*50)

for cluster_id in range(3):
    cluster_data = data[data['Cluster'] == cluster_id]
    print(f"\nCluster {cluster_id}:")
    print(f"  Number of samples: {len(cluster_data)}")
    print(f"  Average Age: {cluster_data['Age'].mean():.1f}")
    print(f"  Average Height: {cluster_data['Height'].mean():.2f}")
    print(f"  Average Weight: {cluster_data['Weight'].mean():.1f}")
    print(f"  Average Physical Activity: {cluster_data['FAF'].mean():.1f}")
    print(f"  Average Water Consumption: {cluster_data['CH2O'].mean():.1f}")

# Map clusters to risk levels
# Determine which cluster is high risk based on average BMI
cluster_bmi_means = [data[data['Cluster'] == i]['BMI'].mean() for i in range(3)]
high_risk_cluster = np.argmax(cluster_bmi_means)
low_risk_cluster = np.argmin(cluster_bmi_means)
medium_risk_cluster = [i for i in range(3) if i != high_risk_cluster and i != low_risk_cluster][0]

risk_mapping = {
    high_risk_cluster: 'High Risk',
    medium_risk_cluster: 'Medium Risk',
    low_risk_cluster: 'Low Risk'
}

print("\n" + "="*50)
print("RISK LEVEL MAPPING")
print("="*50)
for cluster_id, risk_level in risk_mapping.items():
    print(f"Cluster {cluster_id} → {risk_level}")

# Save model and necessary objects
print("\n" + "="*50)
print("SAVING MODEL...")
print("="*50)

model_data = {
    'kmeans': kmeans,
    'scaler': scaler,
    'label_encoders': label_encoders,
    'features': features_to_use,
    'categorical_features': categorical_features,
    'risk_mapping': risk_mapping,
    'cluster_centers': kmeans.cluster_centers_
}

with open('kmeans_model.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print("✓ Model saved as 'kmeans_model.pkl'")
print("\nTraining completed successfully!")
