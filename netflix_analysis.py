import os

import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "netflix_titles.csv"
CHARTS_DIR = "charts"

netflix = pd.read_csv(DATA_FILE)

pd.set_option("display.max_columns", None)  # Display all columns
pd.set_option("display.width", 200)

# Columns that are not needed for this analysis
unwanted_columns = ["show_id", "director", "cast", "description"]
netflix.drop(unwanted_columns, axis=1, inplace=True)

print(netflix.head())
print("Total titles:", len(netflix))
print(netflix["type"].value_counts())

# ---------------------------------------------------------------------------
# 1. Split the "listed_in" column into one binary column per category
# ---------------------------------------------------------------------------
netflix["category_list"] = netflix["listed_in"].str.split(", ")

different_categories = set()
for categories in netflix["category_list"]:
    different_categories.update(categories)

print("\nNumber of different categories:", len(different_categories))
print(sorted(different_categories))

# Exact match on the split list (a plain substring search would wrongly match
# e.g. "TV Shows" inside "Korean TV Shows")
for category in different_categories:
    netflix[category] = netflix["category_list"].apply(lambda cats: int(category in cats))

category_counts = {}
for category in different_categories:
    category_counts[category] = int(netflix[category].sum())

category_counts = dict(sorted(category_counts.items(), key=lambda item: item[1], reverse=True))
print("\nTitles per category:")
for category, count in category_counts.items():
    print(f"  {category}: {count}")

# ---------------------------------------------------------------------------
# 2. "Pure" titles: titles in a category that are not mixed with categories
#    that change its character
# ---------------------------------------------------------------------------
def pure_titles(main_category, excluded_categories):
    """Return the titles of main_category that belong to none of excluded_categories."""
    is_pure = (netflix[main_category] == 1) & (~netflix[excluded_categories].any(axis=1))
    return netflix[is_pure]


pure_definitions = {
    "Pure Dramas": ("Dramas", ["Comedies", "Children & Family Movies", "Music & Musicals",
                               "Action & Adventure", "Sci-Fi & Fantasy", "Horror Movies"]),
    "Pure Comedies": ("Comedies", ["Dramas", "Thrillers", "Horror Movies", "Romantic Movies",
                                   "Action & Adventure", "Documentaries"]),
    "Pure Documentaries": ("Documentaries", ["Music & Musicals", "Sports Movies",
                                             "International Movies", "Stand-Up Comedy"]),
    "Pure Horror": ("Horror Movies", ["Comedies", "Romantic Movies", "Children & Family Movies",
                                      "Dramas"]),
    "Pure Romance": ("Romantic Movies", ["Comedies", "Thrillers", "Horror Movies",
                                         "Action & Adventure", "Sci-Fi & Fantasy"]),
    "Pure Crime TV": ("Crime TV Shows", ["TV Comedies", "Romantic TV Shows", "Kids' TV",
                                         "Docuseries", "Reality TV"]),
}

pure_counts = {}
print()
for name, (main_category, excluded) in pure_definitions.items():
    titles = pure_titles(main_category, excluded)
    pure_counts[name] = len(titles)
    share = 100 * len(titles) / category_counts[main_category]
    print(f"The number of {name.lower()} is: {len(titles)} "
          f"({share:.1f}% of all {main_category})")

# ---------------------------------------------------------------------------
# 3. Movies vs TV shows over time
# ---------------------------------------------------------------------------
netflix["year_added"] = pd.to_datetime(netflix["date_added"].str.strip(),
                                       format="%B %d, %Y", errors="coerce").dt.year.astype("Int64")
added_per_year = (netflix.dropna(subset=["year_added"])
                  .groupby(["year_added", "type"]).size().unstack(fill_value=0))
added_per_year = added_per_year.loc[2015:2020]  # years with complete data
print("\nTitles added to Netflix per year:")
print(added_per_year)

# ---------------------------------------------------------------------------
# 4. Top producing countries (a title can list several countries)
# ---------------------------------------------------------------------------
countries = netflix["country"].dropna().str.split(", ").explode().str.strip().str.rstrip(",")
top_countries = countries[countries != ""].value_counts().head(10)
print("\nTop 10 countries by number of titles:")
print(top_countries)

# ---------------------------------------------------------------------------
# 5. Charts
# ---------------------------------------------------------------------------
os.makedirs(CHARTS_DIR, exist_ok=True)

top_categories = pd.Series(category_counts).head(15).sort_values()
plt.figure(figsize=(10, 6))
plt.barh(top_categories.index, top_categories.values, color="#b20710")
plt.title("Top 15 Netflix categories by number of titles")
plt.xlabel("Number of titles")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "top_categories.png"), dpi=120)
plt.close()

pure = pd.Series(pure_counts).sort_values()
plt.figure(figsize=(9, 5))
plt.barh(pure.index, pure.values, color="#221f1f")
plt.title("Number of \"pure\" titles per category")
plt.xlabel("Number of titles")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "pure_categories.png"), dpi=120)
plt.close()

added_per_year.index = added_per_year.index.astype(int)
added_per_year.plot(kind="bar", figsize=(9, 5), color=["#b20710", "#221f1f"], rot=0)
plt.title("Movies and TV shows added to Netflix per year")
plt.xlabel("Year added")
plt.ylabel("Number of titles")
plt.legend(title="")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "added_per_year.png"), dpi=120)
plt.close()

top_countries.sort_values().plot(kind="barh", figsize=(9, 5), color="#b20710")
plt.title("Top 10 countries by number of Netflix titles")
plt.xlabel("Number of titles")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "top_countries.png"), dpi=120)
plt.close()

print(f"\nCharts saved in the '{CHARTS_DIR}' folder.")
