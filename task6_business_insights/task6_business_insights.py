
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------------------------
# 1. PATHS AND SETUP
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "task1_cleaning" / "netflix_cleaned.csv"
OUTPUT_DIR = Path(__file__).resolve().parent

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}\n"
        "Please check the cleaned CSV file location."
    )

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("NETFLIX BUSINESS INSIGHTS REPORT")
print("=" * 60)

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Check required columns
required_columns = [
    "type", "title", "country", "release_year",
    "rating", "listed_in"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing columns: {missing_columns}. "
        f"Available columns: {list(df.columns)}"
    )

# Clean text columns
for col in ["type", "country", "rating", "listed_in"]:
    df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    df[col] = df[col].replace("", "Unknown")

df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# --------------------------------------------------
# 2. OVERALL BUSINESS KPIs
# --------------------------------------------------

total_titles = len(df)
total_movies = (df["type"].str.lower() == "movie").sum()
total_tv_shows = (df["type"].str.lower() == "tv show").sum()

movie_percentage = (
    total_movies / total_titles * 100 if total_titles else 0
)
tv_percentage = (
    total_tv_shows / total_titles * 100 if total_titles else 0
)

valid_years = df["release_year"].dropna()
earliest_year = int(valid_years.min()) if not valid_years.empty else "N/A"
latest_year = int(valid_years.max()) if not valid_years.empty else "N/A"

print(f"\nTotal titles: {total_titles:,}")
print(f"Movies: {total_movies:,} ({movie_percentage:.2f}%)")
print(f"TV Shows: {total_tv_shows:,} ({tv_percentage:.2f}%)")
print(f"Release year range: {earliest_year} - {latest_year}")

# --------------------------------------------------
# 3. CONTENT TYPE ANALYSIS
# --------------------------------------------------

type_counts = df["type"].value_counts().reset_index()
type_counts.columns = ["Content Type", "Number of Titles"]
type_counts.to_csv(
    OUTPUT_DIR / "business_content_type.csv", index=False
)

plt.figure(figsize=(8, 5))
plt.bar(type_counts["Content Type"], type_counts["Number of Titles"])
plt.title("Netflix Content by Type")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "business_content_type.png", dpi=300)
plt.close()

# --------------------------------------------------
# 4. TOP COUNTRIES
# --------------------------------------------------

country_df = df[["title", "country"]].copy()
country_df["country"] = country_df["country"].str.split(",")
country_df = country_df.explode("country")
country_df["country"] = country_df["country"].str.strip()

country_df = country_df[
    country_df["country"].notna()
    & (country_df["country"] != "")
    & (country_df["country"].str.lower() != "unknown")
]

country_counts = country_df["country"].value_counts()

top_countries = (
    country_counts.head(10)
    .rename_axis("Country")
    .reset_index(name="Number of Titles")
)

top_countries.to_csv(
    OUTPUT_DIR / "business_top_countries.csv", index=False
)

if not top_countries.empty:
    plot_data = top_countries.sort_values("Number of Titles")
    plt.figure(figsize=(10, 6))
    plt.barh(plot_data["Country"], plot_data["Number of Titles"])
    plt.title("Top 10 Countries by Netflix Titles")
    plt.xlabel("Number of Titles")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "business_top_countries.png", dpi=300)
    plt.close()

# --------------------------------------------------
# 5. RELEASE YEAR TRENDS
# --------------------------------------------------

yearly = (
    df.dropna(subset=["release_year"])
    .groupby("release_year")
    .size()
    .reset_index(name="Number of Titles")
    .sort_values("release_year")
)

yearly.to_csv(
    OUTPUT_DIR / "business_release_year_trends.csv", index=False
)

if not yearly.empty:
    plt.figure(figsize=(11, 5))
    plt.plot(
        yearly["release_year"],
        yearly["Number of Titles"],
        marker="o"
    )
    plt.title("Netflix Titles by Release Year")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "business_release_year_trend.png", dpi=300)
    plt.close()

# --------------------------------------------------
# 6. RATINGS ANALYSIS
# --------------------------------------------------

rating_counts = (
    df[df["rating"].str.lower() != "unknown"]["rating"]
    .value_counts()
    .rename_axis("Rating")
    .reset_index(name="Number of Titles")
)

rating_counts.to_csv(
    OUTPUT_DIR / "business_ratings.csv", index=False
)

if not rating_counts.empty:
    plt.figure(figsize=(10, 6))
    plt.bar(
        rating_counts["Rating"],
        rating_counts["Number of Titles"]
    )
    plt.title("Netflix Content Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Number of Titles")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "business_ratings.png", dpi=300)
    plt.close()

# --------------------------------------------------
# 7. TOP GENRES
# --------------------------------------------------

genre_df = df[["title", "listed_in"]].copy()
genre_df["listed_in"] = genre_df["listed_in"].str.split(",")
genre_df = genre_df.explode("listed_in")
genre_df["listed_in"] = genre_df["listed_in"].str.strip()

