
import pandas as pd

# Step 1: Load the Netflix dataset
df = pd.read_csv("netflix_titles.csv")

print("Original dataset shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# Step 2: Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Step 3: Remove duplicate records
df = df.drop_duplicates()

# Step 4: Clean text formatting
text_columns = [
    "type", "title", "director", "cast",
    "country", "rating", "listed_in"
]

for column in text_columns:
    if column in df.columns:
        df[column] = df[column].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

# Standardize selected text columns
if "type" in df.columns:
    df["type"] = df["type"].str.title()

if "country" in df.columns:
    df["country"] = df["country"].fillna("Unknown")

if "rating" in df.columns:
    df["rating"] = df["rating"].fillna("Not Rated")

# Handle missing values in other important columns
for column in ["director", "cast"]:
    if column in df.columns:
        df[column] = df[column].fillna("Unknown")

# Step 5: Export the cleaned dataset
df.to_csv("netflix_cleaned.csv", index=False)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nCleaned dataset shape:", df.shape)
print("Task 1 completed successfully!")
print("Output saved as netflix_cleaned.csv")
