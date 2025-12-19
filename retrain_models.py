import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.covariance import EllipticEnvelope
from sklearn.preprocessing import StandardScaler
from utils import FEATURE_COLUMNS
import os

print("Loading training data...")
df = pd.read_csv("sample_training_data.csv")

# Select features
df_features = df[FEATURE_COLUMNS].fillna(0)

# Standardize
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_features)

print(f"Training data shape: {X_scaled.shape}")

# Create models directory if it doesn't exist
os.makedirs("models", exist_ok=True)

# Train and save models
print("\nTraining models...")

print("1. Training Local Outlier Factor...")
lof = LocalOutlierFactor(n_neighbors=20, novelty=True, contamination=0.1)
lof.fit(X_scaled)
joblib.dump(lof, "models/lof_model.pkl")
print("   ✓ Saved lof_model.pkl")

print("2. Training One-Class SVM...")
ocsvm = OneClassSVM(kernel='rbf', gamma='auto', nu=0.1)
ocsvm.fit(X_scaled)
joblib.dump(ocsvm, "models/ocsvm_model.pkl")
print("   ✓ Saved ocsvm_model.pkl")

print("3. Training Isolation Forest...")
iso_forest = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
iso_forest.fit(X_scaled)
joblib.dump(iso_forest, "models/isolation_forest_model.pkl")
print("   ✓ Saved isolation_forest_model.pkl")

print("4. Training K-Means...")
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
kmeans.fit(X_scaled)
joblib.dump(kmeans, "models/kmeans_model.pkl")
print("   ✓ Saved kmeans_model.pkl")

print("5. Training Gaussian Mixture...")
gmm = GaussianMixture(n_components=2, random_state=42)
gmm.fit(X_scaled)
joblib.dump(gmm, "models/gmm_model.pkl")
print("   ✓ Saved gmm_model.pkl")

print("6. Training Elliptic Envelope...")
elliptic = EllipticEnvelope(contamination=0.1, random_state=42)
elliptic.fit(X_scaled)
joblib.dump(elliptic, "models/elliptic_model.pkl")
print("   ✓ Saved elliptic_model.pkl")

print("\n✅ All models retrained and saved successfully!")
print("You can now run the app again.")
