#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IOM105 - 波士顿房价预测分析
课程作业：线性回归建模
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 60)
print("Step 1: Import Libraries")
print("=" * 60)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.preprocessing import StandardScaler

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

import warnings
warnings.filterwarnings('ignore')

print(f"[OK] Pandas version: {pd.__version__}")
print(f"[OK] NumPy version: {np.__version__}")
print(f"[OK] Scikit-learn version: {__import__('sklearn').__version__}")
print("[OK] All libraries imported successfully!\n")

print("=" * 60)
print("Step 2: Create Output Directories")
print("=" * 60)

output_dirs = ['figures', 'results']
for dir_name in output_dirs:
    os.makedirs(dir_name, exist_ok=True)
    print(f"[OK] Created directory: {dir_name}")
print()

print("=" * 60)
print("Step 3: Load Data")
print("=" * 60)

data_path = 'e:\\works\\p1\\data\\boston_housing.csv'
df = pd.read_csv(data_path)

if 'NX' in df.columns:
    df.rename(columns={'NX': 'NOX'}, inplace=True)

print(f"[OK] Data path: {data_path}")
print(f"[OK] Dataset shape: {df.shape[0]} rows x {df.shape[1]} columns")
print(f"[OK] Number of samples: {df.shape[0]}")
print(f"[OK] Number of features: {df.shape[1] - 1} features + 1 target variable")
print()

print("=" * 60)
print("Step 4: Dataset Variable Description")
print("=" * 60)

variable_descriptions = {
    'CRIM': 'Per capita crime rate by town',
    'ZN': 'Proportion of residential land zoned for lots over 25,000 sq.ft.',
    'INDUS': 'Proportion of non-retail business acres per town',
    'CHAS': 'Charles River dummy variable (1 if tract bounds river; 0 otherwise)',
    'NOX': 'Nitric oxides concentration (parts per 10 million)',
    'RM': 'Average number of rooms per dwelling',
    'AGE': 'Proportion of owner-occupied units built prior to 1940',
    'DIS': 'Weighted distances to five Boston employment centres',
    'RAD': 'Index of accessibility to radial highways',
    'TAX': 'Full-value property-tax rate per $10,000',
    'PTRATIO': 'Pupil-teacher ratio by town',
    'B': '1000(Bk - 0.63)^2 where Bk is the proportion of blacks by town',
    'LSTAT': 'Percentage of lower status of the population',
    'MEDV': 'Median value of owner-occupied homes in $1000s - Target Variable'
}

for var, desc in variable_descriptions.items():
    print(f"  {var:8s}: {desc}")
print()

print("=" * 60)
print("Step 5: Exploratory Data Analysis")
print("=" * 60)

print("First 5 rows:")
print(df.head().to_string())
print("\n")

print("Statistical Summary:")
print(df.describe().round(2).to_string())
print("\n")

print("Data Types:")
print(df.dtypes.to_string())
print("\n")

missing = df.isnull().sum()
print("Missing Values:")
print(missing.to_string())
print(f"\n[OK] Total missing values: {missing.sum()}")
print()

