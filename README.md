# CORD-19 Data Explorer Assignment

## Project Overview

This project performs a basic analysis of the **CORD-19 metadata.csv dataset** (COVID-19 research papers) and builds a simple **Streamlit app** to visualize findings. The dataset includes paper titles, abstracts, publication dates, authors, and journals.

Dataset Source: [Kaggle – CORD-19 Research Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

For this assignment, i used a **lightweight sample of metadata.csv (~1000 rows)** to keep analysis manageable.

---

## Steps Performed

### 1. Data Loading & Exploration

* Loaded `metadata.csv` into a pandas DataFrame.
* Checked dimensions: ~1,000 rows × 20+ columns.
* Explored missing values — many abstracts/journals were incomplete.
* Converted `publish_time` into datetime and extracted `year`.

### 2. Data Cleaning

* Dropped rows without titles (essential field).
* Converted publication dates to datetime format.
* Added a new column: **abstract_word_count**.

### 3. Analysis

* Counted publications per year.
* Identified top journals publishing COVID-19 papers.
* Generated a word cloud of paper titles.

### 4. Visualizations

* **Bar chart**: Publications by year.
* **Bar chart**: Top 10 journals.
* **Word cloud**: Common terms in paper titles.

### 5. Streamlit Application

Built a simple interactive app:

* Slider to filter data by publication year.
* Bar chart updates dynamically based on selected range.
* Displays top journals and word cloud.
* Shows a sample of data (title, authors, year, journal).

Run with:

```bash
streamlit run app.py
```

---

## Findings

1. **Publication Surge**: Most papers were published in 2020, showing the global rush of COVID-19 research.
2. **Top Journals**: Major medical journals like *The Lancet* and *BMJ* appeared frequently.
3. **Frequent Terms**: Titles were dominated by words like *COVID-19*, *SARS-CoV-2*, *pandemic*, reflecting the dataset’s focus.

---

## Reflection

### Challenges:

* The full dataset is **very large (5GB)**, making it impractical for the current project.
* Missing values were common for example missing abstracts and some journals.
* Rendering large word clouds in Streamlit can be resource-heavy.

### Learnings:

* Learned how to clean and prepare real-world research data.
* Practiced basic pandas operations (`dropna`, `fillna`, `.value_counts()`).
* Gained experience in building visualizations with **matplotlib**, **seaborn**, and **wordcloud**.
* Successfully created a **Streamlit app** with interactivity.
