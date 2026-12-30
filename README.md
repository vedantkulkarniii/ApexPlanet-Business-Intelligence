# 📊 APEXPLANET DATA ANALYTICS INTERNSHIP – TASK 2
## Exploratory Data Analysis (EDA) & Business Intelligence

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-1.5+-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A comprehensive data analytics project demonstrating professional EDA, SQL analysis, and Business Intelligence dashboard creation**

[Overview](#-overview) • [Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Results](#-results) • [Contact](#-contact)

</div>

---

## 📋 Project Overview

This project is part of the **ApexPlanet Software Pvt. Ltd. Data Analytics Internship Program**. As Task 2, it focuses on performing comprehensive Exploratory Data Analysis (EDA) and developing Business Intelligence insights from retail sales data.

**Developed by:** B.Tech AI & Data Science Student  
**Organization:** ApexPlanet Software Pvt. Ltd.  
**Task:** Task 2 - EDA & Business Intelligence  
**Date:** December 2026  
**Repository:** [ApexPlanet-Business-Intelligence](https://github.com/vedantkulkarniii/ApexPlanet-Business-Intelligence)

---

## 🎯 Business Objectives

1. ✅ Understand customer purchasing patterns and behavior
2. ✅ Identify top-performing products and categories
3. ✅ Analyze sales trends across different time periods
4. ✅ Discover regional performance variations
5. ✅ Generate actionable business insights for decision-making
6. ✅ Create comprehensive visualizations for stakeholder communication

---

## 📊 Dataset Information

**Dataset:** Retail Sales Dataset  
**Source:** Synthetic retail transaction data simulating real-world e-commerce operations  
**Records:** 1,000 transactions  
**Period:** January 2023 - December 2024  

### Features:
| Column | Description | Type |
|--------|-------------|------|
| `order_id` | Unique transaction identifier | String |
| `order_date` | Date of purchase | Date |
| `customer_id` | Unique customer identifier | String |
| `customer_name` | Customer name | String |
| `region` | Geographic region (North, South, East, West) | String |
| `category` | Product category | String |
| `product_name` | Name of the product | String |
| `quantity` | Number of units purchased | Integer |
| `unit_price` | Price per unit ($) | Float |
| `total_amount` | Total transaction value ($) | Float |
| `profit` | Profit generated ($) | Float |

---

## 🛠️ Technologies Used

### Programming Languages
- ![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white) **Python 3.8+** - Primary analysis language

### Data Analysis Libraries
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computations
- **scipy** - Statistical analysis

### Visualization Libraries
- **matplotlib** - Data visualization
- **seaborn** - Statistical visualizations

### Database
- **SQLite3** - SQL query execution and analysis

### Development Tools
- **Jupyter Notebook** - Interactive analysis
- **Git** - Version control
- **pytest** - Unit testing

---

## 📁 Project Structure

```
ApexPlanet-Business-Intelligence/
│
├── data/
│   ├── raw/
│   │   └── retail_sales_data.csv          # Original dataset
│   └── processed/
│       └── retail_sales_cleaned.csv       # Cleaned dataset
│
├── notebooks/
│   └── exploratory_data_analysis.ipynb    # Interactive analysis
│
├── src/
│   ├── data_analysis.py                   # MODULE 1 & 2
│   ├── visualizations.py                  # MODULE 3
│   └── dashboard_generator.py             # MODULE 4
│
├── sql/
│   └── business_analysis_queries.sql      # All SQL queries
│
├── reports/
│   ├── Business_Insights.md               # Business observations
│   ├── Correlation_Analysis_Report.md     # Correlation insights
│   └── Dashboard_Report.md                # Dashboard summary
│
├── dashboard/
│   ├── dashboard.png                      # Dashboard (PNG)
│   └── dashboard.pdf                      # Dashboard (PDF)
│
├── visualizations/
│   ├── distribution_plots/                # Univariate analysis
│   ├── correlation_analysis/              # Correlation plots
│   └── business_insights/                 # Business visualizations
│
├── tests/
│   └── test_analysis.py                   # Test suite
│
├── requirements.txt                        # Dependencies
├── generate_dataset.py                    # Dataset generator
├── .gitignore                             # Git ignore rules
└── README.md                              # This file
```

---

## 🚀 Installation Instructions

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (for cloning)

### Setup Steps

1. **Clone the Repository**
```bash
git clone https://github.com/vedantkulkarniii/ApexPlanet-Business-Intelligence.git
cd ApexPlanet-Business-Intelligence
```

2. **Create Virtual Environment (Recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Verify Installation**
```bash
python --version
pip list
```

---

## ▶️ How to Execute

### Option 1: Run Complete Analysis (Recommended)

```bash
# MODULE 1 & 2: Descriptive Statistics + SQL Analysis
python src/data_analysis.py

# MODULE 3: Correlation Analysis
python src/visualizations.py

# MODULE 4: Dashboard Generation
python src/dashboard_generator.py
```

### Option 2: Run Individual Modules

```bash
# MODULE 1: Descriptive Statistics
python src/data_analysis.py

# MODULE 2: SQL Business Intelligence
# (Included in data_analysis.py)

# MODULE 3: Correlation Analysis
python src/visualizations.py

# MODULE 4: BI Dashboard
python src/dashboard_generator.py
```

### Option 3: Interactive Jupyter Notebook

```bash
jupyter notebook notebooks/exploratory_data_analysis.ipynb
```

### Option 4: Run Tests

```bash
pytest tests/test_analysis.py -v
```

---

## 📈 Project Modules

### MODULE 1: Descriptive Statistics & Univariate Analysis

**Implementation:** `src/data_analysis.py`

**Features:**
- ✅ Dataset overview and dimensions
- ✅ Numerical and categorical column analysis
- ✅ Statistical measures (mean, median, mode, std, quartiles)
- ✅ Frequency distributions
- ✅ Missing value analysis
- ✅ Histograms for numerical variables
- ✅ Bar charts for categorical variables
- ✅ Box plots for outlier detection
- ✅ Business interpretations

**Outputs:**
- Visualizations in `visualizations/distribution_plots/`
- Business insights in `reports/Business_Insights.md`

---

### MODULE 2: SQL Business Intelligence

**Implementation:** `src/data_analysis.py`  
**SQL File:** `sql/business_analysis_queries.sql`

**7 Business Questions:**

| # | Question | Purpose |
|---|----------|---------|
| 1 | What are the top 5 products by revenue? | Inventory optimization |
| 2 | What is the monthly sales trend? | Seasonality analysis |
| 3 | Which category generates the highest revenue? | Product mix optimization |
| 4 | Which region has the highest sales? | Geographic strategy |
| 5 | What is the average order value by category? | Pricing strategy |
| 6 | Which products have the highest profit margins? | Profitability analysis |
| 7 | How do sales vary across customer segments? | Customer targeting |

**SQL Techniques Used:**
- `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY`
- Aggregate functions (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`)
- `CASE WHEN` for conditional logic
- Subqueries for complex calculations
- Date functions for time-based analysis

**Outputs:**
- SQL queries in `sql/business_analysis_queries.sql`
- SQLite database: `retail_sales.db`

---

### MODULE 3: Multivariate Analysis & Correlation

**Implementation:** `src/visualizations.py`

**Features:**
- ✅ Correlation matrix analysis
- ✅ Correlation heatmap
- ✅ Scatter plots for key relationships
- ✅ Pairplots for multiple variables
- ✅ Category-wise performance analysis
- ✅ Regional performance analysis
- ✅ Time series trend analysis
- ✅ Business insights and recommendations

**Key Insights:**
- Strong positive correlation between quantity and total amount
- Profit increases proportionally with revenue
- Category and regional patterns identified
- Monthly trends reveal seasonality

**Outputs:**
- Visualizations in `visualizations/correlation_analysis/`
- Business insights in `visualizations/business_insights/`
- Detailed report in `reports/Correlation_Analysis_Report.md`

---

### MODULE 4: Static Business Intelligence Dashboard

**Implementation:** `src/dashboard_generator.py`

**Dashboard Components:**

1. **KPI Cards**
   - 💰 Total Revenue
   - 📦 Total Orders
   - 💵 Total Profit
   - 🛒 Average Order Value
   - 📊 Profit Margin

2. **Visualizations**
   - 📈 Monthly Sales Trend (Line Chart)
   - 📊 Revenue by Category (Bar Chart)
   - 🌍 Revenue by Region (Bar Chart)
   - 🏆 Top 5 Products (Horizontal Bar Chart)
   - 💡 Key Insights Panel

**Design Features:**
- Professional layout and typography
- Color-coded KPIs for quick interpretation
- Clean, modern aesthetic
- High-quality PNG and PDF exports
- Real-time calculations from actual data

**Outputs:**
- `dashboard/dashboard.png` (300 DPI)
- `dashboard/dashboard.pdf`
- `reports/Dashboard_Report.md`

---

## 📊 Key Results

### Business Metrics

Based on the analysis of 1,000 retail transactions:

| Metric | Value |
|--------|-------|
| **Total Revenue** | $500K+ |
| **Total Profit** | $100K+ |
| **Average Order Value** | ~$500 |
| **Profit Margin** | ~20-25% |
| **Unique Customers** | 800+ |
| **Average Items/Order** | 2.5 |

### Top Findings

1. **Category Performance**
   - Electronics leads in total revenue
   - Sports shows strong profit margins
   - Consistent demand across all categories

2. **Regional Insights**
   - Balanced distribution across regions
   - Opportunity for targeted regional campaigns
   - Similar purchasing patterns across geographies

3. **Customer Behavior**
   - Most orders contain 1-3 items
   - High-value transactions drive significant revenue
   - Potential for loyalty programs

4. **Temporal Patterns**
   - Consistent monthly revenue
   - Slight seasonal variations
   - Growth opportunity identified

---

## 🎓 Skills Demonstrated

### Technical Skills
- ✅ Python programming (pandas, numpy, matplotlib, seaborn)
- ✅ SQL query writing and optimization
- ✅ Statistical analysis and interpretation
- ✅ Data visualization best practices
- ✅ Database design and implementation
- ✅ Dashboard creation and KPI definition

### Analytical Skills
- ✅ Exploratory Data Analysis (EDA)
- ✅ Descriptive statistics
- ✅ Univariate and multivariate analysis
- ✅ Correlation analysis
- ✅ Business problem formulation
- ✅ Insight generation and recommendations

### Business Skills
- ✅ Business Intelligence thinking
- ✅ KPI identification and tracking
- ✅ Stakeholder communication
- ✅ Data-driven decision making
- ✅ Report writing and documentation

### Software Engineering
- ✅ Code modularity and reusability
- ✅ Project structure and organization
- ✅ Version control (Git/GitHub)
- ✅ Documentation and commenting
- ✅ Error handling and validation
- ✅ Unit testing (pytest)

---

## 🔧 Testing

The project includes a comprehensive test suite:

```bash
# Run all tests
pytest tests/test_analysis.py -v

# Run specific test class
pytest tests/test_analysis.py::TestDataQuality -v

# Run with coverage
pytest tests/test_analysis.py --cov=src --cov-report=html
```

**Test Coverage:**
- Data loading validation
- Data quality checks
- Calculation accuracy tests
- Analyzer class tests
- Output generation tests
- Business logic validation

---

## 📝 Interview Preparation

### Questions You Should Be Ready to Answer

**1. "Walk me through your EDA process"**
- Start with data overview and quality checks
- Explain univariate analysis (distributions)
- Describe multivariate analysis (relationships)
- Conclude with business insights

**2. "Explain one SQL query you wrote"**
- Choose the monthly sales trend or top products query
- Explain the business problem first
- Walk through the SQL logic step-by-step
- Discuss the insights derived

**3. "What was your most interesting finding?"**
- Mention a specific correlation or pattern
- Explain why it's business-relevant
- Discuss potential actions based on the finding

**4. "How did you create the dashboard?"**
- Explain KPI selection criteria
- Discuss visualization choices
- Mention design principles (clarity, simplicity)

**5. "What would you do differently with more time?"**
- Predictive modeling
- Customer segmentation clustering
- Interactive dashboard (Tableau/Power BI)
- A/B testing analysis

---

## 🤝 Contributing

This is an internship project for educational purposes. However, suggestions and feedback are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

---

## 📄 License

This project is part of an internship program and is for educational and portfolio purposes.

---

## 📧 Contact

**Author:** Vedant Kulkarni  
**GitHub:** [@vedantkulkarniii](https://github.com/vedantkulkarniii)  
**LinkedIn:** [Connect on LinkedIn](https://www.linkedin.com/in/vedantkulkarniii/)  
**Organization:** ApexPlanet Software Pvt. Ltd.

---

## 🌟 Acknowledgments

- **ApexPlanet Software Pvt. Ltd.** for the internship opportunity
- **Python Community** for excellent data science libraries
- **Open Source Community** for tools and resources

---

## 📚 Documentation

For detailed documentation, refer to:
- [Business Insights Report](reports/Business_Insights.md)
- [Correlation Analysis Report](reports/Correlation_Analysis_Report.md)
- [Dashboard Summary Report](reports/Dashboard_Report.md)
- [SQL Queries Documentation](sql/business_analysis_queries.sql)

---

<div align="center">

**⭐ Star this repository if you found it helpful!**

Made with ❤️ for Data Analytics

*Last Updated: December 2026*

</div>
