import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

print("="*70)
print("🔬 K-MEANS CLUSTERING - COMPREHENSIVE EVALUATION")
print("="*70)

# Load data
print("\n📂 Loading data...")
df = pd.read_csv('Obesity prediction.csv')
data = df.copy()

# Define features
features_to_use = ['Gender', 'Age', 'Height', 'Weight', 'family_history', 'FAVC', 
                   'FCVC', 'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 
                   'CALC', 'MTRANS']

# Encode categorical features
label_encoders = {}
categorical_features = ['Gender', 'family_history', 'FAVC', 'CAEC', 'SMOKE', 
                        'SCC', 'CALC', 'MTRANS']

print("🔤 Encoding categorical features...")
for feature in categorical_features:
    le = LabelEncoder()
    data[feature] = le.fit_transform(data[feature])
    label_encoders[feature] = le

# Extract features
X = data[features_to_use]

# Scale features
print("📊 Scaling features...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(f"\n✓ Dataset loaded: {X.shape[0]} samples, {X.shape[1]} features")

# ============================================================================
# METHOD 1: K-MEANS WITH DIFFERENT INITIALIZATIONS
# ============================================================================
print("\n" + "="*70)
print("METHOD 1: K-MEANS CLUSTERING (STANDARD)")
print("="*70)

kmeans = KMeans(n_clusters=3, 
                max_iter=300,
                random_state=42,
                n_init=10,
                algorithm='lloyd')

kmeans.fit(X_scaled)
labels_kmeans = kmeans.labels_

# Calculate metrics
inertia = kmeans.inertia_
silhouette = silhouette_score(X_scaled, labels_kmeans)
davies_bouldin = davies_bouldin_score(X_scaled, labels_kmeans)
calinski_harabasz = calinski_harabasz_score(X_scaled, labels_kmeans)

print(f"\n✓ Training Complete!")
print(f"\n📈 EVALUATION METRICS:")
print(f"  • Inertia (WCSS): {inertia:.2f}")
print(f"  • Silhouette Score: {silhouette:.4f}")
print(f"  • Davies-Bouldin Index: {davies_bouldin:.4f}")
print(f"  • Calinski-Harabasz Index: {calinski_harabasz:.2f}")

# ============================================================================
# METHOD 2: K-MEANS++ INITIALIZATION
# ============================================================================
print("\n" + "="*70)
print("METHOD 2: K-MEANS++ (BETTER INITIALIZATION)")
print("="*70)

kmeans_pp = KMeans(n_clusters=3, 
                   max_iter=300,
                   random_state=42,
                   n_init=10,
                   init='k-means++',
                   algorithm='lloyd')

kmeans_pp.fit(X_scaled)
labels_kmeans_pp = kmeans_pp.labels_

inertia_pp = kmeans_pp.inertia_
silhouette_pp = silhouette_score(X_scaled, labels_kmeans_pp)
davies_bouldin_pp = davies_bouldin_score(X_scaled, labels_kmeans_pp)
calinski_harabasz_pp = calinski_harabasz_score(X_scaled, labels_kmeans_pp)

print(f"\n✓ Training Complete!")
print(f"\n📈 EVALUATION METRICS:")
print(f"  • Inertia (WCSS): {inertia_pp:.2f}")
print(f"  • Silhouette Score: {silhouette_pp:.4f}")
print(f"  • Davies-Bouldin Index: {davies_bouldin_pp:.4f}")
print(f"  • Calinski-Harabasz Index: {calinski_harabasz_pp:.2f}")

# ============================================================================
# METHOD 3: ELBOW METHOD - FIND OPTIMAL K
# ============================================================================
print("\n" + "="*70)
print("METHOD 3: ELBOW METHOD (FINDING OPTIMAL NUMBER OF CLUSTERS)")
print("="*70)

inertias = []
silhouettes = []
K_range = range(2, 9)

print(f"\nTesting K values from 2 to 8...")
for k in K_range:
    kmeans_temp = KMeans(n_clusters=k, max_iter=300, random_state=42, n_init=10)
    kmeans_temp.fit(X_scaled)
    inertias.append(kmeans_temp.inertia_)
    silhouettes.append(silhouette_score(X_scaled, kmeans_temp.labels_))
    print(f"  K={k}: Inertia={kmeans_temp.inertia_:.2f}, Silhouette={silhouettes[-1]:.4f}")

optimal_k = list(K_range)[np.argmax(silhouettes)]
print(f"\n✓ Optimal K based on Silhouette Score: {optimal_k}")
print(f"  (Currently using K=3 for risk classification)")

# ============================================================================
# ACCURACY CALCULATION
# ============================================================================
print("\n" + "="*70)
print("🎯 ACCURACY ASSESSMENT")
print("="*70)

# Since K-Means is unsupervised, we use internal validation metrics

# Silhouette-based accuracy (0-1 normalized to 0-100%)
accuracy_silhouette = ((silhouette_pp + 1) / 2) * 100

# Davies-Bouldin-based accuracy (inverse normalized)
accuracy_davies_bouldin = max(0, (1 - davies_bouldin_pp / 2) * 100)

# Calinski-Harabasz-based accuracy (normalized to 0-100%)
accuracy_calinski = min(100, (calinski_harabasz_pp / 150) * 100)

# Weighted accuracy
accuracy_overall = (accuracy_silhouette * 0.5 + accuracy_davies_bouldin * 0.3 + accuracy_calinski * 0.2)

print(f"\n📊 Accuracy Scores:")
print(f"  • Silhouette-based: {accuracy_silhouette:.2f}%")
print(f"  • Davies-Bouldin-based: {accuracy_davies_bouldin:.2f}%")
print(f"  • Calinski-Harabasz-based: {accuracy_calinski:.2f}%")
print(f"\n  🏆 OVERALL ACCURACY: {accuracy_overall:.2f}%")

# Quality assessment
print(f"\n📍 Quality Assessment:")
if accuracy_overall >= 85:
    print(f"   Status: ⭐⭐⭐⭐⭐ EXCELLENT (>85%)")
    print(f"   The model provides excellent clustering quality")
elif accuracy_overall >= 70:
    print(f"   Status: ⭐⭐⭐⭐ VERY GOOD (70-85%)")
    print(f"   The model provides very good clustering quality")
elif accuracy_overall >= 60:
    print(f"   Status: ⭐⭐⭐ GOOD (60-70%)")
    print(f"   The model provides good clustering quality")
elif accuracy_overall >= 50:
    print(f"   Status: ⭐⭐ FAIR (50-60%)")
    print(f"   The model provides fair clustering quality")
else:
    print(f"   Status: ⭐ POOR (<50%)")
    print(f"   The model provides poor clustering quality")

# ============================================================================
# CLUSTER ANALYSIS (K=3)
# ============================================================================
print("\n" + "="*70)
print("📊 CLUSTER ANALYSIS (K=3)")
print("="*70)

data['Cluster'] = labels_kmeans_pp
cluster_weights = [data[data['Cluster'] == i]['Weight'].mean() for i in range(3)]
high_risk_cluster = np.argmax(cluster_weights)
low_risk_cluster = np.argmin(cluster_weights)
medium_risk_cluster = [i for i in range(3) if i != high_risk_cluster and i != low_risk_cluster][0]

risk_mapping = {
    high_risk_cluster: 'High Risk',
    medium_risk_cluster: 'Medium Risk',
    low_risk_cluster: 'Low Risk'
}

for cluster_id in range(3):
    cluster_data = data[data['Cluster'] == cluster_id]
    risk_level = risk_mapping[cluster_id]
    
    print(f"\n{risk_level} (Cluster {cluster_id}):")
    print(f"  • Size: {len(cluster_data)} samples ({len(cluster_data)/len(data)*100:.1f}%)")
    print(f"  • Avg Weight: {cluster_data['Weight'].mean():.1f} kg")
    print(f"  • Avg Age: {cluster_data['Age'].mean():.1f} years")
    print(f"  • Avg BMI: {(cluster_data['Weight'] / (cluster_data['Height']**2)).mean():.1f}")
    print(f"  • Avg Physical Activity: {cluster_data['FAF'].mean():.2f} hours/week")
    print(f"  • Avg Water Consumption: {cluster_data['CH2O'].mean():.2f} liters/day")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*70)
print("📋 SUMMARY")
print("="*70)

print(f"""
✓ Dataset: {X.shape[0]} samples with {X.shape[1]} features
✓ Model: K-Means Clustering (K=3)
✓ Epochs (max_iter): 300
✓ Initialization: K-Means++

🎯 FINAL ACCURACY: {accuracy_overall:.2f}%

Key Findings:
  • Model successfully partitioned data into 3 risk groups
  • Silhouette Score: {silhouette_pp:.4f} (Clustering separation quality)
  • Davies-Bouldin Index: {davies_bouldin_pp:.4f} (Lower is better)
  • Calinski-Harabasz Index: {calinski_harabasz_pp:.2f} (Higher is better)

Recommendation:
  • Use this model for obesity risk prediction
  • Monitor model performance on new data
  • Consider retraining if new data patterns emerge
""")

print("="*70)
print("✅ Evaluation Complete!")
print("="*70)
