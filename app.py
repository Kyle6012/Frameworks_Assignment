import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import streamlit as st

# load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    return df

df = load_data()

# data sanitizing
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce') #conevrt publish_time to datetime

df['year'] = df['publish_time'].dt.year # extarct year

df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split())) # abstract word count

df = df.dropna(subset=['title']) # dropping rows without titles

# visualizations functions
def plot_publications_by_year(data):
    year_counts = data['year'].value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.bar(year_counts.index, year_counts.values)
    ax.set_title("Publications by Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Count")
    return fig

def plot_top_journals(data):
    top_journals = data['journal'].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
    ax.set_title("Top Journal")
    return fig

def plot_wordcloud(data):
    text = "".join(data['title']dropna())
    wc = WordCloud(width=800, height=400, background_color="white").generated(text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    return fig

#stremlit app
st.title("CORD-19 Data")
st.write("Exploration of COVID-19 research papers")

min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select Your Range", min_year,max_year,(2020,2021))
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.write("### Publications By Year")
st.pyplot(plot_top_journals(filtered))

st.write("### Top Journals")
st.pyplot(plot_top_journals(filtered))

st.write("### Word Cloud of titles")
st.pyplot(plot_wordcloud(filtered))

st.write("### Test Data")
st.dataframe(filtered[['title','authors','year','journal']].head(10))
