import pandas as pd
import re
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# =========================
# STEP 1: LOAD DATA
# =========================
df = pd.read_csv("data/Twitter_Data.csv")

print("Data Loaded Successfully")
print(df.head())

# =========================
# STEP 2: DATA CLEANING
# =========================
df = df[['clean_text', 'category']].dropna()

df['category'] = df['category'].astype(int)

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

df['clean_text'] = df['clean_text'].apply(clean_text)

# =========================
# STEP 3: FEATURE EXTRACTION
# =========================
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(df['clean_text'])
y = df['category']

# =========================
# STEP 4: TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =========================
# STEP 5: MODEL TRAINING
# =========================
model = MultinomialNB()
model.fit(X_train, y_train)

# =========================
# STEP 6: PREDICTION
# =========================
y_pred = model.predict(X_test)

# =========================
# STEP 7: EVALUATION
# =========================
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# =========================
# 📊 GRAPH 1: CONFUSION MATRIX
# =========================
cm = confusion_matrix(y_test, y_pred)

plt.figure()
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# 📊 GRAPH 2: SENTIMENT DISTRIBUTION (BAR)
plt.figure()
df['category'].value_counts().plot(kind='bar')
plt.title("Sentiment Distribution")
plt.xlabel("0 = Negative | 1 = Positive")
plt.ylabel("Count")
plt.show()

# 📊 GRAPH 3: TOP WORDS
all_words = ' '.join(df['clean_text'])
words = all_words.split()

word_counts = Counter(words).most_common(10)
words_df = pd.DataFrame(word_counts, columns=['Word', 'Count'])

plt.figure()
sns.barplot(x='Count', y='Word', data=words_df)
plt.title("Top 10 Most Common Words")
plt.show()

# 📊 GRAPH 4: PIE CHART
plt.figure()
df['category'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Sentiment Percentage")
plt.ylabel("")
plt.show()

# STEP 8: SAMPLE PREDICTION
sample = ["This product is amazing and I love it"]
sample_vec = vectorizer.transform(sample)

prediction = model.predict(sample_vec)
print("\nSample Prediction:", prediction[0])