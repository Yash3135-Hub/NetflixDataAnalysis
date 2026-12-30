import pandas as pd
import matplotlib.pyplot as plt 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "task1_cleaning" / "netflix_cleaned.csv"
OUTPUT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

print("=" * 55)
print("NETFLIX CONTENT RATING AND GENRE ANALYSIS")
print("=" * 55)


df["rating"] = df["rating"].fillna("not Rated").astype(str).str.strip()

rating_counts = (
    df["rating"]
    .value_counts()
    .rename_axis("rating")
    .reset_index(name="Number of Titles")
)

print("\nCONTENT RATING DISTRIBUTION:")
print(rating_counts.to_string(index=False))


rating_counts.to_csv(
    OUTPUT_DIR / "rating_analysis_report.csv",
    index=False
)

# STEP 4: Visualize content ratings
plt.figure(figsize=(11,6))

plt.bar(
    rating_counts["rating"],
    rating_counts["Number of Titles"],
)

plt.title("Netflix Content Rating Distribution")
plt.xlabel("Content Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "rating_distribution.png", dpi=300)
plt.close()


# STEP 5: Compare ratings across Movies and TV Shows
type_rating = pd.crosstab(df["rating"], df["type"])

print("\nRATING COMPARISON BY CONTENT TYPE")
print(type_rating)

type_rating.to_csv(
    OUTPUT_DIR / "rating_by_content_type.csv"
)

type_rating.plot(
    kind="bar",
    figsize=(12,6)
)

plt.title("Content Ratings: Movies vs TV Shows")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Content Type")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "rating_by_content_type.png",
    dpi=300
)
plt.close()


# STEP 6: Analyze genres
genre_df = df[["title", "type", "listed_in"]].copy()

genre_df = genre_df.dropna(subset=["listed_in"])

genre_df["listed_in"] = genre_df["listed_in"].astype(str)
genre_df["listed_in"] = genre_df["listed_in"].str.split(",")

genre_df = genre_df.explode("listed_in")
genre_df["listed_in"] = genre_df["listed_in"].str.strip()

genre_df = genre_df[genre_df["listed_in"] != ""]

genre_counts = (
    genre_df["listed_in"]
    .value_counts()
    .rename_axis("Genre")
    .reset_index(name="Number of Titles")
)

print("\nTOP 10 GENRES")
print(genre_counts.head(10).to_string(index=False))

genre_counts.to_csv(
    OUTPUT_DIR / "genre_analysis_report.csv",
    index=False
)

# STEP 7: Visualize top 10 genres
top_genres = genre_counts.head(10).sort_values(
    "Number of Titles"
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_genres["Genre"],
    top_genres["Number of Titles"]
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "top_10_genres.png", dpi=300)
plt.close()

# STEP 8: Compare genres by content type
genre_type = pd.crosstab(
    genre_df["listed_in"],
    genre_df["type"]
)

genre_type["Total"] = genre_type.sum(axis=1)
genre_type = genre_type.sort_values(
    "Total", ascending=False
)

genre_type.drop(columns=["Total"]).head(10).to_csv(
    OUTPUT_DIR / "top_genres_by_content_type.csv"
)

# STEP 9: Create interactive charts using Plotly
try:
    import plotly.express as px

    rating_fig = px.bar(
        rating_counts,
        x="rating",
        y="Number of Titles",
        title="Interactive Netflix Content Ratings",
        hover_data=["Number of Titles"]
    )

    rating_fig.write_html(
        str(OUTPUT_DIR / "interactive_rating_chart.html")
    )

    genre_fig = px.bar(
        genre_counts.head(10).sort_values(
            "Number of Titles", ascending=False
        ),
        x="Genre",
        y="Number of Titles",
        title="Interactive Top 10 Netflix Genres",
        hover_data=["Number of Titles"]
    )

    genre_fig.write_html(
        str(OUTPUT_DIR / "interactive_genre_chart.html")
    )

    print("\nInteractive Plotly charts created successfully.")

except ImportError:
    print("\nPlotly is not installed.")
    print("Install it using: python -m pip install plotly")


# STEP 10: Display key findings
if not rating_counts.empty:
    top_rating = rating_counts.iloc[0]
    print(
        f"\nMost common rating: {top_rating['rating']} "
        f"({top_rating['Number of Titles']} titles)"
    )

if not genre_counts.empty:
    top_genre = genre_counts.iloc[0]
    print(
        f"Most common genre: {top_genre['Genre']} "
        f"({top_genre['Number of Titles']} titles)"
    )

print("\nAll reports and charts are saved in:")
print(OUTPUT_DIR)
print("\nTask 5 completed successfully!")
