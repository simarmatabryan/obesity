import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import RobustScaler, LabelEncoder
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
import pickle

print('Retrain: adding BMI + RobustScaler')

# Load data
df = pd.read_csv('Obesity prediction.csv')

# Features
features_to_use = ['Gender', 'Age', 'Height', 'Weight', 'family_history', 'FAVC', 
                   'FCVC', 'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 
                   'CALC', 'MTRANS']
categorical_features = ['Gender', 'family_history', 'FAVC', 'CAEC', 'SMOKE', 
                        'SCC', 'CALC', 'MTRANS']

# Compute BMI (Weight in kg, Height in meters assumed)
df['BMI'] = df['Weight'] / (df['Height'] ** 2)

# Add BMI to features
features = features_to_use + ['BMI']

# Encode categorical features (fresh encoders)
label_encoders = {}
for f in categorical_features:
    le = LabelEncoder()
    df[f] = le.fit_transform(df[f])
    label_encoders[f] = le

# Prepare X
X = df[features]

# Scale with RobustScaler
scaler = RobustScaler()
X_scaled = scaler.fit_transform(X)

# Train KMeans (same hyperparams)
kmeans = KMeans(n_clusters=3, init='k-means++', max_iter=1000, n_init=100, random_state=42)
kmeans.fit(X_scaled)
labels = kmeans.labels_

# Metrics
sil = silhouette_score(X_scaled, labels)
db = davies_bouldin_score(X_scaled, labels)
cal = calinski_harabasz_score(X_scaled, labels)

acc_sil = ((sil + 1) / 2) * 100
acc_db = max(0, (1 - db / 2) * 100)
acc_cal = min(100, (cal / 150) * 100)
overall = acc_sil * 0.5 + acc_db * 0.3 + acc_cal * 0.2

print('\nMetrics (BMI + RobustScaler):')
print(f'  silhouette = {sil:.4f}')
print(f'  davies_bouldin = {db:.4f}')
print(f'  calinski_harabasz = {cal:.2f}')
print(f'  acc_sil = {acc_sil:.2f}%, acc_db = {acc_db:.2f}%, acc_cal = {acc_cal:.2f}%')
print(f'  overall_accuracy = {overall:.2f}%')

# Map clusters by mean BMI (High Risk = highest mean BMI)
cluster_ids = np.unique(labels)
cluster_bmi_means = {int(cid): float(df.loc[labels == cid, 'BMI'].mean()) for cid in cluster_ids}
high = max(cluster_bmi_means, key=cluster_bmi_means.get)
low = min(cluster_bmi_means, key=cluster_bmi_means.get)
medium = [c for c in cluster_ids if c not in (high, low)][0]
risk_mapping = {int(high): 'High Risk', int(medium): 'Medium Risk', int(low): 'Low Risk'}

print('\nCluster counts and BMI means:')
for cid in cluster_ids:
    cnt = int((labels == cid).sum())
    mean_bmi = float(df.loc[labels == cid, 'BMI'].mean())
    mean_w = float(df.loc[labels == cid, 'Weight'].mean())
    print(f'  Cluster {cid}: count={cnt}, mean_BMI={mean_bmi:.2f}, mean_Weight={mean_w:.2f}')

print('\nRisk mapping:', risk_mapping)

# Save model
model_data = {
    'kmeans': kmeans,
    'scaler': scaler,
    'label_encoders': label_encoders,
    'features': features,
    'categorical_features': categorical_features,
    'risk_mapping': risk_mapping
}
with open('kmeans_model_bmi_robust.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print('\nSaved retrained model to kmeans_model_bmi_robust.pkl')
