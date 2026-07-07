# ==========================================
# SkillCraft Technology Internship
# Task 02 - Data Cleaning and Preparation
# ==========================================

# Step 1: Import the Pandas library
import pandas as pd

print("=" * 60)
print("SkillCraft Technology - Task 02")
print("Data Cleaning and Preparation")
print("=" * 60)

# Step 2: Load the dataset
# Make sure 'train.csv' is uploaded to the same folder
df = pd.read_csv("train.csv", encoding="latin1")

print("\nDataset loaded successfully!")

# Step 3: Display first 5 rows
print("\nFirst 5 Rows of Dataset:")
print(df.head())

# Step 4: Display dataset information
print("\nDataset Information:")
df.info()

# Step 5: Display dataset shape
print("\nDataset Shape (Rows, Columns):")
print(df.shape)

# Step 6: Check missing values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())

# Step 7: Remove missing values
df = df.dropna()

print("\nMissing values removed.")

# Step 8: Check duplicate rows
duplicates = df.duplicated().sum()

print("\nNumber of Duplicate Rows:")
print(duplicates)

# Step 9: Remove duplicate rows
df = df.drop_duplicates()

print("Duplicate rows removed.")

# Step 10: Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Step 11: Convert Ship Date to datetime
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\nDate columns converted successfully.")

# Step 12: Display updated data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Step 13: Display cleaned dataset information
print("\nCleaned Dataset Information:")
df.info()

# Step 14: Display first 5 rows after cleaning
print("\nFirst 5 Rows of Cleaned Dataset:")
print(df.head())

# Step 15: Display final dataset shape
print("\nFinal Dataset Shape:")
print(df.shape)

# Step 16: Export cleaned dataset
output_file = "clean.csv"
df.to_csv(output_file, index=False)

print("\nCleaned dataset exported successfully!")
print(f"Output File: {output_file}")

print("\nTask 02 Completed Successfully!")
print("=" * 60)