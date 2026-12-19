import pandas as pd
import numpy as np


# Load Dataset
df = pd.read_excel("Netflix_Dataset.xlsx")

# 1. Head
print("\n----- HEAD -----")
print(df.head())

# 2. Tail
print("\n----- TAIL -----")
print(df.tail())

# 3. Sample
print("\n----- SAMPLE -----")
print(df.sample(5))

# 4. Shape
print("\n----- SHAPE -----")
print(df.shape)

# 5. Info
print("\n----- INFO -----")
df.info()

# 6. Describe
print("\n----- DESCRIBE -----")
print(df.describe())

# 7. Complete Description
print("\n----- COMPLETE DESCRIPTION -----")
print(df.describe(include="all"))

# 8. Columns
print("\n----- COLUMNS -----")
print(df.columns)

# 9. Data Types
print("\n----- DATA TYPES -----")
print(df.dtypes)

# 10. Missing Values
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# 11. Total Missing Values
print("\n----- TOTAL NULL VALUES -----")
print(df.isnull().sum().sum())

# 12. Duplicate Values
print("\n----- DUPLICATES -----")
print(df.duplicated().sum())

# 13. Unique Values
print("\n----- UNIQUE VALUES -----")
print(df.nunique())