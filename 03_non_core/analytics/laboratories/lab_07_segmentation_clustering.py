"""
Laboratory 07: Customer Segmentation & Unsupervised Clustering
Role Focus: Analytics / Decision Scientist / Marketing Analytics
Objective: Segment customer base using RFM (Recency, Frequency, Monetary) behavioral dimensions.
Covers: Feature engineering, logarithmic scaling, K-Means clustering, Silhouette score validation, and business persona profiling.
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def run_lab():
    np.random.seed(42)
    n = 1500

    # 3 distinct latent personas
    # Persona 1: High-value VIP Champions (20%)
    n1 = 300
    r1 = np.random.exponential(10, size=n1).clip(1, 45)
    f1 = np.random.poisson(18, size=n1).clip(8, 50)
    m1 = np.random.normal(2500, 400, size=n1).clip(1200, 6000)

    # Persona 2: At-Risk Lapsed Spenders (30%)
    n2 = 450
    r2 = np.random.normal(180, 30, size=n2).clip(90, 365)
    f2 = np.random.poisson(12, size=n2).clip(4, 25)
    m2 = np.random.normal(1600, 300, size=n2).clip(800, 3500)

    # Persona 3: Low-Engagement Occasional Bargain Hunters (50%)
    n3 = 750
    r3 = np.random.uniform(30, 250, size=n3)
    f3 = np.random.poisson(2, size=n3).clip(1, 4)
    m3 = np.random.exponential(150, size=n3).clip(30, 500)

    df = pd.DataFrame({
        'recency_days': np.concatenate([r1, r2, r3]),
        'frequency_orders': np.concatenate([f1, f2, f3]),
        'monetary_spend': np.concatenate([m1, m2, m3])
    })

    print("=== RFM DISTRIBUTION OVERVIEW ===")
    print(df.describe().T[['mean', 'std', 'min', '50%', 'max']])

    # Log transformation to resolve positive skew
    df_log = np.log1p(df)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df_log)

    # K-Means Clustering (k=3)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df['cluster'] = kmeans.fit_predict(X_scaled)

    sil_score = silhouette_score(X_scaled, df['cluster'])
    print(f"\n=== CLUSTER QUALITY EVALUATION ===")
    print(f"Silhouette Score (k=3): {sil_score:.4f} (Ideal: >0.40)")

    # Segment Profiling
    profile = df.groupby('cluster').agg({
        'recency_days': 'median',
        'frequency_orders': 'median',
        'monetary_spend': 'median',
        'cluster': 'count'
    }).rename(columns={'cluster': 'customer_count'})

    profile['pct_base'] = profile['customer_count'] / len(df) * 100

    print("\n=== BUSINESS SEGMENT PERSONAS ===")
    print(profile)

    assert sil_score >= 0.35, "Clustering separation is insufficiently distinct!"
    print("\n[SUCCESS] Laboratory 07 executed cleanly with full mathematical validation.")

if __name__ == '__main__':
    run_lab()
