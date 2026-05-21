from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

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

header = section.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
h_run = hp.add_run("Siyu.Zhao24 | IOM105 Coursework")
h_run.font.name = 'Times New Roman'
h_run.font.size = Pt(9)
h_run.font.color.rgb = RGBColor(100, 100, 100)

footer = section.footer
footer.is_linked_to_previous = False
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run()
fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
run._element.append(fldChar1)
run2 = fp.add_run()
instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
run2._element.append(instrText)
run3 = fp.add_run()
fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
run3._element.append(fldChar2)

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
run = p.add_run("Used Car Price Prediction Using Linear Regression")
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
    "This report presents a linear regression analysis of used car prices using the "
    "Vehicle Dataset from CarDekho, obtained from Kaggle. The dataset contains 8,128 "
    "used car listings with 13 variables including year of manufacture, kilometers driven, "
    "fuel type, transmission, engine specifications, and more. Extensive data preprocessing "
    "was performed including parsing numeric values from text columns, handling missing "
    "values, and one-hot encoding categorical variables."
)

add_body(
    "The final model used 16 features after preprocessing and achieved an R-squared of "
    "0.6979 and an RMSE of approximately 445,015 INR on the test set. This indicates that "
    "the model explains about 69.8% of the variation in used car prices. Key findings show "
    "that the year of manufacture, engine power (max_power), and mileage are the strongest "
    "predictors of price, while transmission type and seller type also have significant "
    "influence. This analysis demonstrates the complete data science workflow from raw data "
    "to actionable business insights."
)

# ============================================================
# 1. INTRODUCTION
# ============================================================
add_heading_custom("1. Introduction", level=1)

add_body(
    "The used car market is a significant segment of the automotive industry, with millions "
    "of vehicles changing hands each year. Accurate price prediction is valuable for buyers, "
    "sellers, dealers, and financial institutions. Unlike new cars which have standardized "
    "pricing, used car prices depend on a complex combination of factors including age, "
    "condition, mileage, brand reputation, and market demand."
)

add_body(
    "Machine learning methods, particularly linear regression, offer a systematic approach "
    "to understanding how different vehicle attributes influence resale value. By quantifying "
    "the impact of each factor, sellers can make informed pricing decisions, buyers can "
    "identify fair deals, and dealers can optimize their inventory strategies."
)

add_body(
    "The objectives of this analysis are: (1) to build a predictive model for used car "
    "prices using multiple linear regression, (2) to evaluate model performance using "
    "R-squared, RMSE, and MAE metrics, (3) to identify the key factors that influence "
    "used car prices, and (4) to derive practical business insights for the automotive "
    "market."
)

# ============================================================
# 2. DATA ACQUISITION AND FILE HANDLING
# ============================================================
add_heading_custom("2. Data Acquisition and File Handling", level=1)

add_heading_custom("2.1 Dataset Selection and Source", level=2)

add_body(
    "The dataset used in this study is the Vehicle Dataset from CarDekho, obtained from "
    "Kaggle. It contains detailed information on 8,128 used car listings from the Indian "
    "market, covering a wide range of makes, models, and price points. The dataset provides "
    "a comprehensive view of the factors that determine used car prices in a real-world "
    "market."
)

p = add_body("Kaggle Link: ", bold=True)
run = p.add_run("https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho")
set_font(run)

add_heading_custom("2.2 Dataset Overview", level=2)

add_body(
    "The dataset contains 8,128 observations with 13 variables. Core variables (year, "
    "selling_price, km_driven, fuel, seller_type, transmission, owner) had no missing values. "
    "Technical specification columns (mileage, engine, max_power, torque) contained text with "
    "embedded units and approximately 220 missing values each, which were parsed and imputed. "
    "The car name column had 2,058 unique values and was excluded from modeling."
)

add_heading_custom("2.3 Data Preprocessing", level=2)

add_body(
    "Several preprocessing steps were required. First, numeric values were extracted from "
    "the mileage, engine, and max_power columns using regular expression parsing. Missing "
    "values in these columns and the seats column were filled with median values. The torque "
    "column was dropped due to inconsistent formatting. Four categorical variables (fuel, "
    "seller_type, transmission, owner) were one-hot encoded. After preprocessing, the final "
    "feature matrix contained 16 features."
)

add_heading_custom("2.4 Dataset Variables", level=2)

var_data = [
    ("Variable", "Description"),
    ("year", "Manufacturing year of the car"),
    ("selling_price", "Price the car is being sold for (INR) - Target"),
    ("km_driven", "Total kilometers driven"),
    ("fuel", "Fuel type (Petrol, Diesel, CNG, LPG)"),
    ("seller_type", "Seller type (Individual, Dealer, Trustmark Dealer)"),
    ("transmission", "Transmission type (Manual, Automatic)"),
    ("owner", "Number of previous owners"),
    ("mileage_num", "Fuel efficiency in kmpl (parsed)"),
    ("engine_num", "Engine displacement in CC (parsed)"),
    ("max_power_num", "Maximum power output in bhp (parsed)"),
    ("seats", "Number of seats"),
]

