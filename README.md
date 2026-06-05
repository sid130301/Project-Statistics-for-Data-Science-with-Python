# Boston Housing Data Analysis

## Managerial Insights

### Task 1: Familiarize Yourself with the Dataset
The dataset contains 506 rows and 14 columns of numeric data. Historically, this dataset contains **zero missing values** and **zero duplicate rows**, making it clean and ready for analysis. The correlation matrix provides an early hint that lower socio-economic status (`lstat`) and higher pupil-teacher ratios (`ptratio`) are strongly negatively correlated with home values (`medv`).

### Task 2: Generate Descriptive Statistics and Visualizations
* **MEDV Boxplot:** The median home value hovers around $21,000 (in 1970s dollars). There are several high-value outliers clustered near the $50,000 cap. 
* **CHAS Bar Plot:** The vast majority of properties are *not* bounded by the Charles River. 
* **AGE vs. MEDV:** Newer properties (proportion of old units <= 35) tend to have noticeably higher median values compared to neighborhoods dominated by properties older than 70 years.
* **NOX vs. INDUS:** There is a clear visual upward trend; as the proportion of non-retail (industrial) business acres increases, so does the concentration of nitric oxide air pollution.
* **PTRATIO:** Schools in these areas are heavily skewed toward higher pupil-teacher ratios, peaking notably around 20-21 students per teacher.

### Task 3: Apply Statistical Tests
* **Does the Charles River matter? (Levene & T-test):** **Yes.** There is a statistically significant difference in property values. Homes bounded by the Charles River are valued significantly higher.
* **Do older neighborhoods affect home value? (ANOVA):** **Yes.** There is a statistically significant difference in median values across the three age groups. Neighborhoods with a high proportion of older, pre-1940 structures suffer from depressed median property values.
* **Are industrial zones causing pollution? (Pearson Correlation):** There is a **strong, significant positive relationship** between industrial zoning and air pollution. If the agency is looking into public health or green initiatives, industrial zones (INDUS) are the primary targets for NOX reduction.
* **Does distance to employment centers affect value? (Linear Regression):** For every one-unit increase in weighted distance to Boston's employment centers, the median value of a home *increases* by roughly $1,090. However, distance alone is a weak predictor of a home's overall value (R-squared ~6%).
