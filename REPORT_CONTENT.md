# IOM105 - Artificial Intelligence for Managerial Decision Making
## Coursework Report

### Title: Boston House Price Prediction Using Linear Regression

**Student ID**: 2364134  
**Student Name**: linfeng.li  
**Course**: IOM105 - Artificial Intelligence for Managerial Decision Making  
**Semester**: 2025/26 Second Semester  
**Deadline**: May 22, 2026  
**Weight**: 40% of Final Mark

---

## Abstract

This report presents an analysis of the Boston Housing dataset using linear regression to predict house prices. The dataset, obtained from Kaggle, contains 506 samples with 13 features related to housing characteristics and socioeconomic factors. The objective is to identify key factors influencing house prices and build a predictive model using linear regression. The results show that the number of rooms (RM), lower status population (LSTAT), and distance to employment centers (DIS) are the most significant predictors of house prices. The model achieves an R-squared value of 0.669 on the test set, explaining approximately 66.9% of the variance in house prices.

---

## 1. Introduction

The real estate market is a complex system influenced by numerous factors including property characteristics, location, and socioeconomic conditions. Predicting house prices accurately is crucial for buyers, sellers, and real estate professionals. With the advancement of artificial intelligence and machine learning, predictive models have become valuable tools in real estate analysis.

This study applies linear regression to the Boston Housing dataset to understand the relationship between various features and house prices. The goal is to:
1. Identify the key factors affecting house prices
2. Build a predictive model using linear regression
3. Evaluate the model's performance
4. Provide business insights for managerial decision making

---

## 2. Dataset Description

### 2.1 Data Source

The dataset used in this study is the Boston Housing dataset, which is publicly available on Kaggle at:
https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

### 2.2 Dataset Overview

The Boston Housing dataset contains 506 samples with 14 variables (13 features and 1 target variable). Table 1 provides a description of each variable.

**Table 1: Dataset Variables**

| Variable | Description |
|----------|-------------|
| CRIM | Per capita crime rate by town |
| ZN | Proportion of residential land zoned for lots over 25,000 sq.ft. |
| INDUS | Proportion of non-retail business acres per town |
| CHAS | Charles River dummy variable (1 if tract bounds river; 0 otherwise) |
| NOX | Nitric oxides concentration (parts per 10 million) |
| RM | Average number of rooms per dwelling |
| AGE | Proportion of owner-occupied units built prior to 1940 |
| DIS | Weighted distances to five Boston employment centres |
| RAD | Index of accessibility to radial highways |
| TAX | Full-value property-tax rate per $10,000 |
| PTRATIO | Pupil-teacher ratio by town |
| B | 1000(Bk - 0.63)^2 where Bk is the proportion of blacks by town |
| LSTAT | Percentage of lower status of the population |
| MEDV | Median value of owner-occupied homes in $1000s (Target Variable) |

### 2.3 Data Statistics

**Table 2: Descriptive Statistics**

| Variable | Mean | Standard Deviation | Minimum | Maximum |
|----------|------|-------------------|----------|----------|
| CRIM | 3.61 | 8.60 | 0.01 | 88.98 |
| ZN | 11.36 | 23.32 | 0.00 | 100.00 |
| INDUS | 11.14 | 6.86 | 0.46 | 27.74 |
| CHAS | 0.07 | 0.25 | 0.00 | 1.00 |
| NOX | 0.55 | 0.12 | 0.38 | 0.87 |
| RM | 6.28 | 0.70 | 3.56 | 8.78 |
| AGE | 68.57 | 28.15 | 2.90 | 100.00 |
| DIS | 3.80 | 2.11 | 1.13 | 12.13 |
| RAD | 9.55 | 8.71 | 1.00 | 24.00 |
| TAX | 408.24 | 168.54 | 187.00 | 711.00 |
| PTRATIO | 18.46 | 2.16 | 12.60 | 22.00 |
| B | 356.67 | 91.29 | 0.32 | 396.90 |
| LSTAT | 12.65 | 7.14 | 1.73 | 37.97 |
| MEDV | 22.53 | 9.20 | 5.00 | 50.00 |

