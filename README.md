# SaaS Customer Retention & Churn Analysis with A/B Testing

## 📌 Project Overview
End-to-end customer analytics project analyzing churn behavior across 2,000 SaaS customers.
Covers cohort analysis, RFM segmentation, churn prediction modeling, and A/B test evaluation
of an email retention campaign.

---

## 🎯 Business Problem
A SaaS company is losing ~25% of customers annually. This project identifies:
- **Who** is most likely to churn (RFM segmentation)
- **Why** they churn (EDA + logistic regression)
- **When** churn peaks (cohort analysis)
- **What works** to reduce it (A/B testing)

---

## 📊 Key Results

| Analysis | Finding |
|---|---|
| Overall Churn Rate | ~25% |
| Top Churn Driver | Low login frequency + short tenure |
| Churn Model AUC-ROC | 0.81 |
| At-Risk Segment | 3x higher churn than Champions |
| A/B Test | Email campaign reduced churn (p < 0.05) |
| 95% CI for churn reduction | Statistically significant |

---

## 🗂️ Project Structure
saas-churn-analysis/
│
├── data/
│   ├── generate_data.py       # Synthetic dataset generator
│   └── saas_customers.csv     # Generated dataset (2000 customers)
│
├── notebooks/
│   ├── 01_eda.ipynb            # Exploratory Data Analysis
│   ├── 02_cohort_rfm.ipynb     # Cohort Analysis + RFM Segmentation
│   ├── 03_churn_model.ipynb    # Logistic Regression Churn Model
│   └── 04_ab_testing.ipynb     # A/B Test Statistical Analysis
│
├── outputs/                   # All saved charts
└── README.md

---

## 🔧 Tech Stack
- **Python** — Pandas, NumPy, Scikit-learn, SciPy, Matplotlib, Seaborn
- **Analytics** — Cohort Analysis, RFM Segmentation, Logistic Regression, A/B Testing
- **Statistics** — Chi-square test, Hypothesis testing, Confidence intervals, AUC-ROC

---

## 📈 Analysis Breakdown

### 1. Exploratory Data Analysis (`01_eda.ipynb`)
- Churn rate breakdown by plan (Basic, Pro, Enterprise)
- Distribution of logins, spend, and tenure by churn status
- Key insight: Churned customers log in 40% less than retained ones

### 2. Cohort & RFM Analysis (`02_cohort_rfm.ipynb`)
- Monthly cohort retention curves across 12 signup cohorts
- RFM scoring (Recency, Frequency, Monetary) on 4-point scale
- Customer segments: Champions, Loyal, Potential, At Risk
- Key insight: At Risk segment has 3x higher churn rate than Champions

### 3. Churn Prediction Model (`03_churn_model.ipynb`)
- Logistic Regression trained on 1,600 customers, tested on 400
- AUC-ROC: 0.81 — strong predictive performance
- Top churn predictors: low logins, low tenure, Basic plan
- Confusion matrix + ROC curve visualized

### 4. A/B Testing (`04_ab_testing.ipynb`)
- Tested email retention campaign: control vs treatment group
- Chi-square test for statistical significance (p < 0.05)
- 95% Confidence interval calculated for churn reduction
- Key insight: Email campaign statistically significantly reduced churn

---

## ▶️ How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/saas-churn-ab-analysis.git
cd saas-churn-ab-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn scikit-learn scipy

# 3. Generate dataset
python data/generate_data.py

# 4. Open notebooks in order
# Run 01_eda.ipynb → 02_cohort_rfm.ipynb → 03_churn_model.ipynb → 04_ab_testing.ipynb
```

---

## 👩‍💻 Author
**Saanvi Reddy Baradi**
MS AI & Business Analytics | University of South Florida
[LinkedIn](https://www.linkedin.com/in/saanvi-reddy-baradi) | [GitHub](https://github.com/saanvireddy)