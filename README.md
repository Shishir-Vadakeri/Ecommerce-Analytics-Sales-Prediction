# 🛒 E-Commerce Analytics & Sales Prediction

An end-to-end Data Science project that analyzes e-commerce sales data, extracts business insights using Python and SQL, visualizes key metrics using Power BI, and predicts revenue using Machine Learning.

The project also includes an interactive Streamlit web application where users can enter customer, product, pricing, and market details to predict expected revenue.

---

# 📌 Project Overview

E-commerce businesses generate large amounts of transactional and customer data. This project analyzes e-commerce sales data to understand sales patterns, customer behavior, product performance, pricing impact, and market conditions.

The project follows a complete data science workflow:

- Data Cleaning
- Exploratory Data Analysis
- SQL Analysis
- Power BI Dashboard Development
- Machine Learning Revenue Prediction
- Model Evaluation
- Interactive Streamlit Application

---

# 🎯 Business Objective

The main objectives of this project are:

- Analyze e-commerce sales performance.
- Identify important factors influencing revenue.
- Understand customer and product patterns.
- Analyze the impact of pricing and discounts.
- Compare revenue across categories, zones, and sales events.
- Build Machine Learning models to predict revenue.
- Compare multiple regression models.
- Develop an interactive application for revenue prediction.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and Machine Learning |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database and SQL analysis |
| Power BI | Interactive business dashboard |
| Scikit-learn | Machine Learning |
| Joblib | Saving trained models |
| Streamlit | Interactive web application |
| GitHub | Project version control and portfolio |

---

# 📂 Project Structure

```text
Data-science/
│
├── .vscode/
│
├── App/
│   └── app.py
│
├── Dashboard/
│   └── Shishir.pbix
│
├── data/
│   ├── raw/
│   │   └── E_Commerce.csv
│   │
│   └── processed/
│       ├── cleaned_ecommerce.csv
│       └── ecommerce_sql.csv
│
├── Images/
│   ├── actual_vs_predicted_revenue.png
│   ├── correlation_heatmap.png
│   ├── dashboard_overview.png
│   ├── monthly_revenue_trend.png
│   └── revenue_by_category.png
│
├── Models/
│   ├── feature_names.pkl
│   ├── label_encoders.pkl
│   └── sales_prediction_model.pkl
│
├── Notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_sales_prediction.ipynb
│
├── SQL/
│   ├── analysis_queries.sql
│   └── database_schema.sql
│
├── .gitignore
├── README.md
└── Requirements.txt
```

---

# 📊 Power BI Dashboard

The Power BI dashboard provides an interactive overview of e-commerce sales performance, including total revenue, total orders, total units sold, Average Order Value (AOV), and revenue analysis across categories, states, zones, customer segments, and sales events.

![Power BI Dashboard](Images/dashboard_overview.png)

---

# 📈 Exploratory Data Analysis

The dataset was explored using Python, Pandas, Matplotlib, and Seaborn to identify patterns, relationships, and important factors influencing revenue.

## Correlation Heatmap

![Correlation Heatmap](Images/correlation_heatmap.png)

## Revenue by Category

![Revenue by Category](Images/revenue_by_category.png)

## Monthly Revenue Trend

![Monthly Revenue Trend](Images/monthly_revenue_trend.png)

---

# 🤖 Machine Learning Revenue Prediction

Machine Learning models were developed to predict e-commerce revenue based on customer, product, pricing, sales event, competition, and inventory-related features.

The models were evaluated using regression performance metrics to compare predicted revenue with actual revenue.

## Actual vs Predicted Revenue

![Actual vs Predicted Revenue](Images/actual_vs_predicted_revenue.png)

---

# 💡 Key Insights

- Revenue varies significantly across different product categories.
- Sales performance differs across states and geographical zones.
- Sales events have a noticeable impact on revenue.
- Pricing and discount strategies influence customer purchasing behavior.
- Customer demographics provide useful insights into sales patterns.
- Machine Learning can be used to estimate expected revenue based on multiple business factors.

---

# 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
```

### 2. Navigate to the project folder

```bash
cd YOUR_REPOSITORY_NAME
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r Requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run App/app.py
```

---

# 👤 Author

**Shishir Vadakeri**

Computer Science Engineering Student | Aspiring Data Analyst / Data Scientist

---

⭐ If you found this project useful, feel free to star the repository!