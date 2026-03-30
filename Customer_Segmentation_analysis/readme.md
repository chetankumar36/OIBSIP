# 🛒 Customer Segmentation Analysis
### Oasis Infobyte Data Analytics Internship — Task 2

---

## 📌 Project Overview

This project performs **Customer Segmentation Analysis** for an e-commerce company using unsupervised machine learning. By analyzing customer behavior and purchase patterns, customers are grouped into distinct segments to enable targeted marketing strategies, improve customer satisfaction, and enhance overall business decision-making.

---

## 🎯 Objectives

- Segment customers based on income and spending behavior across product categories
- Apply **K-Means Clustering** to discover meaningful customer groups
- Visualize segments to extract actionable business insights
- Provide data-driven recommendations for marketing and sales teams

---

## 📂 Project Structure

```
customer-segmentation/
│
├── data/
│   └── ifood_df.csv            # Dataset containing customer info and purchase history
│
├── customer_segmentation.py    # Main analysis script
├── README.md                   # Project documentation
```

---

## 📊 Dataset

**Source:** iFood Customer Dataset (`ifood_df.csv`)

**Key Features Used:**

| Feature            | Description                              |
|--------------------|------------------------------------------|
| `Income`           | Annual household income of the customer  |
| `Recency`          | Days since last purchase                 |
| `MntWines`         | Amount spent on wine products            |
| `MntFruits`        | Amount spent on fruits                   |
| `MntMeatProducts`  | Amount spent on meat products            |
| `MntFishProducts`  | Amount spent on fish products            |
| `MntSweetProducts` | Amount spent on sweet products           |
| `MntGoldProds`     | Amount spent on gold/premium products    |

---

## 🔧 Tech Stack

| Library        | Purpose                              |
|----------------|--------------------------------------|
| `pandas`       | Data loading, cleaning, manipulation |
| `matplotlib`   | Plotting (Elbow curve, scatter plots)|
| `seaborn`      | Enhanced visualizations              |
| `scikit-learn` | K-Means clustering, StandardScaler   |

---

## ⚙️ How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/customer-segmentation.git
cd customer-segmentation
```

### 2. Install Dependencies
```bash
pip install pandas matplotlib seaborn scikit-learn
```

### 3. Add the Dataset
Place `ifood_df.csv` inside the `data/` folder.

### 4. Run the Script
```bash
python customer_segmentation.py
```

---

## 🧪 Workflow

```
Load Data → Clean Data → Select Features → Scale Features
    → Elbow Method → K-Means Clustering → Visualize → Insights
```

### Step-by-Step Breakdown

1. **Data Loading** — Read CSV using `pandas`
2. **Data Cleaning** — Remove duplicates, fill missing values with `0`
3. **Feature Selection** — Pick income, recency, and spending features
4. **Feature Scaling** — Normalize using `StandardScaler` for fair clustering
5. **Elbow Method** — Determine optimal number of clusters (k=4)
6. **K-Means Clustering** — Assign each customer to a cluster
7. **Visualization** — Scatter plot of Income vs Wine Spending by cluster
8. **Insights** — Summarize and interpret cluster characteristics

---

## 📈 Results & Cluster Insights

| Cluster | Profile              | Characteristics                              |
|---------|----------------------|----------------------------------------------|
| 0       | Mid-tier Customers   | Moderate income, moderate spending           |
| 1       | VIP / Premium        | High income, high spending across categories |
| 2       | Budget Customers     | Low income, low spending                     |
| 3       | Mixed Behavior       | Varied income and inconsistent spend pattern |

---

## 💡 Business Recommendations

1. **Cluster 1 (VIP):** Offer exclusive loyalty programs, early product access, and premium bundles.
2. **Cluster 2 (Budget):** Run discount campaigns and value-for-money promotions to increase engagement.
3. **Cluster 0 (Mid-tier):** Upsell through personalized recommendations and seasonal offers.
4. **Cluster 3 (Mixed):** Use A/B testing to identify what drives their purchase decisions.

---

## 📉 Elbow Curve

The Elbow Method was used to identify the optimal number of clusters by plotting **WCSS (Within-Cluster Sum of Squares)** against the number of clusters (1–10). The curve showed a noticeable elbow at **k = 4**, confirming it as the ideal cluster count.

---

## 🙋‍♂️ Author 
Chetan Kumar N K
Oasis Infobyte Data Analytics Intern

---

## 📜 License

This project is developed as part of the **Oasis Infobyte Data Analytics Internship Program** and is intended for educational purposes.