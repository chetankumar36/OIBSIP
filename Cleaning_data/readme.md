# 🧹 Data Cleaning Project
### Oasis Infobyte Data Analytics Internship — Task 3
**Author: Chetan Kumar N K**

---

## 📌 Project Overview

This project performs **Data Cleaning** on two real-world datasets — Airbnb NYC 2019 and YouTube Trending Videos. The goal is to handle missing values, remove duplicates, fix data types, standardize text, and cap outliers to produce clean, analysis-ready datasets.

---

## 📂 Project Structure

```
Cleaning Data/
│
├── data/
│   ├── AB_NYC_2019.csv               # Airbnb NYC raw dataset
│   ├── CAvideos.csv / USvideos.csv   # YouTube trending (per country)
│   ├── CA_category_id.json ...       # Category mapping JSONs
│   ├── cleaned_airbnb.csv            # Output: cleaned Airbnb data
│   └── cleaned_youtube.csv           # Output: cleaned YouTube data
│
├── cleaning_data.py                  # Main cleaning script
└── README.md                         # Project documentation
```

---

## 📊 Datasets

### 🏠 Dataset 1 — Airbnb NYC 2019 (`AB_NYC_2019.csv`)

| Column | Description |
|---|---|
| `name` | Listing title |
| `host_name` | Host's name |
| `neighbourhood_group` | NYC borough |
| `room_type` | Type of room |
| `price` | Price per night ($) |
| `minimum_nights` | Minimum stay required |
| `number_of_reviews` | Total reviews |
| `last_review` | Date of last review |
| `reviews_per_month` | Average monthly reviews |
| `availability_365` | Days available per year |

### 🎬 Dataset 2 — YouTube Trending Videos (10 Countries)

Countries: `CA`, `DE`, `FR`, `GB`, `IN`, `JP`, `KR`, `MX`, `RU`, `US`

| Column | Description |
|---|---|
| `video_id` | Unique video ID |
| `trending_date` | Date video trended |
| `title` | Video title |
| `channel_title` | Channel name |
| `category_id` | Numeric category ID |
| `category_name` | Mapped from JSON file |
| `views / likes / dislikes` | Engagement metrics |
| `comment_count` | Number of comments |
| `country` | Country code (added) |

---

## 🔧 Tech Stack

| Library | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, manipulation |
| `numpy` | Numerical operations |
| `matplotlib` | Box plot visualizations |
| `json` / `os` | Parse category JSONs, file handling |

---

## ⚙️ How to Run

```bash
# 1. Clone the repo
git clone https://github.com/your-username/data-cleaning.git
cd data-cleaning

# 2. Install dependencies
pip install pandas numpy matplotlib

# 3. Run the script
python cleaning_data.py
```

Output files are saved inside the `data/` folder.

---

## 🧪 Cleaning Steps Applied

| Step | Airbnb | YouTube |
|---|---|---|
| Remove Duplicates | ✅ | ✅ |
| Fill Missing Values | name, host_name, last_review, reviews_per_month | description, category_name, numeric cols |
| Fix Data Types | last_review → datetime, id → string | trending_date, publish_time → datetime |
| Standardize Text | Title Case on 5 columns | Strip whitespace on title, channel, tags |
| Remove Invalid Rows | price=0, minimum_nights>365 | video_error=True, views<0 |
| Cap Outliers (IQR) | price, minimum_nights, reviews, availability | views, likes, dislikes, comment_count |
| Feature Engineering | — | days_to_trend, engagement_ratio |
| Map Categories | — | category_id → category_name via JSON |

---

## 📈 Visualizations

Box plots are generated after outlier treatment for both datasets:

- **Airbnb:** `price`, `minimum_nights`, `number_of_reviews`, `availability_365`
- **YouTube:** `views`, `likes`, `dislikes`, `comment_count`

---

## 💾 Output Files

| File | Description |
|---|---|
| `data/cleaned_airbnb.csv` | Cleaned Airbnb NYC dataset |
| `data/cleaned_youtube.csv` | Cleaned YouTube trending dataset (all countries combined) |

---

## 🙋 Author

**Chetan Kumar N K**
Oasis Infobyte Data Analytics Intern

---

## 📜 License

Developed as part of the **Oasis Infobyte Data Analytics Internship**. For educational purposes only.