genre_df = genre_df[
    genre_df["listed_in"].notna()
    & (genre_df["listed_in"] != "")
    & (genre_df["listed_in"].str.lower() != "unknown")
]

genre_counts = genre_df["listed_in"].value_counts()

top_genres = (
    genre_counts.head(10)
    .rename_axis("Genre")
    .reset_index(name="Number of Titles")
)

top_genres.to_csv(
    OUTPUT_DIR / "business_top_genres.csv", index=False
)


if not top_genres.empty:
    plot_data = top_genres.sort_values("Number of Titles")

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(
        plot_data["Genre"],
        plot_data["Number of Titles"]
    )

    ax.set_title("Top 10 Netflix Genres")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Genre")

    fig.tight_layout()
    fig.savefig(
        OUTPUT_DIR / "business_top_genres.png",
        dpi=100
    )
    plt.close(fig)


# --------------------------------------------------
# 8. GENERATE BUSINESS INSIGHTS
# --------------------------------------------------

insights = []

insights.append("NETFLIX BUSINESS INSIGHTS REPORT")
insights.append("=" * 45)
insights.append(f"Total titles analyzed: {total_titles:,}")
insights.append(
    f"Movies: {total_movies:,} ({movie_percentage:.2f}%)"
)
insights.append(
    f"TV Shows: {total_tv_shows:,} ({tv_percentage:.2f}%)"
)
insights.append(
    f"Release year range: {earliest_year} - {latest_year}"
)

if not top_countries.empty:
    row = top_countries.iloc[0]
    insights.append(
        f"Top listed country: {row['Country']} "
        f"({row['Number of Titles']:,} titles)"
    )

if not top_genres.empty:
    row = top_genres.iloc[0]
    insights.append(
        f"Most common listed genre: {row['Genre']} "
        f"({row['Number of Titles']:,} genre entries)"
    )

if not rating_counts.empty:
    row = rating_counts.iloc[0]
    insights.append(
        f"Most common rating: {row['Rating']} "
        f"({row['Number of Titles']:,} titles)"
    )

insights.extend([
    "",
    "BUSINESS RECOMMENDATIONS",
    "-" * 30,
    "1. Review the balance between movies and TV shows "
    "when planning content acquisition.",
    "2. Explore underrepresented countries to identify "
    "potential regional content opportunities.",
    "3. Use genre counts to understand the current catalog mix "
    "and identify areas for further audience research.",
    "4. Consider content ratings when planning titles for "
    "different audience groups.",
    "5. Compare release-year trends to understand how the "
    "catalog's release-year distribution changes.",
    "",
    "Note: These findings describe the provided dataset. "
    "They do not prove viewer demand, profitability, or "
    "actual audience preferences."
])

report_text = "\n".join(insights)

with open(
    OUTPUT_DIR / "Netflix_Business_Insights_Report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report_text)

# --------------------------------------------------
# 9. OPTIONAL INTERACTIVE DASHBOARD
# --------------------------------------------------

try:
    import plotly.express as px
    from plotly.subplots import make_subplots
    import plotly.graph_objects as go

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            "Content Type",
            "Top 10 Countries",
            "Top 10 Genres",
            "Content Ratings"
        ),
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "bar"}]
        ]
    )

    for _, row in type_counts.iterrows():
        fig.add_trace(
            go.Bar(
                x=[row["Content Type"]],
                y=[row["Number of Titles"]],
                name=row["Content Type"]
            ),
            row=1, col=1
        )

    for _, row in top_countries.iterrows():
        fig.add_trace(
            go.Bar(
                x=[row["Country"]],
                y=[row["Number of Titles"]],
                name=row["Country"],
                showlegend=False
            ),
            row=1, col=2
        )

    for _, row in top_genres.iterrows():
        fig.add_trace(
            go.Bar(
                x=[row["Genre"]],
                y=[row["Number of Titles"]],
                name=row["Genre"],
                showlegend=False
            ),
            row=2, col=1
        )

    for _, row in rating_counts.iterrows():
        fig.add_trace(
            go.Bar(
                x=[row["Rating"]],
                y=[row["Number of Titles"]],
                name=row["Rating"],
                showlegend=False
            ),
            row=2, col=2
        )

    fig.update_layout(
        title_text="Netflix Business Insights Dashboard",
        height=850,
        showlegend=False
    )
    fig.update_xaxes(tickangle=35)
    fig.write_html(
        str(OUTPUT_DIR / "Netflix_Business_Insights_Dashboard.html")
    )

    print("\nInteractive dashboard created successfully.")

except ImportError:
    print("\nPlotly is not installed; static charts were created.")
    print("Install Plotly with: python -m pip install plotly")

# --------------------------------------------------
# 10. FINAL SUMMARY
# --------------------------------------------------

print("\nKEY BUSINESS INSIGHTS")
print("-" * 45)

for item in insights:
    print(item)

print("\nFiles saved in:")
print(OUTPUT_DIR)
print("\nTASK 6 COMPLETED SUCCESSFULLY!")
