# Data Cleaning — Oasis Infobyte Task 3 
# Author: Chetan Kumar N K
# Datasets: Airbnb NYC 2019 + YouTube Trending Videos

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json,os

# ── DATASET 1: AIRBNB NYC 2019 ─────────────────────────────
print("=" * 45, "\n  AIRBNB NYC 2019\n" + "=" * 45)

airbnb = pd.read_csv("data/AB_NYC_2019.csv")
print(f"Loaded {airbnb.shape} | Nulls: {airbnb.isnull().sum().sum()} | Dupes: {airbnb.duplicated().sum()}")

airbnb.drop_duplicates(inplace=True)

# Fill missing values
airbnb['name'].fillna('Unknown', inplace=True)
airbnb['host_name'].fillna('Unknown', inplace=True)
airbnb['last_review'].fillna('No Review', inplace=True)
airbnb['reviews_per_month'].fillna(0.0, inplace=True)

# Fix types & standardize text
airbnb['last_review'] = pd.to_datetime(airbnb['last_review'], errors='coerce')
airbnb[['id','host_id']] = airbnb[['id','host_id']].astype(str)
for col in ['name','host_name','neighbourhood_group','neighbourhood','room_type']:
    airbnb[col] = airbnb[col].astype(str).str.strip().str.title()

# Remove invalid rows & cap outliers
airbnb = airbnb[(airbnb['price'] > 0) & (airbnb['minimum_nights'] <= 365)]
for col in ['price','minimum_nights','number_of_reviews','availability_365']:
    Q1, Q3 = airbnb[col].quantile([0.25, 0.75]); IQR = Q3 - Q1
    airbnb[col] = airbnb[col].clip(Q1 - 1.5*IQR, Q3 + 1.5*IQR)

# Box plots
fig, axes = plt.subplots(1, 4, figsize=(16, 4))
for ax, col in zip(axes, ['price','minimum_nights','number_of_reviews','availability_365']):
    ax.boxplot(airbnb[col].dropna(), patch_artist=True, boxprops=dict(facecolor="#4CAF50"))
    ax.set_title(col)
plt.suptitle("Airbnb NYC — After Cleaning"); plt.tight_layout(); plt.show()

airbnb.to_csv("data/cleaned_airbnb.csv", index=False)
print(f"✅ Saved → data/cleaned_airbnb.csv | Final shape: {airbnb.shape}\n")

# ── DATASET 2: YOUTUBE TRENDING VIDEOS ────────────────────
print("=" * 45, "\n  YOUTUBE TRENDING VIDEOS\n" + "=" * 45)

frames = []
for cc in ['CA','DE','FR','GB','IN','JP','KR','MX','RU','US']:
    if not os.path.exists(f"data/{cc}videos.csv"): continue
    try:    df = pd.read_csv(f"data/{cc}videos.csv", encoding='utf-8')
    except: df = pd.read_csv(f"data/{cc}videos.csv", encoding='latin-1')
    df['country'] = cc
    if os.path.exists(f"data/{cc}_category_id.json"):
        with open(f"data/{cc}_category_id.json", encoding='utf-8') as f:
            cat_map = {int(i['id']): i['snippet']['title'] for i in json.load(f)['items']}
        df['category_name'] = df['category_id'].map(cat_map)
    else:
        df['category_name'] = 'Unknown'
    frames.append(df)

yt = pd.concat(frames, ignore_index=True)
print(f"Loaded {yt.shape} | Countries: {len(frames)} | Nulls: {yt.isnull().sum().sum()}")

yt.drop_duplicates(inplace=True)

# Fix types
yt['trending_date'] = pd.to_datetime(yt['trending_date'], format='%y.%d.%m', errors='coerce')
yt['publish_time']  = pd.to_datetime(yt['publish_time'], errors='coerce')
for col in ['views','likes','dislikes','comment_count']:
    yt[col] = pd.to_numeric(yt[col], errors='coerce').fillna(0)

# Fill missing & convert flags
yt['description'].fillna('', inplace=True)
yt['category_name'].fillna('Unknown', inplace=True)
for col in ['comments_disabled','ratings_disabled','video_error_or_removed']:
    if col in yt.columns:
        yt[col] = yt[col].astype(str).str.upper().map({'TRUE':True,'FALSE':False}).fillna(False)

# Filter, cap outliers, feature engineering
yt = yt[(yt['video_error_or_removed'] == False) & (yt['views'] >= 0)]
for col in ['views','likes','dislikes','comment_count']:
    Q1, Q3 = yt[col].quantile([0.25, 0.75]); IQR = Q3 - Q1
    yt[col] = yt[col].clip(0, Q3 + 1.5*IQR)
yt['days_to_trend']    = (yt['trending_date'] - yt['publish_time'].dt.tz_localize(None)).dt.days.clip(lower=0)
yt['engagement_ratio'] = (yt['likes'] + yt['dislikes']) / (yt['views'] + 1)

# Box plots
fig, axes = plt.subplots(1, 4, figsize=(16, 4))
for ax, col in zip(axes, ['views','likes','dislikes','comment_count']):
    ax.boxplot(yt[col].dropna(), patch_artist=True, boxprops=dict(facecolor="#2196F3"))
    ax.set_title(col)
plt.suptitle("YouTube Trending — After Cleaning"); plt.tight_layout(); plt.show()

yt.to_csv("data/cleaned_youtube.csv", index=False)
print(f"✅ Saved → data/cleaned_youtube.csv | Final shape: {yt.shape}")

# ── SUMMARY ───────────────────────────────────────────────
print("\n" + "=" * 45)
print(f"  Airbnb  : {airbnb.shape[0]} rows × {airbnb.shape[1]} cols")
print(f"  YouTube : {yt.shape[0]} rows × {yt.shape[1]} cols")
print("  All datasets cleaned successfully ✅")
print("=" * 45)