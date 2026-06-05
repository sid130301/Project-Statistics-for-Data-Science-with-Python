import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import statsmodels.api as sm

# Load dataset
url = "https://raw.githubusercontent.com/selva86/datasets/master/BostonHousing.csv"
df = pd.read_csv(url)

print("--- First 5 Rows ---")
print(df.head())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

print("\n--- Correlation Matrix ---")
print(df.corr()['medv'].sort_values(ascending=False))

print("\n--- Descriptive Statistics ---")
print(df.describe())

sns.set_theme(style="whitegrid")

# 2. Boxplot for MEDV
plt.figure(figsize=(8, 5))
sns.boxplot(y=df['medv'], color='skyblue')
plt.title('Distribution of Median Home Values (MEDV)')
plt.ylabel('Median Value (in $1000s)')
plt.show()

# 3. Bar plot for CHAS (Charles River)
plt.figure(figsize=(8, 5))
sns.countplot(x=df['chas'], palette='Set2')
plt.title('Count of Homes Bounded by Charles River (0 = No, 1 = Yes)')
plt.xlabel('Bounded by River')
plt.ylabel('Count')
plt.show()

# 4. Discretize AGE and create a Boxplot
df['age_group'] = pd.cut(df['age'], bins=[0, 35, 70, 150], labels=['<=35 years', '35-70 years', '>70 years'])
plt.figure(figsize=(10, 6))
sns.boxplot(x='age_group', y='medv', data=df, palette='Pastel1')
plt.title('Median Home Values by Age of Property')
plt.xlabel('Age Proportion Group')
plt.ylabel('Median Value (in $1000s)')
plt.show()

# 5. Scatter plot: NOX vs INDUS
plt.figure(figsize=(10, 6))
sns.scatterplot(x='indus', y='nox', data=df, alpha=0.7)
plt.title('Nitric Oxide Concentration vs. Non-Retail Business Acres')
plt.xlabel('Proportion of Non-Retail Business Acres (INDUS)')
plt.ylabel('Nitric Oxide Concentration (NOX)')
plt.show()

# 6. Histogram for PTRATIO
plt.figure(figsize=(8, 5))
sns.histplot(df['ptratio'], bins=15, kde=True, color='coral')
plt.title('Distribution of Pupil-Teacher Ratio (PTRATIO)')
plt.xlabel('Pupil-Teacher Ratio')
plt.ylabel('Frequency')
plt.show()

# Statistical Tests
stat_levene, p_levene = stats.levene(df[df['chas'] == 1]['medv'], df[df['chas'] == 0]['medv'])
print(f"Levene's Test p-value: {p_levene:.4f}")

stat_ttest, p_ttest = stats.ttest_ind(df[df['chas'] == 1]['medv'], df[df['chas'] == 0]['medv'], equal_var=(p_levene >= 0.05))
print(f"T-test p-value: {p_ttest:.4f}")

group1 = df[df['age_group'] == '<=35 years']['medv']
group2 = df[df['age_group'] == '35-70 years']['medv']
group3 = df[df['age_group'] == '>70 years']['medv']
stat_anova, p_anova = stats.f_oneway(group1, group2, group3)
print(f"ANOVA p-value: {p_anova:.4f}")

corr_coef, p_pearson = stats.pearsonr(df['nox'], df['indus'])
print(f"Pearson Correlation: {corr_coef:.4f}, p-value: {p_pearson:.4f}")

X = sm.add_constant(df['dis'])
y = df['medv']
model = sm.OLS(y, X).fit()
print("\n--- Linear Regression Results ---")
print(model.summary())