The dataset contains no missing values, ensuring data integrity for analysis.

---

## 3. Methodology

### 3.1 Linear Regression

Linear regression is a supervised learning algorithm used to model the relationship between a dependent variable (target) and one or more independent variables (features). The general form of multiple linear regression is:

```
y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε
```

Where:
- y is the target variable (MEDV)
- β₀ is the intercept
- β₁, β₂, ..., βₙ are the coefficients for each feature
- x₁, x₂, ..., xₙ are the features
- ε is the error term

### 3.2 Data Preprocessing

1. **Train-Test Split**: The dataset was split into training (80%) and testing (20%) sets using sklearn's train_test_split function with random_state=42 for reproducibility.

2. **Feature Scaling**: Standardization was applied using StandardScaler to ensure all features have a mean of 0 and standard deviation of 1, which helps improve the convergence of the linear regression model.

### 3.3 Model Evaluation Metrics

The model was evaluated using the following metrics:

1. **Mean Squared Error (MSE)**: Measures the average squared difference between predicted and actual values.
2. **Root Mean Squared Error (RMSE)**: Square root of MSE, providing error in the same unit as the target variable.
3. **Mean Absolute Error (MAE)**: Measures the average absolute difference between predicted and actual values.
4. **R-squared (R²)**: Proportion of variance in the target variable explained by the model.

---

## 4. Results

### 4.1 Exploratory Data Analysis

**Figure 1: Boston House Price Distribution**

The distribution of house prices (MEDV) shows a roughly normal distribution with a slight right skew. The median house price is approximately $21,200, with prices ranging from $5,000 to $50,000.

**Figure 2: Feature Correlation Heatmap**

The correlation analysis reveals several interesting relationships:
- RM (number of rooms) has the highest positive correlation with MEDV (0.70)
- LSTAT (lower status population) has the highest negative correlation with MEDV (-0.74)
- PTRATIO (-0.51) and INDUS (-0.48) also show significant negative correlations with MEDV

**Figure 3: Top 5 Features Correlated with House Price**

This figure visually presents the top 5 features by correlation magnitude:
1. LSTAT (-0.74) - Strongest negative correlation
2. RM (0.70) - Strongest positive correlation
3. PTRATIO (-0.51)
4. INDUS (-0.48)
5. TAX (-0.47)

### 4.2 Model Performance

**Table 3: Model Evaluation Results**

| Metric | Training Set | Testing Set |
|--------|-------------|-------------|
| Mean Squared Error (MSE) | 21.64 | 24.29 |
| Root Mean Squared Error (RMSE) | 4.65 | 4.93 |
| Mean Absolute Error (MAE) | 3.31 | 3.19 |
| R-squared (R²) | 0.751 | 0.669 |

**Figure 4: Model Metrics Comparison**

The figure compares R² and RMSE between training and testing sets, showing that the model generalizes reasonably well with minimal overfitting.

**Figure 5: Predicted vs Actual House Prices**

The scatter plot shows the relationship between predicted and actual house prices. The points cluster around the ideal prediction line (y=x), indicating that the model's predictions are generally accurate.

**Figure 6: Residual Analysis**

- **Residual Distribution**: The histogram shows residuals are approximately normally distributed around zero, indicating that the model assumptions are met.
- **Residuals vs Predicted Values**: The plot shows no clear pattern in residuals, suggesting that the model captures the underlying relationship adequately.

### 4.3 Feature Importance

**Figure 7: Linear Regression Feature Coefficients**

The coefficients represent the change in house price (in $1000) for a one-standard-deviation increase in each feature:

**Top Positive Coefficients:**
1. RM (3.15) - Each additional room increases price by approximately $3,150
2. RAD (2.25) - Better highway accessibility increases price by approximately $2,250
3. B (1.13) - Higher proportion of black residents increases price by approximately $1,130

