# 🛍️ Exploratory Data Analysis on Retail Sales
### Oasis Infobyte Data Analytics Internship — Task 1

---

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA)** on a retail sales dataset to uncover patterns, trends, and customer behavior insights. The analysis covers descriptive statistics, time series trends, customer demographics, and product performance — all communicated through rich visualizations to support data-driven business decisions.

---

## 🎯 Objectives

- Load, clean, and explore a retail sales dataset
- Calculate descriptive statistics to understand sales distribution
- Analyze sales trends over time using time series techniques
- Examine customer demographics and purchasing behavior
- Visualize findings using bar charts, histograms, scatter plots, and more
- Provide actionable recommendations for the retail business

---

## 📂 Project Structure

```
retail-sales-eda/
│
├── data/
│   └── retail_sales_dataset.csv      # Raw retail sales dataset
│
├── retail_sales_eda.py               # Main EDA script       
└── README.md                         # Project documentation
```

---

## 📊 Dataset

**Source:** Retail Sales Dataset (`retail_sales_dataset.csv`)

**Key Columns:**

| Column             | Description                                      |
|--------------------|--------------------------------------------------|
| `Transaction ID`   | Unique identifier for each sale                  |
| `Date`             | Date of the transaction                          |
| `Customer ID`      | Unique identifier for each customer              |
| `Gender`           | Gender of the customer                           |
| `Age`              | Age of the customer                              |
| `Product Category` | Category of the product purchased                |
| `Quantity`         | Number of units purchased                        |
| `Price per Unit`   | Unit price of the product                        |
| `Total Amount`     | Total transaction value (Quantity × Price)       |

---

## 🔧 Tech Stack

| Library      | Purpose                                        |
|--------------|------------------------------------------------|
| `pandas`     | Data loading, cleaning, and manipulation       |
| `matplotlib` | Core plotting (histograms, scatter plots)      |
| `seaborn`    | Enhanced statistical visualizations            |

---

## ⚙️ How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/retail-sales-eda.git
cd retail-sales-eda
```

### 2. Install Dependencies
```bash
pip install pandas matplotlib seaborn
```

### 3. Add the Dataset
Place `retail_sales_dataset.csv` inside the `data/` folder.

### 4. Run the Script
```bash
python retail_sales_eda.py
```

The processed dataset will be saved as `retail_sales_processed.csv` in the root directory.

---

## 🧪 Analysis Workflow

```
Load Data → Inspect Structure → Handle Missing Values
    → Descriptive Statistics → Visualizations → Insights & Recommendations
```

### Step-by-Step Breakdown

1. **Data Loading** — Read CSV using `pandas`, preview with `.head()`
2. **Data Inspection** — Check structure with `.info()`, summary with `.describe()`
3. **Missing Value Check** — Identify and handle nulls via `.isnull().sum()`
4. **Descriptive Statistics** — Total revenue, average sale, highest transaction value
5. **Visualization** — Four core charts covering categories, amounts, gender, and age
6. **Export** — Save cleaned dataset to `retail_sales_processed.csv`

---

## 📈 Visualizations Included

| # | Chart Type   | Variables              | Purpose                                        |
|---|--------------|------------------------|------------------------------------------------|
| 1 | Count Plot   | Product Category       | Identify best-selling product categories       |
| 2 | Histogram    | Total Amount           | Understand purchase amount distribution        |
| 3 | Count Plot   | Gender                 | Analyze gender-based purchasing patterns       |
| 4 | Scatter Plot | Age vs Total Amount    | Explore relationship between age and spending  |

---

## 📉 Key Sales Metrics

The script prints the following summary metrics at runtime:

- **Total Revenue** — Sum of all transaction amounts
- **Average Purchase Amount** — Mean spend per transaction
- **Highest Purchase Amount** — Maximum single transaction value

---

## 💡 Insights & Recommendations

Based on the EDA findings:

1. **Product Focus** — Identify and stock more of the top-selling categories to maximize revenue.
2. **Gender Targeting** — Tailor marketing campaigns based on the gender purchase distribution observed.
3. **Age-Based Segmentation** — Offer age-specific promotions; younger and older segments may respond differently to pricing and product types.
4. **High-Value Transactions** — Investigate what drives large purchases (product type, season, demographics) and replicate those conditions.
5. **Time Series Opportunity** — Extending the analysis with monthly or weekly trend plots can reveal seasonality and peak periods for smarter inventory planning.

---

## 🙋‍♂️ Author

**Chetan kumar N k**
Oasis Infobyte Data Analytics Intern

---

## 📜 License

This project is developed as part of the **Oasis Infobyte Data Analytics Internship Program** and is intended for educational purposes only.