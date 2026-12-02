import requests
import pandas as pd
import matplotlib.pyplot as plt

# API URL specified in the question
API_URL = "https://openlibrary.org"

# Fallback JSON data if the API cannot be reached
FALLBACK_DATA = {
    "docs": [
        {"title": "Machine Learning", "author_name": ["Tom M. Mitchell"], "first_publish_year": 1997, "edition_count": 12},
        {"title": "Pattern Recognition and Machine Learning", "author_name": ["Christopher M. Bishop"], "first_publish_year": 2006, "edition_count": 9},
        {"title": "Hands-On Machine Learning", "author_name": ["Aurelien Geron"], "first_publish_year": 2017, "edition_count": 15},
        {"title": "Deep Learning", "author_name": ["Ian Goodfellow", "Yoshua Bengio", "Aaron Courville"], "first_publish_year": 2016, "edition_count": 7},
        {"title": "ML Notes", "author_name": ["Unknown"], "edition_count": 1}
    ]
}

# 1. Fetch data from API with error handling
try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    print("Successfully fetched data from Open Library API.\n")
except requests.exceptions.RequestException as e:
    print(f"Network/API Error: {e}")
    print("Falling back to offline sample JSON data.\n")
    data = FALLBACK_DATA

# 2. Build DataFrame, count/drop missing years, and calculate decade
df = pd.DataFrame(data.get("docs", []))

missing_years_count = df["first_publish_year"].isna().sum()
print(f"Rows dropped due to missing 'first_publish_year': {missing_years_count}")

df_clean = df.dropna(subset=["first_publish_year"]).copy()
df_clean["first_publish_year"] = df_clean["first_publish_year"].astype(int)
df_clean["decade"] = (df_clean["first_publish_year"] // 10) * 10

# 3. Explode author_name for top 5 authors & find book with most editions
exploded_authors = df_clean.explode("author_name")
top_5_authors = exploded_authors["author_name"].value_counts().head(5)

print("\n--- Top 5 Authors by Number of Books ---")
print(top_5_authors)

# Find book with highest edition_count (using df_clean or full df)
most_editions_idx = df_clean["edition_count"].idxmax()
top_book = df_clean.loc[most_editions_idx]

print("\n--- Book with Highest Edition Count ---")
print(f"Title: {top_book['title']} | Editions: {top_book['edition_count']}")

# Summary per decade
books_per_decade = df_clean.groupby("decade").size().sort_index()
print("\n--- Books Published per Decade ---")
print(books_per_decade)

# 4. Plot bar chart / histogram of books per decade
plt.figure(figsize=(8, 5))
books_per_decade.plot(kind="bar", color="steelblue", edgecolor="black")
plt.title("Machine Learning Books Published per Decade")
plt.xlabel("Decade")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("books_per_decade.png")
plt.show()
