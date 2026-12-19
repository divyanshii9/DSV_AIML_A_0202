import streamlit as st
import pandas as pd
import numpy as np

st.title("Netflix Data Analysis")

# Load Dataset
df = pd.read_excel("netflix_titles.xlsx")

# 1. Head
st.header("1. Head")
st.dataframe(df.head())

# 2. Tail
st.header("2. Tail")
st.dataframe(df.tail())

# 3. Sample
st.header("3. Sample")
st.dataframe(df.sample(5))

# 4. Shape
st.header("4. Shape")
st.write(df.shape)

# 5. Info
st.header("5. Info")
st.write(df.info())

# 6. Describe
st.header("6. Describe")
st.write(df.describe())

# 7. Complete Description
st.header("7. Complete Description")
st.write(df.describe(include="all"))

# 8. Columns
st.header("8. Columns")
st.write(df.columns)

# 9. Data Types
st.header("9. Data Types")
st.write(df.dtypes)

# 10. Missing Values
st.header("10. Missing Values")
st.write(df.isnull().sum())

# 11. Total Null Values
st.header("11. Total Null Values")
st.write(df.isnull().sum().sum())

# 12. Duplicates
st.header("12. Duplicates")
st.write(df.duplicated().sum())

# 13. Unique Values
st.header("13. Unique Values")
st.write(df.nunique())