import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    df["abstract_length"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))
    return df.dropna(subset=["title", "year"])

df = load_data()

# Streamlit UI
st.title("CORD-19 Metadata Explorer")
st.write("Explore COVID-19 research trends using the CORD-19 dataset.")

# Publications by year
st.subheader("Publications by Year")
year_counts = df["year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("Top 10 Journals")
top_journals = df["journal"].value_counts().head(10)
st.bar_chart(top_journals)

# Abstract length distribution
st.subheader("Abstract Length Distribution")
fig, ax = plt.subplots()
sns.histplot(df["abstract_length"], bins=50, color="teal", ax=ax)
st.pyplot(fig)

# Search feature
st.subheader("Search Papers by Keyword")
keyword = st.text_input("Enter a keyword (e.g., vaccine, pandemic):")
if keyword:
    results = df[df["title"].str.contains(keyword, case=False, na=False)][["title", "authors", "journal", "year"]]
    st.write(results.head(20))