table = doc.add_table(rows=len(var_data), cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = 'Table Grid'

for i, (var, desc) in enumerate(var_data):
    table.cell(i, 0).text = var
    table.cell(i, 1).text = desc
    for j in range(2):
        cell = table.cell(i, j)
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.line_spacing = 1.0
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                if i == 0:
                    run.bold = True

for row in table.rows:
    row.cells[0].width = Cm(4)
    row.cells[1].width = Cm(12)

# ============================================================
# 3. METHODOLOGY
# ============================================================
add_heading_custom("3. Methodology", level=1)

add_heading_custom("3.1 Linear Regression", level=2)

add_body(
    "Multiple linear regression models the relationship between a dependent variable and "
    "multiple independent variables using the equation Y = β₀ + β₁X₁ + β₂X₂ + ... + βₙXₙ + ε, "
    "where Y is the target (selling price), X variables are the features, β coefficients "
    "represent the impact of each feature, and ε is the error term. The model is trained by "
    "minimizing the sum of squared residuals using ordinary least squares."
)

add_heading_custom("3.2 Train-Test Split and Scaling", level=2)

add_body(
    "The dataset was split into training (80%, 6,502 samples) and testing (20%, 1,626 "
    "samples) sets using a fixed random seed for reproducibility. All features were "
    "standardized using StandardScaler to have zero mean and unit variance, which is "
    "important for linear regression with features of different scales."
)

# ============================================================
# 4. RESULTS AND ANALYSIS
# ============================================================
add_heading_custom("4. Results and Analysis", level=1)

add_heading_custom("4.1 Exploratory Data Analysis", level=2)

add_body(
    "Figure 1 shows the distribution of used car prices in the dataset. The distribution "
    "is heavily right-skewed, with most cars priced below 1,000,000 INR and a long tail "
    "of higher-priced vehicles extending to 10,000,000 INR. This skewness is typical of "
    "used car markets, where economy cars dominate the volume but luxury vehicles extend "
    "the price range significantly."
)

fig_paths = [
    ('figures/usedcar_figure1_price_distribution.png', 'Figure 1: Used Car Price Distribution'),
    ('figures/usedcar_figure2_correlation_heatmap.png', 'Figure 2: Feature Correlation Heatmap'),
    ('figures/usedcar_figure3_top_correlations.png', 'Figure 3: Top Features Correlated with Selling Price'),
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
    "Figure 2 presents the correlation heatmap of all numerical variables after encoding. "
    "Strong positive correlations exist between engine_num, max_power_num, and year, indicating "
    "that newer cars tend to have larger engines and higher power outputs. The selling_price "
    "shows the strongest positive correlation with max_power_num and year."
)

add_body(
    "Figure 3 displays the top 8 features most correlated with selling price. The year of "
    "manufacture shows the strongest positive correlation, confirming that newer cars command "
    "higher prices. Engine power (max_power) and displacement (engine_num) also show strong "
    "positive correlations, while km_driven shows a negative correlation as expected."
)

add_heading_custom("4.3 Model Performance", level=2)

add_body(
    "Table 1 summarizes the model's performance. The model achieves a test R² of 0.6979, "
    "meaning approximately 69.8% of the variance in used car prices is explained by the "
    "features. The RMSE of 445,015 INR represents the average prediction error. The close "
    "alignment between training and testing metrics suggests good generalization without "
    "significant overfitting."
)

metrics_data = [
    ("Metric", "Training Set", "Testing Set"),
    ("Mean Squared Error (MSE)", "2.07e+11", "1.98e+11"),
    ("Root Mean Squared Error (RMSE)", "454,554", "445,015"),
    ("Mean Absolute Error (MAE)", "270,854", "268,887"),
    ("R-squared (R²)", "0.6800", "0.6979"),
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
    ('figures/usedcar_figure4_model_metrics.png', 'Figure 4a: R² and 4b: RMSE Comparison'),
    ('figures/usedcar_figure5_predicted_vs_actual.png', 'Figure 5: Predicted vs Actual Selling Price'),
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
    "Figure 4 shows the R² and RMSE values for training and testing. The metrics are "
    "consistent across both sets, confirming no significant overfitting. Figure 5 plots "
    "predicted versus actual prices - points cluster around the diagonal line, though "
    "there is noticeable spread, particularly for higher-priced vehicles, reflecting the "
    "model's limitations in capturing extreme values."
)

fig_paths3 = [
    ('figures/usedcar_figure6_residual_analysis.png', 'Figure 6: Residual Analysis'),
    ('figures/usedcar_figure7_feature_importance.png', 'Figure 7: Top 15 Feature Coefficients'),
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
    "Figure 6 presents the residual analysis. The residual distribution is approximately "
    "normal but shows some right skewness, indicating that the model tends to underestimate "
    "high-value cars. Figure 7 displays the top 15 feature coefficients, showing that "
    "max_power and year have the strongest positive impact on price, while manual transmission "
    "has the strongest negative impact (automatic cars are more expensive)."
)

# ============================================================
# 5. DISCUSSION AND BUSINESS INSIGHTS
# ============================================================
add_heading_custom("5. Discussion and Business Insights", level=1)

add_heading_custom("5.1 Key Findings", level=2)

add_body(
    "The analysis reveals several important insights about the used car market. First, "
    "the year of manufacture is the single strongest predictor of price, confirming that "
    "depreciation is the primary driver of used car values. Each additional year reduces "
    "the car's value significantly, though the relationship is likely non-linear in practice."
)

add_body(
    "Second, engine power (max_power) has the largest positive coefficient, indicating that "
    "performance-oriented vehicles command premium prices. This finding has implications "
    "for dealers and sellers in terms of which vehicles to stock and how to price them."
)

add_body(
    "Third, transmission type is a major factor - manual transmission cars are priced "
    "significantly lower than their automatic counterparts, reflecting market preferences "
    "in the Indian automotive market. Seller type also matters: individual sellers typically "
    "receive lower prices than dealers, possibly reflecting different buyer segments."
)

add_heading_custom("5.2 Model Limitations", level=2)

add_body(
    "The R² of 0.6979 indicates that approximately 30% of price variation remains unexplained. "
    "Several factors could account for this. The model does not include brand-specific effects, "
    "which are known to significantly impact resale value. Luxury brands like Mercedes-Benz and "
    "BMW depreciate differently than mass-market brands like Maruti Suzuki and Hyundai."
)

add_body(
    "Other omitted variables include accident history, service records, cosmetic condition, "
    "regional market differences, and seasonal demand variations. Additionally, the linear "
    "model assumes constant marginal effects, whereas depreciation is typically non-linear - "
    "cars lose value faster in their early years. Future work could explore polynomial features, "
    "interaction terms, or tree-based models to capture these non-linear relationships."
)

# ============================================================
# 6. AI REFLECTION
# ============================================================
add_heading_custom("6. AI Reflection", level=1)

add_heading_custom("6.1 Advantages of AI in Pricing", level=2)

add_body(
    "This project demonstrates how machine learning can provide data-driven pricing insights "
    "for the used car market. Linear regression offers a transparent, interpretable model that "
    "clearly shows how each factor contributes to price. This is particularly valuable in "
    "business contexts where pricing decisions need to be justified and explained to stakeholders."
)

add_body(
    "The ability to process thousands of listings and identify patterns that would be impossible "
    "for a human analyst to detect manually is a key strength of the AI approach. The model can "
    "also be updated continuously as new transaction data becomes available, enabling adaptive "
    "pricing strategies."
)

add_heading_custom("6.2 Limitations and Considerations", level=2)

add_body(
    "Despite its advantages, the model has important limitations. It cannot capture subjective "
    "factors such as the car's aesthetic condition, the negotiation skills of the buyer and "
    "seller, or emotional attachment that might influence prices. The model is also limited by "
    "the quality and completeness of the training data - listings with missing or inaccurate "
    "information reduce prediction accuracy."
)

add_heading_custom("6.3 Learning Outcomes", level=2)

add_body(
    "Through this project, I gained practical experience in the complete data science workflow: "
    "from data acquisition and cleaning to modeling, evaluation, and reporting. Key learning "
    "outcomes include understanding the importance of data preprocessing (parsing text columns, "
    "handling missing values, encoding categorical variables), the value of feature engineering, "
    "and the need to critically interpret model results in the context of domain knowledge."
)

add_body(
    "This project also reinforced the understanding that a model with R² of 0.70 can provide "
    "valuable business insights even if it does not capture all the variation in the data. The "
    "balance between model complexity and interpretability is a key consideration in applied "
    "machine learning."
)

# ============================================================
# 7. CONCLUSION
# ============================================================
add_heading_custom("7. Conclusion", level=1)

add_body(
    "This report presented a comprehensive linear regression analysis of used car prices using "
    "the CarDekho Vehicle Dataset. The model achieved an R² of 0.6979 and RMSE of 445,015 INR, "
    "explaining approximately 70% of price variation. Key factors influencing price include "
    "year of manufacture, engine power, mileage, transmission type, and seller type."
)

add_body(
    "The project demonstrates the practical application of linear regression to a real-world "
    "business problem, highlighting the importance of data preprocessing and feature engineering. "
    "While the model provides valuable pricing insights, it also has limitations that point to "
    "opportunities for future improvement, including the incorporation of brand effects, non-linear "
    "transformations, and additional features such as vehicle condition and market location."
)

# ============================================================
# REFERENCES
# ============================================================
add_heading_custom("References", level=1)

add_body(
    "Kaggle. (2024). Vehicle Dataset from CarDekho. Retrieved from "
    "https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho",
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
output_path = 'Siyu.Zhao24_usedcar.docx'
doc.save(output_path)
print(f"[OK] Report saved to {output_path}")
print(f"[OK] Total paragraphs: {len(doc.paragraphs)}")
print(f"[OK] Total tables: {len(doc.tables)}")
