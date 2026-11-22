"""
Laboratory 03: Predictive Modeling & Customer Churn Diagnostics
Role Focus: Analytics / Decision Scientist / ML Analyst
Objective: Build, tune, and evaluate a customer churn classifier with severe class imbalance.
Covers: Train/test split, Logistic Regression vs Random Forest, ROC-AUC, PR-AUC,
optimal classification threshold tuning for business cost minimization (Cost of FP vs Cost of FN).
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, average_precision_score, confusion_matrix, classification_report

def run_lab():
    np.random.seed(42)
    n = 2000

    # Synthetic customer behavioral data
    tenure_months = np.random.exponential(18, size=n).clip(1, 72)
    monthly_spend = np.random.normal(85, 30, size=n).clip(20, 250)
    customer_service_calls = np.random.poisson(1.5, size=n)
    contract_type = np.random.choice([0, 1], size=n, p=[0.7, 0.3]) # 0: Month-to-month, 1: Annual
    late_payments = np.random.poisson(0.8, size=n)

    # Churn probability based on business intuition
    log_odds = -2.5 - 0.05 * tenure_months + 0.01 * monthly_spend + 0.5 * customer_service_calls - 1.2 * contract_type + 0.4 * late_payments
    churn_prob = 1 / (1 + np.exp(-log_odds))
    churn = (np.random.rand(n) < churn_prob).astype(int)

    df = pd.DataFrame({
        'tenure_months': tenure_months,
        'monthly_spend': monthly_spend,
        'customer_service_calls': customer_service_calls,
        'is_annual_contract': contract_type,
        'late_payments': late_payments,
        'churn': churn
    })

    print("=== DATASET SUMMARY ===")
    print(f"Total customers: {n}")
    print(f"Overall churn rate: {churn.mean()*100:.2f}%")

    X = df.drop(columns=['churn'])
    y = df['churn']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 1. Baseline Logistic Regression
    lr = LogisticRegression(class_weight='balanced', random_state=42)
    lr.fit(X_train_scaled, y_train)
    y_pred_proba_lr = lr.predict_proba(X_test_scaled)[:, 1]

    # 2. Random Forest Classifier
    rf = RandomForestClassifier(n_estimators=100, max_depth=5, class_weight='balanced', random_state=42)
    rf.fit(X_train, y_train)
    y_pred_proba_rf = rf.predict_proba(X_test)[:, 1]

    roc_lr = roc_auc_score(y_test, y_pred_proba_lr)
    pr_lr = average_precision_score(y_test, y_pred_proba_lr)

    roc_rf = roc_auc_score(y_test, y_pred_proba_rf)
    pr_rf = average_precision_score(y_test, y_pred_proba_rf)

    print("\n=== MODEL PERFORMANCE COMPARISON ===")
    print(f"Logistic Regression -> ROC-AUC: {roc_lr:.4f} | PR-AUC: {pr_lr:.4f}")
    print(f"Random Forest       -> ROC-AUC: {roc_rf:.4f} | PR-AUC: {pr_rf:.4f}")

    # 3. Decision Science: Cost-Optimized Threshold Selection
    # Business Assumptions:
    # Cost of False Negative (Customer churns unexpectedly): $500 (lost LTV)
    # Cost of False Positive (Unnecessary retention discount given): $50 (discount voucher)
    cost_fn = 500
    cost_fp = 50

    thresholds = np.linspace(0.1, 0.9, 81)
    best_thresh = 0.5
    min_cost = float('inf')

    for t in thresholds:
        preds = (y_pred_proba_rf >= t).astype(int)
        tn, fp, fn, tp = confusion_matrix(y_test, preds).ravel()
        total_cost = fp * cost_fp + fn * cost_fn
        if total_cost < min_cost:
            min_cost = total_cost
            best_thresh = t

    print(f"\n=== DECISION SCIENCE THRESHOLD OPTIMIZATION ===")
    print(f"Default 0.50 Threshold Loss: ${(confusion_matrix(y_test, (y_pred_proba_rf >= 0.5).astype(int)).ravel()[1] * cost_fp + confusion_matrix(y_test, (y_pred_proba_rf >= 0.5).astype(int)).ravel()[2] * cost_fn):,}")
    print(f"Cost-Optimal Threshold:      {best_thresh:.2f}")
    print(f"Optimized Business Loss:     ${min_cost:,}")
    print(f"Total Financial Savings:     ${(confusion_matrix(y_test, (y_pred_proba_rf >= 0.5).astype(int)).ravel()[1] * cost_fp + confusion_matrix(y_test, (y_pred_proba_rf >= 0.5).astype(int)).ravel()[2] * cost_fn) - min_cost:,}")

    assert roc_rf > 0.70, "Model ROC-AUC is too weak!"
    print("\n[SUCCESS] Laboratory 03 executed cleanly with full statistical validation.")

if __name__ == '__main__':
    run_lab()
