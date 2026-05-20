# IOM105 Coursework - Project Status Report

## Project Overview
**Course**: IOM105 - Artificial Intelligence for Managerial Decision Making  
**Topic**: Boston House Price Prediction using Linear Regression  
**Dataset**: Boston Housing Dataset from Kaggle  
**Deadline**: May 22, 2026 23:59 (China Standard Time)  
**Weight**: 40% of final mark

---

## ✅ Completed Tasks

### 1. Dataset Acquisition
- ✅ Downloaded dataset from Kaggle
- ✅ Dataset: Boston Housing (506 samples, 13 features + 1 target)
- ✅ Kaggle Link: https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data
- ✅ File location: `data/boston_housing.csv`

### 2. Data Exploration (EDA)
- ✅ Statistical summary analysis
- ✅ Data type verification
- ✅ Missing value check (0 missing values)
- ✅ Correlation analysis

### 3. Data Visualization
- ✅ Figure 1: House Price Distribution
- ✅ Figure 2: Feature Correlation Heatmap
- ✅ Figure 3: Top 5 Features Correlated with Price
- ✅ Figure 4: Model Metrics Comparison (R² & RMSE)
- ✅ Figure 5: Predicted vs Actual Prices
- ✅ Figure 6: Residual Analysis
- ✅ Figure 7: Feature Importance (Coefficients)

### 4. Data Preprocessing
- ✅ Feature-target separation
- ✅ Train-test split (80-20)
- ✅ Feature scaling with StandardScaler

### 5. Linear Regression Modeling
- ✅ Model training completed
- ✅ Coefficient analysis
- ✅ Predictions generated

### 6. Model Evaluation
- ✅ Training set metrics calculated
- ✅ Testing set metrics calculated
- ✅ Results saved to CSV files

### 7. Results Saved
- ✅ `results/model_evaluation_metrics.csv`
- ✅ `results/feature_coefficients.csv`
- ✅ `results/predictions.csv`

### 8. Code Documentation
- ✅ Jupyter Notebook updated with CSV data source
- ✅ Python analysis script created

---

## 📊 Model Performance Summary

| Metric | Training Set | Testing Set |
|--------|-------------|-------------|
| R² | 0.751 | **0.669** |
| RMSE | 4.65 | **4.93** ($1000) |
| MSE | 21.64 | 24.29 |
| MAE | 3.31 | 3.19 |

**Interpretation**:
- The model explains approximately **66.9%** of house price variation
- Average prediction error: **$4,930**
- Model demonstrates reasonable generalization performance

---

## 🔑 Key Findings

### Most Influential Features (by coefficient magnitude)

**Positive Impact:**
1. **RM** (Number of Rooms): +3.15 - Strongest positive factor
2. **RAD** (Highway Accessibility): +2.25
3. **B** (Proportion of Blacks): +1.13

**Negative Impact:**
1. **LSTAT** (Lower Status Population): -3.61 - Strongest negative factor
2. **DIS** (Distance to Employment): -3.08
3. **PTRATIO** (Student-Teacher Ratio): -2.04

### Business Insights
- Property size (number of rooms) is the most significant driver of house prices
- Socioeconomic factors (LSTAT) have a strong negative impact on property values
- Proximity to employment centers increases property values
- Crime rates negatively correlate with house prices

---

## 📋 Remaining Tasks

| Task | Status | Priority |
|------|--------|----------|
| Jupyter Notebook final review | 🟡 Pending | High |
| Word Report writing (8-10 pages) | 🟡 Pending | High |
| Final submission preparation | 🟡 Pending | High |

---

## 📁 Project Structure

```
e:\works\p1\
├── data/
│   └── boston_housing.csv          # Kaggle dataset
├── figures/
│   ├── figure1_price_distribution.png
│   ├── figure2_correlation_heatmap.png
│   ├── figure3_top_correlations.png
│   ├── figure4_model_metrics.png
│   ├── figure5_predicted_vs_actual.png
│   ├── figure6_residual_analysis.png
│   └── figure7_feature_importance.png
├── notebooks/
│   └── IOM105_Boston_Housing_Analysis.ipynb
├── results/
│   ├── model_evaluation_metrics.csv
│   ├── feature_coefficients.csv
│   └── predictions.csv
├── run_analysis.py                # Analysis script
├── README.md
├── QUICKSTART.md
└── IOM105项目实施计划.md
```

---

## 🚀 Next Steps

### 1. Complete Word Report
**Required Content:**
- Title page with course info and student details
- Abstract/Introduction
- Dataset description (with Kaggle link)
- Methodology (linear regression)
- Results analysis (include all 7 figures)
- Discussion and business insights
- AI technology reflection
- Conclusion

**Format Requirements:**
- 8-10 pages (excluding cover)
- Double-spaced
- Times New Roman, 12pt
- 2.54cm margins
- English language

### 2. Prepare Submission
- Rename Notebook: `学号_姓名.ipynb`
- Rename Report: `学号_姓名.docx`
- Verify all files are complete

---

## 📞 Contact
For any issues or questions, please refer to the course guidelines or contact course instructor.

---

*Last Updated: May 2026*
