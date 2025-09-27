import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------
# 1. Load and Explore Data
# ----------------------
try:
    df = pd.read_csv("metadata.csv", low_memory=False)
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("metadata.csv not found. Please place it in the same folder as this script.")
    exit()

print("\nShape of dataset:", df.shape)
print("\nDataset Info:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum().head(10))  # show first 10 columns

# ----------------------
# 2. Data Cleaning
# ----------------------
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year
df = df.dropna(subset=["title", "year"])

# ----------------------
# 3. Basic Analysis
# ----------------------
print("\nPublications by year:")
print(df["year"].value_counts().sort_index())

print("\nTop 10 Journals:")
print(df["journal"].value_counts().head(10))

# ----------------------
# 4. Visualizations
# ----------------------
sns.set(style="whitegrid")

# Publications per year
plt.figure(figsize=(10,6))
year_counts = df["year"].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

# Top journals
plt.figure(figsize=(10,6))
top_journals = df["journal"].value_counts().head(10)
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top 10 Journals by Publication Count")
plt.xlabel("Count")
plt.ylabel("Journal")
plt.show()

# Word count distribution (abstracts)
df["abstract_length"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))
plt.figure(figsize=(10,6))
plt.hist(df["abstract_length"], bins=50, color="teal", edgecolor="black")
plt.title("Distribution of Abstract Lengths")
plt.xlabel("Word Count")
plt.ylabel("Frequency")
plt.show()

# Scatter: abstract length vs year
plt.figure(figsize=(10,6))
sns.scatterplot(x="year", y="abstract_length", data=df, alpha=0.3)
plt.title("Abstract Length vs Year")
plt.xlabel("Year")
plt.ylabel("Abstract Length (words)")
plt.show()
