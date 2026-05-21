from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

# ============================================================
# Global Formatting: margins, default font
# ============================================================
section = doc.sections[0]
section.top_margin = Cm(2.54)
section.bottom_margin = Cm(2.54)
section.left_margin = Cm(2.54)
section.right_margin = Cm(2.54)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 2.0

# Header with student info
header = section.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
h_run = hp.add_run("Siyu.Zhao24 | IOM105 Coursework")
h_run.font.name = 'Times New Roman'
h_run.font.size = Pt(9)
h_run.font.color.rgb = RGBColor(100, 100, 100)

# Footer with page number
footer = section.footer
footer.is_linked_to_previous = False
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
# Add page number field
run = fp.add_run()
fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
run._element.append(fldChar1)
run2 = fp.add_run()
instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
run2._element.append(instrText)
run3 = fp.add_run()
fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
run3._element.append(fldChar2)

# Also set East Asian font fallback
rFonts = style.element.rPr.rFonts if style.element.rPr is not None else None

def set_font(run, size=12, bold=False, italic=False, color=None):
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)

def add_heading_custom(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    if level == 1:
        set_font(run, size=14, bold=True)
    elif level == 2:
        set_font(run, size=12, bold=True)
    return p

def add_body(text, bold=False, italic=False, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    if align:
        p.alignment = align
    run = p.add_run(text)
    set_font(run, bold=bold, italic=italic)
    return p

def add_body_mixed(parts, align=None):
    """parts = list of (text, bold, italic) tuples"""
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    if align:
        p.alignment = align
    for text, bold, italic in parts:
        run = p.add_run(text)
        set_font(run, bold=bold, italic=italic)
    return p

# ============================================================
# COVER PAGE
# ============================================================
for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("XI'AN JIAOTONG-LIVERPOOL UNIVERSITY")
set_font(run, size=14, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Artificial Intelligence for Managerial Decision Making")
set_font(run, size=16, bold=True)

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Google Stock Price Prediction Using Linear Regression")
set_font(run, size=16, bold=True)

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Name: Siyu.Zhao24")
set_font(run, size=12, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Student Number: 2364134")
set_font(run, size=12, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Programme: IBSS")
set_font(run, size=12, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Module: IOM105")
set_font(run, size=12, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Submission Date: May 2026")
set_font(run, size=12, bold=True)

doc.add_page_break()

# ============================================================
# ABSTRACT
# ============================================================
add_heading_custom("Abstract", level=1)

add_body(
    "This report presents a linear regression analysis of Google (GOOG) stock prices "
    "using historical trading data obtained from Kaggle. The dataset contains 4,858 trading days "
    "spanning from August 2004 to December 2023, including features such as Open, High, Low, Close, "
    "Adj Close, and Volume. To build a realistic prediction model and avoid data leakage, "
    "lagged features consisting of the previous trading day's opening price and trading volume "
    "were used to predict the current day's closing price."
)

add_body(
    "The model achieved an R-squared of 0.9989 and an RMSE of $1.26 on the test set, "
    "indicating that the previous day's opening price is a strong predictor of the current day's "
    "closing price. Key findings show that Prev_Open has a significant positive impact, while "
    "Prev_Volume has a smaller negative effect. This analysis demonstrates the application of "
    "linear regression in financial time series prediction and discusses the limitations and "
    "business implications of the model. The report is organized into seven sections covering "
    "data acquisition, methodology, results, discussion, and AI reflection."
)

# ============================================================
# 1. INTRODUCTION
# ============================================================
add_heading_custom("1. Introduction", level=1)

add_body(
    "Stock price prediction is a fundamental challenge in financial markets, attracting "
    "significant attention from investors, traders, and academic researchers. The ability "
    "to forecast future prices accurately can lead to better investment decisions, improved "
    "risk management strategies, and enhanced portfolio performance. Financial markets are "
    "influenced by a wide range of factors including economic indicators, company performance, "
    "market sentiment, and geopolitical events, making price prediction a complex and "
    "multifaceted problem."
)

add_body(
    "While sophisticated machine learning methods such as LSTM networks, random forests, "
    "and gradient boosting have been widely applied to this problem, simple linear regression "
    "models remain valuable for establishing baseline performance and understanding fundamental "
    "price relationships. Linear regression offers the advantage of interpretability, allowing "
    "analysts to clearly understand how each feature contributes to the prediction."
)

add_body(
    "This study applies multiple linear regression to predict Google (GOOG) stock closing "
    "prices using previous trading day data. Google, as one of the most widely traded "
    "technology stocks in the world, provides a rich dataset with clear price patterns and "
    "high liquidity. The objectives of this analysis are: (1) to build a predictive model "
    "for GOOG stock prices using linear regression with lagged features, (2) to evaluate "
    "model performance using standard metrics including R-squared, RMSE, and MAE, "
    "(3) to identify the key factors influencing stock prices through coefficient analysis, "
    "and (4) to derive business insights and reflect on the role of artificial intelligence "
    "in financial decision-making."
)

# ============================================================
# 2. DATA ACQUISITION AND FILE HANDLING
# ============================================================
add_heading_custom("2. Data Acquisition and File Handling", level=1)

add_heading_custom("2.1 Dataset Selection and Source", level=2)

add_body(
    "The dataset used in this study is the Google Stock Price dataset, obtained from the "
    "Kaggle open data platform. It contains daily historical trading data for Alphabet Inc. "
    "(GOOG) from August 19, 2004 to December 5, 2023, covering approximately 19 years of "
    "continuous trading activity. This extensive time span captures multiple market cycles, "
    "including the 2008 financial crisis, the 2020 COVID-19 market crash, and the subsequent "
    "technology stock rally, providing a comprehensive basis for analysis."
)

add_body(
    "The data was collected in CSV format and loaded into a Pandas DataFrame for processing. "
    "An initial inspection revealed that the dataset contained no missing values, which "
    "simplified the preprocessing pipeline. The statistical summary showed that GOOG stock "
    "prices range from a minimum of $2.47 to a maximum of $150.71, with a mean of $41.49 "
    "and a standard deviation of $38.62, indicating significant price variation over the "
    "19-year period. Trading volume also varied substantially, ranging from 158,434 to "
    "1.65 billion shares per day."
)

p = add_body("Kaggle Link: ", bold=True)
run = p.add_run("https://www.kaggle.com/datasets/henryshan/google-stock-price")
set_font(run)

add_heading_custom("2.2 Dataset Overview", level=2)

add_body(
    "The dataset consists of 4,858 observations with 7 variables. Before modeling, "
    "a feature engineering step was performed to create lagged features. Specifically, "
    "the previous day's opening price (Prev_Open) and trading volume (Prev_Volume) were "
    "used as predictors for the current day's closing price. The first observation was "
    "dropped due to the lag transformation, resulting in 4,857 usable samples. The data "
    "was then split into training (80%, 3,885 samples) and testing (20%, 972 samples) sets."
)

add_heading_custom("2.3 Dataset Variables", level=2)

# Variable description table
var_data = [
    ("Variable", "Description"),
    ("Date", "Trading date (not used as a feature)"),
    ("Open", "Opening price of the stock for the day (USD)"),
    ("High", "Highest price of the stock during the day (USD)"),
    ("Low", "Lowest price of the stock during the day (USD)"),
    ("Close", "Closing price of the stock for the day (USD) - Target Variable"),
    ("Adj Close", "Adjusted closing price accounting for dividends and splits (USD)"),
    ("Volume", "Number of shares traded during the day"),
    ("Prev_Open", "Previous day's opening price (USD) - Feature"),
    ("Prev_Volume", "Previous day's trading volume - Feature"),
]

table = doc.add_table(rows=len(var_data), cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = 'Table Grid'

for i, (var, desc) in enumerate(var_data):
    cell0 = table.cell(i, 0)
    cell1 = table.cell(i, 1)
    cell0.text = var
    cell1.text = desc
    for cell in [cell0, cell1]:
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.line_spacing = 1.0
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                if i == 0:
                    run.bold = True

# Set column widths
for row in table.rows:
    row.cells[0].width = Cm(4)
    row.cells[1].width = Cm(12)

# ============================================================
# 3. METHODOLOGY
# ============================================================
add_heading_custom("3. Methodology", level=1)

add_heading_custom("3.1 Linear Regression", level=2)

add_body(
    "Multiple linear regression is a statistical method that models the relationship "
    "between a dependent variable and multiple independent variables. The model can be "
    "expressed as:"
)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Y = β₀ + β₁X₁ + β₂X₂ + ... + βₙXₙ + ε")
set_font(run, italic=True)

add_body(
    "where Y is the target variable (the closing price), X₁ through Xₙ are the feature variables "
    "(Prev_Open and Prev_Volume), β₀ is the intercept term, β₁ through βₙ are the regression "
    "coefficients representing the impact of each feature, and ε is the error term capturing "
    "unexplained variation. The model minimizes the sum of squared residuals using the ordinary "
    "least squares (OLS) method to find the optimal coefficient values."
)

add_body(
    "Linear regression makes several key assumptions about the data, including linearity "
    "of relationships, independence of errors, homoscedasticity (constant variance of errors), "
    "and normality of error terms. While these assumptions may not hold perfectly for financial "
    "time series data, linear regression still provides a useful approximation and serves as "
    "a baseline model for comparison with more sophisticated approaches."
)

add_heading_custom("3.2 Data Preprocessing", level=2)

add_body(
    "The preprocessing pipeline consisted of the following steps. First, the Date column "
    "was excluded from features as it is not a numerical predictor. Second, Adj Close was "
    "also excluded due to near-perfect multicollinearity with Close. Third, lagged features "
    "(Prev_Open, Prev_Volume) were created by shifting the original features by one day to "
    "avoid data leakage from same-day price data. Fourth, the first row with NaN values "
    "from the shift was dropped. Finally, all features were standardized using StandardScaler "
    "to have zero mean and unit variance."
)

add_heading_custom("3.3 Train-Test Split", level=2)

add_body(
    "The dataset was split into training and testing sets using an 80-20 ratio. The training "
    "set contained 3,885 samples and the testing set contained 972 samples. A fixed random "
    "seed (random_state=42) was used to ensure reproducibility."
)

# ============================================================
# 4. RESULTS AND ANALYSIS
# ============================================================
add_heading_custom("4. Results and Analysis", level=1)

add_heading_custom("4.1 Exploratory Data Analysis", level=2)

add_body(
    "Figure 1 shows the distribution of Google stock closing prices over the entire "
    "19-year period. The data exhibits a right-skewed distribution, with prices ranging "
    "from approximately $2.50 to $150.71. The majority of trading days saw prices below "
    "$50, with a long tail towards higher values reflecting the stock's long-term growth "
    "trend. This distribution is characteristic of stocks that have experienced significant "
    "appreciation over time, with multiple stock splits and sustained investor demand."
)

add_body(
    "The histogram reveals several distinct price clusters. The first cluster, below $10, "
    "corresponds to the early years after Google's IPO in 2004. The second cluster, between "
    "$10 and $50, represents the growth phase from approximately 2006 to 2015. The third "
    "cluster, above $50, captures the more recent period from 2016 onwards, during which "
    "Google's parent company Alphabet established itself as one of the world's most valuable "
    "companies."
)

fig_paths = [
    ('figures/goog_figure1_price_distribution.png', 'Figure 1: Google Stock Price Distribution'),
    ('figures/goog_figure2_correlation_heatmap.png', 'Figure 2: Feature Correlation Heatmap'),
    ('figures/goog_figure3_top_correlations.png', 'Figure 3: Top 5 Features Correlated with Close Price'),
]

for img_path, caption in fig_paths:
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run()
        run.add_picture(img_path, width=Inches(5.5))
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.line_spacing = 2.0
        r2 = p2.add_run(caption)
        set_font(r2, size=10, italic=True)
        add_body("")

add_heading_custom("4.2 Correlation Analysis", level=2)

add_body(
    "Figure 2 presents the correlation heatmap of all numerical variables. As expected, "
    "strong positive correlations exist between Open, High, Low, Close, and Adj Close, "
    "as these prices move together on a daily basis. Volume shows relatively weaker "
    "correlation with price variables."
)

add_body(
    "Figure 3 displays the top 5 features most correlated with the closing price. "
    "The previous day's price metrics (Prev_Open, Prev_High, Prev_Low) show very high "
    "correlation with the current day's Close, confirming strong price momentum. "
    "Adj Close and Open also exhibit high correlation, which is intuitive given their "
    "relationship to the closing price."
)

add_heading_custom("4.3 Model Performance", level=2)

add_body(
    "Table 1 summarizes the model's performance on both training and testing sets. "
    "The model achieves an R² of 0.9989, indicating that approximately 99.9% of the "
    "variance in closing prices is explained by the previous day's opening price and "
    "trading volume. The RMSE of $1.26 on the test set represents an average prediction "
    "error of approximately 0.8% relative to the current stock price level."
)

# Metrics table
metrics_data = [
    ("Metric", "Training Set", "Testing Set"),
    ("Mean Squared Error (MSE)", "1.7308", "1.5905"),
    ("Root Mean Squared Error (RMSE)", "1.3156", "1.2612"),
    ("Mean Absolute Error (MAE)", "0.6959", "0.6525"),
    ("R-squared (R²)", "0.9988", "0.9989"),
]

table2 = doc.add_table(rows=len(metrics_data), cols=3)
table2.alignment = WD_TABLE_ALIGNMENT.CENTER
table2.style = 'Table Grid'

for i, (m, train, test) in enumerate(metrics_data):
    table2.cell(i, 0).text = m
    table2.cell(i, 1).text = train
    table2.cell(i, 2).text = test
    for j in range(3):
        cell = table2.cell(i, j)
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.line_spacing = 1.0
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                if i == 0:
                    run.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Table 1: Model Evaluation Metrics")
set_font(run, size=10, italic=True)
add_body("")

fig_paths2 = [
    ('figures/goog_figure4_model_metrics.png', 'Figure 4: Model Metrics Comparison (R² and RMSE)'),
    ('figures/goog_figure5_predicted_vs_actual.png', 'Figure 5: Predicted vs Actual Close Prices'),
]

for img_path, caption in fig_paths2:
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run()
        run.add_picture(img_path, width=Inches(5.5))
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.line_spacing = 2.0
        r2 = p2.add_run(caption)
        set_font(r2, size=10, italic=True)
        add_body("")

add_body(
    "Figure 4 visualizes the R² and RMSE values for both training and testing sets. "
    "The narrow gap between training and testing metrics suggests that the model "
    "generalizes well and does not suffer from significant overfitting."
)

add_body(
    "Figure 5 shows the predicted vs actual close prices on the test set. The data "
    "points cluster tightly around the diagonal line, confirming the model's high "
    "predictive accuracy. Most predictions fall within a narrow error band around "
    "the ideal prediction line."
)

fig_paths3 = [
    ('figures/goog_figure6_residual_analysis.png', 'Figure 6: Residual Analysis'),
    ('figures/goog_figure7_feature_importance.png', 'Figure 7: Feature Coefficients (Importance)'),
]

for img_path, caption in fig_paths3:
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run()
        run.add_picture(img_path, width=Inches(5.5))
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.line_spacing = 2.0
        r2 = p2.add_run(caption)
        set_font(r2, size=10, italic=True)
        add_body("")

add_body(
    "Figure 6 presents the residual analysis. The residual distribution (Figure 6a) "
    "appears approximately normal and centered around zero, satisfying the linear "
    "regression assumption of normally distributed errors. The residuals vs predicted "
    "values plot (Figure 6b) shows no clear pattern, indicating homoscedasticity."
)

add_body(
    "Figure 7 displays the feature coefficients. Prev_Open has a strong positive "
    "coefficient (38.63), confirming that the previous day's opening price is the "
    "dominant predictor of today's closing price. Prev_Volume has a small negative "
    "coefficient (-0.03), suggesting that higher trading volume on the previous day "
    "is associated with slightly lower closing prices, potentially due to increased "
    "volatility or profit-taking behavior."
)

# ============================================================
# 5. DISCUSSION AND BUSINESS INSIGHTS
# ============================================================
add_heading_custom("5. Discussion and Business Insights", level=1)

add_heading_custom("5.1 Key Findings", level=2)

add_body(
    "The analysis reveals several important insights. First, the previous day's opening "
    "price is the strongest predictor of the current day's closing price, which aligns "
    "with the random walk theory and the efficient market hypothesis. Stock prices exhibit "
    "strong autocorrelation, meaning that today's price is largely determined by yesterday's price."
)

add_body(
    "Second, trading volume has a negative but very small impact on price prediction. "
    "This suggests that while volume provides some information about price movements, "
    "its predictive power is limited compared to price-based features."
)

add_body(
    "Third, the extremely high R² (0.9989) indicates that a simple linear model using "
    "only two features can explain almost all variance in closing prices. This highlights "
    "the strong momentum effect in financial markets, where prices tend to follow previous "
    "price levels closely. From a practical perspective, this finding suggests that "
    "short-term price prediction may be more dependent on recent price history than on "
    "external factors."
)

add_heading_custom("5.2 Practical Applications", level=2)

add_body(
    "Despite its simplicity, the linear regression model developed in this study has "
    "several practical applications in financial contexts. First, it can serve as a "
    "benchmark for evaluating more complex models. Any advanced model should outperform "
    "this simple baseline to justify its additional complexity and computational cost. "
    "Second, the model demonstrates the importance of feature engineering, showing how "
    "simple transformations such as lagging can create meaningful predictive features. "
    "Third, the interpretability of linear regression makes it suitable for regulatory "
    "and compliance contexts where model transparency is required."
)

add_body(
    "For individual investors, the model highlights the value of monitoring daily price "
    "movements and understanding how opening prices relate to closing prices. For "
    "institutional investors and quantitative analysts, this analysis provides a foundation "
    "for building more sophisticated trading strategies that incorporate additional features "
    "such as technical indicators, fundamental data, and market sentiment."
)

add_heading_custom("5.3 Model Limitations", level=2)

add_body(
    "Despite the high R², the model has several limitations. First, it uses only "
    "previous-day data and cannot predict sudden price changes caused by external events "
    "such as earnings announcements, macroeconomic news, or market shocks. Second, the "
    "linear model assumes a linear relationship between features and target, which may not "
    "capture complex non-linear patterns in financial data. Third, the model does not "
    "incorporate any external factors (e.g., market sentiment, interest rates, company "
    "fundamentals) that could significantly impact stock prices."
)

add_body(
    "Additionally, it is important to note that the lagged features used in this model "
    "(Prev_Open, Prev_Volume) are not truly independent predictors in a causal sense. "
    "The high R² largely reflects the autocorrelation structure of stock prices rather "
    "than genuine predictive power for future price movements."
)

# ============================================================
# 6. AI REFLECTION
# ============================================================
add_heading_custom("6. AI Reflection", level=1)

add_heading_custom("6.1 Advantages of AI in Financial Analysis", level=2)

add_body(
    "This project demonstrates several advantages of using AI and machine learning for "
    "financial analysis. Linear regression provides a transparent and interpretable model, "
    "allowing analysts to understand exactly which factors influence stock prices and by "
    "how much. This interpretability is particularly important in financial applications "
    "where regulatory compliance and risk management require clear explanations of "
    "model behavior."
)

add_body(
    "The quantitative nature of the analysis enables objective decision-making based on "
    "data rather than intuition or emotional bias, which is a common challenge in "
    "financial trading. Furthermore, once trained, the model can process new data quickly "
    "and consistently, making it suitable for automated monitoring systems. The ability "
    "to process thousands of data points and identify patterns that might not be visible "
    "to human analysts is one of the key strengths of AI approaches in finance."
)

add_heading_custom("6.2 Limitations and Considerations", level=2)

add_body(
    "However, several important limitations must be acknowledged. Financial markets are "
    "influenced by complex, often irrational factors that simple linear models cannot "
    "fully capture. These include investor sentiment, news events, regulatory changes, "
    "and macroeconomic shocks. The model's high R² does not guarantee profitable trading "
    "strategies, as it largely reflects short-term price momentum rather than genuine "
    "predictive ability for future price movements."
)

add_body(
    "Another critical limitation is that historical patterns may not persist in future "
    "market conditions, a phenomenon known as concept drift. A model trained on data from "
    "2004 to 2023 may perform poorly in future market regimes characterized by different "
    "volatility levels, interest rate environments, or trading patterns. This highlights "
    "the importance of regular model retraining and validation. Additionally, the model "
    "does not account for transaction costs, slippage, or market impact, which are "
    "critical considerations for real-world trading applications."
)

add_heading_custom("6.3 Learning Outcomes", level=2)

add_body(
    "Through this project, I gained valuable practical experience in applying linear "
    "regression to financial time series data. Key learning outcomes include understanding "
    "the critical importance of feature engineering, specifically the creation of lagged "
    "features to avoid data leakage and ensure a realistic prediction setup. I also learned "
    "how to evaluate model performance using appropriate metrics such as R-squared, RMSE, "
    "and MAE, and how to interpret these metrics in the context of financial data."
)

add_body(
    "Furthermore, this project enhanced my understanding of the relationship between "
    "model complexity and interpretability. While more complex models such as neural "
    "networks might achieve marginally better performance, the interpretability of "
    "linear regression provides clear insights into which factors drive predictions. "
    "This balance between accuracy and interpretability is particularly important in "
    "business decision-making, where stakeholders need to understand and trust model "
    "outputs. The project also reinforced the importance of critically evaluating model "
    "results and acknowledging limitations rather than treating predictions as absolute truths."
)

# ============================================================
# 7. CONCLUSION
# ============================================================
add_heading_custom("7. Conclusion", level=1)

add_body(
    "This report presented a linear regression analysis of Google stock prices using "
    "historical trading data. By employing lagged features (previous day's opening price "
    "and trading volume), the model achieved excellent predictive performance with an "
    "R² of 0.9989 and RMSE of $1.26. The analysis confirms that stock prices exhibit "
    "strong autocorrelation, with the previous day's opening price being the most influential "
    "predictor."
)

add_body(
    "The project successfully demonstrates the application of linear regression to financial "
    "data prediction, highlighting both the strengths and limitations of the approach. While "
    "the model provides accurate predictions based on historical patterns, it cannot account "
    "for external factors or sudden market changes that occur outside of the historical "
    "training data. The strong autocorrelation observed in stock prices suggests that "
    "momentum-based features are highly effective for short-term price prediction."
)

add_body(
    "For future work, several directions could be explored to extend this analysis. "
    "More advanced time series models such as ARIMA or GARCH could capture temporal "
    "dependencies and volatility patterns more effectively. Deep learning approaches "
    "such as LSTM networks could model non-linear relationships and long-term "
    "dependencies in price movements. Additionally, incorporating external data sources "
    "such as news sentiment analysis, earnings reports, and macroeconomic indicators "
    "could improve prediction accuracy and robustness. Ensemble methods that combine "
    "multiple models might also provide more stable and reliable predictions."
)

# ============================================================
# REFERENCES
# ============================================================
add_heading_custom("References", level=1)

add_body(
    "Kaggle. (2024). Google Stock Price Dataset. Retrieved from "
    "https://www.kaggle.com/datasets/henryshan/google-stock-price",
    italic=True
)

add_body(
    "James, G., Witten, D., Hastie, T., & Tibshirani, R. (2013). "
    "An Introduction to Statistical Learning. Springer.",
    italic=True
)

add_body(
    "Montgomery, D. C., Peck, E. A., & Vining, G. G. (2012). "
    "Introduction to Linear Regression Analysis (5th ed.). Wiley.",
    italic=True
)

# ============================================================
# SAVE
# ============================================================
output_path = 'Siyu.Zhao24.docx'
doc.save(output_path)
print(f"[OK] Report saved to {output_path}")
print(f"[OK] Total paragraphs: {len(doc.paragraphs)}")
print(f"[OK] Total tables: {len(doc.tables)}")