print("=" * 60)
print("Step 6: Data Visualization")
print("=" * 60)

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['MEDV'], bins=30, edgecolor='black', alpha=0.7, color='steelblue')
ax.set_xlabel('House Price (MEDV) - $1000', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.set_title('Figure 1: Boston House Price Distribution', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('figures/figure1_price_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 1: Price Distribution saved")

correlation_matrix = df.corr()
plt.figure(figsize=(12, 10))
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm',
            center=0, linewidths=0.5, square=True)
plt.title('Figure 2: Feature Correlation Heatmap', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('figures/figure2_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 2: Correlation Heatmap saved")

correlations_with_medv = correlation_matrix['MEDV'].sort_values(ascending=False)
top_features = correlations_with_medv[1:6]

fig, ax = plt.subplots(figsize=(10, 6))
colors = ['green' if x > 0 else 'red' for x in top_features.values]
bars = ax.barh(top_features.index, top_features.values, color=colors, alpha=0.7)
ax.set_xlabel('Correlation Coefficient', fontsize=12)
ax.set_title('Figure 3: Top 5 Features Correlated with Price', fontsize=14, fontweight='bold')
ax.axvline(x=0, color='black', linewidth=0.5)
ax.grid(True, axis='x', alpha=0.3)

for i, (feature, corr) in enumerate(zip(top_features.index, top_features.values)):
    ax.text(corr + 0.02, i, f'{corr:.3f}', va='center', fontsize=10)

plt.tight_layout()
plt.savefig('figures/figure3_top_correlations.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 3: Top Correlations saved")

print()

print("=" * 60)
print("Step 7: Data Preprocessing")
print("=" * 60)

X = df.drop('MEDV', axis=1)
y = df['MEDV']

print(f"[OK] Feature matrix shape: {X.shape}")
print(f"[OK] Target variable shape: {y.shape}")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"[OK] Training set size: {X_train.shape[0]} samples")
print(f"[OK] Test set size: {X_test.shape[0]} samples")

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("[OK] Feature scaling completed!")
print()

print("=" * 60)
print("Step 8: Linear Regression Modeling")
print("=" * 60)

lr_model = LinearRegression()
lr_model.fit(X_train_scaled, y_train)
print("[OK] Model training completed!")

coefficients = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': lr_model.coef_
}).sort_values('Coefficient', ascending=False)

print("\nModel Coefficients (sorted by importance):")
print(coefficients.to_string(index=False))
print(f"\n[OK] Intercept: {lr_model.intercept_:.4f}")

y_train_pred = lr_model.predict(X_train_scaled)
y_test_pred = lr_model.predict(X_test_scaled)
print("[OK] Predictions completed!")
print()

print("=" * 60)
print("Step 9: Model Evaluation")
print("=" * 60)

train_mse = mean_squared_error(y_train, y_train_pred)
train_rmse = np.sqrt(train_mse)
train_mae = mean_absolute_error(y_train, y_train_pred)
train_r2 = r2_score(y_train, y_train_pred)

test_mse = mean_squared_error(y_test, y_test_pred)
test_rmse = np.sqrt(test_mse)
test_mae = mean_absolute_error(y_test, y_test_pred)
test_r2 = r2_score(y_test, y_test_pred)

metrics_df = pd.DataFrame({
    'Metric': ['Mean Squared Error (MSE)', 'Root Mean Squared Error (RMSE)', 
               'Mean Absolute Error (MAE)', 'R-squared (R²)'],
    'Train': [train_mse, train_rmse, train_mae, train_r2],
    'Test': [test_mse, test_rmse, test_mae, test_r2]
})

print("Model Evaluation Results:")
print(metrics_df.to_string(index=False))
print()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

ax1 = axes[0]
x = np.arange(2)
width = 0.35
bars1 = ax1.bar(x - width/2, [train_r2, test_r2], width, label='R²', color='steelblue', alpha=0.8)
ax1.set_ylabel('R² Score')
ax1.set_title('Figure 4a: R² Score Comparison', fontsize=12, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(['Train', 'Test'])
ax1.legend()
ax1.set_ylim(0, 1)
for bar in bars1:
    height = bar.get_height()
    ax1.annotate(f'{height:.3f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

ax2 = axes[1]
bars2 = ax2.bar(x - width/2, [train_rmse, test_rmse], width, label='RMSE', color='coral', alpha=0.8)
ax2.set_ylabel('RMSE ($1000)')
ax2.set_title('Figure 4b: RMSE Comparison', fontsize=12, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(['Train', 'Test'])
ax2.legend()
for bar in bars2:
    height = bar.get_height()
    ax2.annotate(f'{height:.3f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

plt.tight_layout()
plt.savefig('figures/figure4_model_metrics.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 4: Model Metrics saved")

fig, ax = plt.subplots(figsize=(10, 8))
ax.scatter(y_test, y_test_pred, alpha=0.6, edgecolors='black', linewidth=0.5, c='steelblue')
ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2, label='Ideal Prediction')
ax.set_xlabel('Actual Price ($1000)', fontsize=12)
ax.set_ylabel('Predicted Price ($1000)', fontsize=12)
ax.set_title('Figure 5: Predicted vs Actual Prices', fontsize=14, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3)
ax.text(0.05, 0.95, f'Test R² = {test_r2:.4f}', transform=ax.transAxes,
        fontsize=12, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('figures/figure5_predicted_vs_actual.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 5: Predicted vs Actual saved")

residuals = y_test - y_test_pred
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

ax1 = axes[0]
ax1.hist(residuals, bins=30, edgecolor='black', alpha=0.7, color='steelblue')
ax1.axvline(x=0, color='red', linestyle='--', linewidth=2)
ax1.set_xlabel('Residuals (Actual - Predicted)', fontsize=12)
ax1.set_ylabel('Frequency', fontsize=12)
ax1.set_title('Figure 6a: Residual Distribution', fontsize=12, fontweight='bold')

ax2 = axes[1]
ax2.scatter(y_test_pred, residuals, alpha=0.6, edgecolors='black', linewidth=0.5, c='coral')
ax2.axhline(y=0, color='red', linestyle='--', linewidth=2)
ax2.set_xlabel('Predicted Price ($1000)', fontsize=12)
ax2.set_ylabel('Residuals', fontsize=12)
ax2.set_title('Figure 6b: Residuals vs Predicted Values', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figures/figure6_residual_analysis.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 6: Residual Analysis saved")

fig, ax = plt.subplots(figsize=(12, 8))
colors = ['green' if c > 0 else 'red' for c in coefficients['Coefficient'].values]
bars = ax.barh(coefficients['Feature'], coefficients['Coefficient'], color=colors, alpha=0.7)
ax.axvline(x=0, color='black', linewidth=1)
ax.set_xlabel('Regression Coefficient', fontsize=12)
ax.set_ylabel('Feature', fontsize=12)
ax.set_title('Figure 7: Linear Regression Feature Coefficients', fontsize=14, fontweight='bold')
ax.grid(True, axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('figures/figure7_feature_importance.png', dpi=300, bbox_inches='tight')
print("[OK] Figure 7: Feature Importance saved")
print()

print("=" * 60)
print("Step 10: Save Results")
print("=" * 60)

metrics_df.to_csv('results/model_evaluation_metrics.csv', index=False)
print("[OK] Model evaluation metrics saved to results/model_evaluation_metrics.csv")

coefficients.to_csv('results/feature_coefficients.csv', index=False)
print("[OK] Feature coefficients saved to results/feature_coefficients.csv")

predictions_df = pd.DataFrame({
    'Actual': y_test.values,
    'Predicted': y_test_pred,
    'Residual': residuals
})
predictions_df.to_csv('results/predictions.csv', index=False)
print("[OK] Predictions saved to results/predictions.csv")
print()

print("=" * 70)
print("Step 11: Business Insights and Conclusion")
print("=" * 70)

print("\n1. Model Performance:")
print(f"   - Test R² = {test_r2:.4f}")
print(f"   - Test RMSE = {test_rmse:.4f} thousand dollars")
print(f"   - This means the model explains approximately {test_r2*100:.1f}% of price variation")

print("\n2. Key Factors Affecting House Prices:")
top3 = coefficients.head(3)
bottom3 = coefficients.tail(3)
for idx, row in top3.iterrows():
    direction = "positive" if row['Coefficient'] > 0 else "negative"
    print(f"   + {row['Feature']}: {direction} impact (coefficient={row['Coefficient']:.4f})")
for idx, row in bottom3.iterrows():
    direction = "positive" if row['Coefficient'] > 0 else "negative"
    print(f"   - {row['Feature']}: {direction} impact (coefficient={row['Coefficient']:.4f})")

print("\n3. Business Insights:")
print("   - RM (number of rooms) has a significant positive impact: More rooms mean higher prices")
print("   - LSTAT (lower status population) has a significant negative impact")
print("   - DIS (distance to employment centers) has positive impact: May relate to suburban premium")
print("   - CRIM (crime rate) has negative impact: Higher crime rates correlate with lower prices")

print("\n4. Model Limitations:")
print(f"   - R² indicates about {(1-test_r2)*100:.1f}% of price variation remains unexplained")
print("   - Linear model may not capture non-linear relationships")
print("   - Dataset is relatively old and may not reflect current market conditions")

print("\n5. AI Reflection:")
print("   - AI Advantage: Handles complex relationships between multiple variables")
print("   - AI Limitation: Model assumptions may not match real-world complexity")
print("   - Learning Outcome: Deepened understanding of linear regression in managerial decision making")
print()

print("=" * 70)
print("Project Summary")
print("=" * 70)

summary_text = f"""

Project completed successfully!

[OK] Data Acquisition: Boston Housing dataset from Kaggle
[OK] Data Exploration: Analyzed 506 samples with 13 features
[OK] Data Preprocessing: Feature scaling and train-test split completed
[OK] Modeling: Multiple Linear Regression model trained
[OK] Evaluation: R² = {test_r2:.4f}, RMSE = {test_rmse:.4f}
[OK] Visualization: 7 professional figures generated
[OK] Business Insights: Key price drivers identified
[OK] AI Reflection: Advantages and limitations analyzed

Report Requirements:
- Pages: ~8-10 pages
- Figures: 7 (saved in figures folder)
- Code: Jupyter Notebook with full comments

Dataset Source: https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

Next Steps:
1. Complete report content based on analysis
2. Ensure proper figure numbering and captions
3. Format Word report according to guidelines
4. Final review and submission

Deadline: May 22, 2026 23:59 (China Standard Time)
"""

print(summary_text)

print("=" * 70)
print("Analysis Complete!")
print("=" * 70)
