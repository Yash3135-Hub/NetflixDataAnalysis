
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Define project and file paths
BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "task1_cleaning" / "netflix_cleaned.csv"
output_dir = Path(__file__).resolve().parent
output_dir.mkdir(parents=True, exist_ok=True)

# STEP 2: Load cleaned dataset
df = pd.read_csv(input_file)

print("=" * 55)
print("NETFLIX RELEASE YEAR TREND ANALYSIS")
print("=" * 55)

# STEP 3: Clean release year data
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

df = df.dropna(subset=["release_year"]).copy()
df["release_year"] = df["release_year"].astype(int)

# STEP 4: Calculate yearly content releases
yearly_counts = (
    df.groupby("release_year")
    .size()
    .sort_index()
)

yearly_report = yearly_counts.reset_index()
yearly_report.columns = ["Release Year", "Number of Titles"]

# Calculate year-to-year change
yearly_report["Yearly Change"] = (
    yearly_report["Number of Titles"].diff()
)

yearly_report["Growth Percentage"] = (
    yearly_report["Number of Titles"]
    .pct_change()
    .mul(100)
    .round(2)
)

print("\nFirst 5 rows of yearly report:")
print(yearly_report.head())

print("\nLatest 10 release years in the dataset:")
print(yearly_report.tail(10).to_string(index=False))

# STEP 5: Find the year with the most titles
peak_row = yearly_report.loc[
    yearly_report["Number of Titles"].idxmax()
]

print("\nKEY FINDINGS")
print("-" * 40)
print(
    f"Year with the most titles: "
    f"{int(peak_row['Release Year'])}"
)
print(
    f"Number of titles: "
    f"{int(peak_row['Number of Titles'])}"
)

# STEP 6: Yearly trend line chart
plt.figure(figsize=(12, 6))

plt.plot(
    yearly_report["Release Year"],
    yearly_report["Number of Titles"],
    marker="o",
    linewidth=2
)

plt.title("Netflix Content Release Trend by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig(
    output_dir / "release_year_trend.png",
    dpi=300
)
plt.close()

# STEP 7: Movie vs TV Show yearly trend
type_yearly = (
    df.groupby(["release_year", "type"])
    .size()
    .unstack(fill_value=0)
    .sort_index()
)

type_yearly.plot(
    figsize=(12, 6),
    marker="o"
)

plt.title("Movies vs TV Shows: Release Year Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(title="Content Type")
plt.tight_layout()

plt.savefig(
    output_dir / "movie_tv_yearly_trend.png",
    dpi=300
)
plt.close()

# STEP 8: Save reports
yearly_report.to_csv(
    output_dir / "yearly_release_report.csv",
    index=False
)

type_yearly.to_csv(
    output_dir / "yearly_content_type_report.csv"
)

print("\nFiles generated successfully:")
print("1. release_year_trend.png")
print("2. movie_tv_yearly_trend.png")
print("3. yearly_release_report.csv")
print("4. yearly_content_type_report.csv")

print("\nTask 4 completed successfully!")
