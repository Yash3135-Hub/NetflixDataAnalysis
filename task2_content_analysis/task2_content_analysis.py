import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_cleaned.csv")

print("=" * 50)
print("Netflix Dataset Content Analysis")
print("=" * 50)

content_counts = df["type"].value_counts()

print("\nContent Type Distribution:")
print(content_counts)

total_content = content_counts.sum()

print("\nTotal Netflix Titles:", total_content)

for content_type, count in content_counts.items():
    percentage = (count / total_content) * 100
    print(
        f"{content_type}: {count} titles "
        f"({percentage:.2f}%)"
    )

# STEP 4: Create a bar chart
plt.figure(figsize=(8,5))

content_counts.plot(
    kind="bar", color=["#1f77b4", "#ff7f0e"],
    edgecolor="black"
)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("content_type_bar_chart.png", dpi=300)
plt.show()


# STEP 5: Create a pie chart
plt.figure(figsize=(7,7))

content_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Content Distribution")
plt.ylabel("")
plt.tight_layout()

plt.savefig("content_type_pie_chart.png", dpi=300)
plt.show()

# STEP 6: Save the count report
report = content_counts.reset_index()
report.columns = ["Content Type", "Number of Titles"]

report["Percentage"] = (
    report["Number of Titles"] / total_content * 100
).round(2)

report.to_csv("content_type_report.csv", index=False)

# STEP 7: Display key finding
if "Movie" in content_counts.index and "TV Show" in content_counts.index:
    if content_counts["Movie"] > content_counts["TV Show"]:
        print("\nKey Finding: Netflix has more Movies than TV Shows.")
    elif content_counts["Movie"] < content_counts["TV Show"]:
        print("\nKey Finding: Netflix has more TV Shows than Movies.")
    else:
        print("\nKey Finding: Movies and TV Shows are equal in number.")

print("\nTask 2 completed successfully!")
print("Charts and report have been saved.")
