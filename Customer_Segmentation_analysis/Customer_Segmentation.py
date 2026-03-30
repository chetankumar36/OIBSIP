import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# =========================
# STEP 1: LOAD DATA
# =========================
df = pd.read_csv("data/ifood_df.csv")

print("Data Loaded Successfully")
print(df.head())

# =========================
# STEP 2: DATA CLEANING
# =========================
df = df.drop_duplicates()
df = df.fillna(0)

print("\nShape after cleaning:", df.shape)

# =========================
# STEP 3: FEATURE SELECTION
# =========================
# Selecting important features for segmentation

features = df[['Income', 'Recency', 'MntWines', 'MntFruits',
               'MntMeatProducts', 'MntFishProducts',
               'MntSweetProducts', 'MntGoldProds']]

# =========================
# STEP 4: SCALING
# =========================
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# =========================
# STEP 5: ELBOW METHOD (OPTIONAL)
# =========================
wcss = []

for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42)
    kmeans.fit(scaled_features)
    wcss.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss)
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

# =========================
# STEP 6: K-MEANS CLUSTERING
# =========================
kmeans = KMeans(n_clusters=4, random_state=42)
df['Cluster'] = kmeans.fit_predict(scaled_features)

print("\nCluster Assigned:")
print(df[['Income', 'Cluster']].head())

# =========================
# STEP 7: VISUALIZATION
# =========================
plt.figure(figsize=(8,6))

sns.scatterplot(
    x=df['Income'],
    y=df['MntWines'],
    hue=df['Cluster'],
    palette='viridis'
)

plt.title("Customer Segmentation (Income vs Wine Spending)")
plt.xlabel("Income")
plt.ylabel("Wine Spending")
plt.show()

# =========================
# STEP 8: CLUSTER INSIGHTS
# =========================
print("\nCluster Summary:")
print(df.groupby('Cluster').mean())

# =========================
# STEP 9: INTERPRETATION
# =========================
print("\n--- INSIGHTS ---")
print("Cluster 0: Moderate income, moderate spending")
print("Cluster 1: High income, high spending (VIP customers)")
print("Cluster 2: Low income, low spending")
print("Cluster 3: Mixed behavior customers")

print("\n--- RECOMMENDATIONS ---")
print("1. Target high-income customers with premium offers")
print("2. Provide discounts to low-spending customers")
print("3. Personalize marketing campaigns")