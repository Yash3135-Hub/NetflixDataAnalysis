
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load the cleaned dataset
df = pd.read_csv("task1_cleaning/netflix_cleaned.csv")

print("=" * 50)
print("NETFLIX COUNTRY-WISE CONTENT ANALYSIS")
print("=" * 50)

# STEP 2: Check country data
print("\nMissing country values:")
print(df["country"].isnull().sum())

# STEP 3: Remove empty and Unknown country entries
country_df = df[["title", "type", "country"]].copy()

country_df = country_df.dropna(subset=["country"])

country_df["country"] = country_df["country"].astype(str)

country_df = country_df[
    (country_df["country"].str.strip() != "") &
    (country_df["country"].str.strip().str.lower() != "unknown")
]

# STEP 4: Split multiple countries into separate rows
country_df["country"] = country_df["country"].str.split(",")

country_df = country_df.explode("country")

country_df["country"] = country_df["country"].str.strip()

# STEP 5: Count content by country
country_counts = country_df["country"].value_counts()

print("\nTop 10 Countries by Netflix Content:")
print(country_counts.head(10))

# STEP 6: Create a top 10 bar chart
top_10 = country_counts.head(10).sort_values()

plt.figure(figsize=(10, 6))

top_10.plot(
    kind="barh",
    color="steelblue",
    edgecolor="black"
)

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("top_10_countries.png", dpi=300)
plt.show()

# STEP 7: Save complete country report
country_report = country_counts.reset_index()
country_report.columns = ["Country", "Number of Titles"]

country_report.to_csv("country_wise_report.csv", index=False)

# STEP 8: Save top 10 report
country_report.head(10).to_csv(
    "top_10_countries_report.csv",
    index=False
)

# STEP 9: Display key findings
if not country_counts.empty:
    top_country = country_counts.index[0]
    top_count = country_counts.iloc[0]

    print("\nKey Finding:")
    print(
        f"{top_country} has the highest number of "
        f"Netflix titles in this dataset: {top_count}."
    )

print("\nTask 3 completed successfully!")
print("Chart and country reports have been saved.")
