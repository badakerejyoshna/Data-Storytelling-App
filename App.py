import streamlit as st
import pandas as pd
import plotly.express as px

# Page Title
st.title("Netflix Data Storytelling App")

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Dataset Introduction
st.header("Dataset Introduction")

st.write("""
This dataset contains information about Netflix Movies and TV Shows.
The purpose of this project is to explore the dataset and find useful insights.
""")

# Dataset Preview
st.header("Dataset Preview")

st.dataframe(df.head())

# EDA Section
st.header("Exploratory Data Analysis")

st.write("Number of Rows:", df.shape[0])
st.write("Number of Columns:", df.shape[1])

st.write("Column Names")

st.write(df.columns)

# Visualization 1
st.header("Movies vs TV Shows")

type_count = df["type"].value_counts()

fig1 = px.pie(
    values=type_count.values,
    names=type_count.index,
    title="Movies and TV Shows Distribution"
)

st.plotly_chart(fig1)

# Visualization 2
st.header("Content Release Year Distribution")

fig2 = px.histogram(
    df,
    x="release_year",
    title="Content Released Over Years"
)

st.plotly_chart(fig2)

# Visualization 3
st.header("Top 10 Content Ratings")

rating_count = df["rating"].value_counts().head(10)

fig3 = px.bar(
    x=rating_count.index,
    y=rating_count.values,
    title="Top Ratings"
)

st.plotly_chart(fig3)

# Insights
st.header("Insights and Findings")

st.write("1. Movies are available in greater numbers than TV Shows on Netflix.")

st.write("2. Most Netflix content was released after 2010.")

st.write("3. TV-MA and TV-14 are among the most common content ratings.")

# Conclusion
st.header("Conclusion")

st.write("""
From the analysis, it is clear that Netflix contains more movies than TV shows.
The amount of content has increased rapidly in recent years.
Netflix mainly focuses on content suitable for teenagers and adults.
""")