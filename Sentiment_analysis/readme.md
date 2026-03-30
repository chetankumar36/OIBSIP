# 🐦 Twitter Sentiment Analysis

### Oasis Infobyte Data Analytics Internship — Task 4

---

## 📌 Project Overview

This project focuses on building a **Sentiment Analysis model** that classifies tweets into **Positive, Negative, or Neutral** categories using **Natural Language Processing (NLP)** and **Machine Learning** techniques.

The pipeline includes:

* Text preprocessing
* Feature extraction using TF-IDF
* Model training using Naive Bayes
* Evaluation and visualization

---

## 📂 Project Structure

```
Sentiment_analysis/
│
├── data/
│   └── Twitter_Data.csv
│
├── sentiment_analysis.py
└── README.md
```

---

## 📊 Dataset Description

**File:** `Twitter_Data.csv`

| Column     | Description                                                |
| ---------- | ---------------------------------------------------------- |
| clean_text | Preprocessed tweet text                                    |
| category   | Sentiment label (-1 = Negative, 0 = Neutral, 1 = Positive) |

---

## 🔧 Technologies Used

* Python
* Pandas
* Scikit-learn
* Matplotlib
* Seaborn
* Regex (re module)

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/your-username/sentiment-analysis.git
cd sentiment-analysis
```

### 2. Install Dependencies

```
pip install pandas scikit-learn matplotlib seaborn
```

### 3. Add Dataset

Place `Twitter_Data.csv` inside the `data/` folder.

### 4. Run Project

```
python sentiment_analysis.py
```

---

## 🧪 Workflow

```
Load Data → Clean Text → TF-IDF Vectorization  
→ Train/Test Split → Train Model  
→ Prediction → Evaluation → Visualization
```

---

## 🔍 Key Steps

### 🔹 Data Cleaning

* Removed missing values
* Converted text to lowercase
* Removed special characters using regex

### 🔹 Feature Engineering

* Applied **TF-IDF Vectorization** (max 5000 features)

### 🔹 Model Training

* Used **Multinomial Naive Bayes**

### 🔹 Evaluation

* Accuracy Score
* Classification Report
* Confusion Matrix

---

## 📈 Visualizations

| Graph            | Description                    |
| ---------------- | ------------------------------ |
| Confusion Matrix | Model prediction performance   |
| Bar Chart        | Sentiment distribution         |
| Top Words        | Most frequent words in dataset |
| Pie Chart        | Percentage of sentiments       |

---

## 🎯 Model Performance

* Algorithm: **Multinomial Naive Bayes**
* Feature Extraction: **TF-IDF**

Example Output:

```
Accuracy: 0.85

Classification Report:
              precision    recall  f1-score
Negative         0.83      0.80      0.81
Neutral          0.78      0.75      0.76
Positive         0.88      0.90      0.89
```

---

## 🔮 Sample Prediction

```
Input: "This product is amazing and I love it"
Output: Positive (1)
```

---

## 💡 Insights

* High-frequency words help identify sentiment patterns
* Positive tweets dominate in certain datasets
* Model performs well for general sentiment classification

---

## 📌 Conclusion

This project demonstrates how NLP and machine learning can be used to analyze public sentiment. It provides a foundation for real-world applications such as:

* Customer feedback analysis
* Social media monitoring
* Brand sentiment tracking

---

## 👨‍💻 Author

**Chetan Kumar N K**
Data Analytics Intern — Oasis Infobyte

---

## 🚀 Future Improvements

* Use deep learning models (LSTM, BERT)
* Handle class imbalance
* Deploy as a web application

---

## 📜 License

This project is developed for educational purposes under the Oasis Infobyte Internship program.