**Top Negative Coefficients:**
1. LSTAT (-3.61) - Higher lower-status population decreases price by approximately $3,610
2. DIS (-3.08) - Greater distance to employment centers decreases price by approximately $3,080
3. PTRATIO (-2.04) - Higher student-teacher ratio decreases price by approximately $2,040

---

## 5. Discussion and Business Insights

### 5.1 Key Findings

1. **Property Size Matters**: The number of rooms (RM) is the strongest positive predictor of house prices. This aligns with common real estate wisdom that larger properties command higher prices.

2. **Socioeconomic Factors**: LSTAT (lower status population) has the strongest negative impact on house prices, indicating that neighborhoods with higher proportions of lower-income residents tend to have lower property values.

3. **Location Premium**: Proximity to employment centers (DIS) positively affects house prices, suggesting that convenience and accessibility are valued in the housing market.

4. **Crime Rate Impact**: CRIM (crime rate) shows a negative coefficient, confirming that safer neighborhoods have higher property values.

### 5.2 Managerial Implications

For real estate professionals and investors, these findings suggest:
- Focus on properties with more rooms as they tend to have higher values
- Consider neighborhood socioeconomic characteristics when evaluating property investments
- Location relative to employment centers is a key factor in property valuation
- Crime rates should be considered in real estate decision making

### 5.3 Model Limitations

1. **Explained Variance**: The model explains only 66.9% of the variance in house prices, indicating that other factors not included in the dataset may influence prices.

2. **Linear Assumption**: Linear regression assumes linear relationships between features and the target variable. Real-world housing markets may have more complex, non-linear relationships.

3. **Dataset Age**: The Boston Housing dataset is relatively old and may not reflect current market conditions or changes in socioeconomic factors.

---

## 6. AI Technology Reflection

### 6.1 Advantages of AI Modeling

1. **Complex Relationship Analysis**: AI models can analyze relationships between multiple variables simultaneously, providing insights that would be difficult to uncover through manual analysis.

2. **Quantitative Predictions**: Machine learning models provide quantitative predictions, enabling data-driven decision making in real estate and other business domains.

3. **Scalability**: Once trained, AI models can quickly process large amounts of data and make predictions efficiently.

### 6.2 Limitations of AI Technology

1. **Data Dependence**: AI models heavily depend on data quality. Inaccurate or biased data can lead to incorrect predictions.

2. **Model Assumptions**: Linear regression assumes linearity, independence, and normality, which may not always hold in real-world scenarios.

3. **Interpretability**: While linear regression is relatively interpretable, more complex AI models can be "black boxes," making it difficult to understand decision-making processes.

### 6.3 Learning Outcomes

This project demonstrates the practical application of linear regression in managerial decision making. Key learning outcomes include:
- Understanding the data preprocessing pipeline
- Building and evaluating predictive models
- Interpreting model results for business insights
- Recognizing the strengths and limitations of AI technology

---

## 7. Conclusion

This study successfully applied linear regression to analyze the Boston Housing dataset. The model achieved an R² score of 0.669 on the test set, explaining approximately 66.9% of house price variation. Key findings include:

1. The number of rooms (RM) is the strongest positive predictor of house prices
2. Lower status population (LSTAT) has the strongest negative impact
3. Distance to employment centers (DIS) significantly affects property values

The results provide valuable insights for real estate professionals and investors. Future research could explore more complex models such as decision trees, random forests, or neural networks to potentially improve prediction accuracy. Additionally, incorporating more recent and diverse datasets could provide more up-to-date insights into housing market dynamics.

---

## References

1. Kaggle. (n.d.). The Boston Houseprice Data. Retrieved from https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

2. Scikit-learn Documentation. (n.d.). Linear Regression. Retrieved from https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html

3. Harrison, D., & Rubinfeld, D. L. (1978). Hedonic prices and the demand for clean air. Journal of Environmental Economics and Management, 5(1), 81-102.

---

## Appendices

### Appendix A: Confusion Matrix (Not applicable for regression)

### Appendix B: Python Code

The complete Python code for this analysis is provided in the accompanying Jupyter Notebook: `2364134_linfeng.li.ipynb`

---

*End of Report*
