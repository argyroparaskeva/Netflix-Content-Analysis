# Netflix Content Analysis

This repository contains a Python script that analyzes the Netflix catalogue: how titles are spread across categories, how many titles belong "purely" to one category, how the catalogue grew over time, and which countries produce the most content. It uses Pandas for the data processing and Matplotlib for the charts.

## Overview

The script reads `netflix_titles.csv` (about 7,800 movies and TV shows available on Netflix up to early 2021) and:

- Removes columns that are not needed for the analysis.
- Splits the `listed_in` field into one binary column per category (42 categories), using exact matching so that e.g. `TV Shows` is not counted inside `Korean TV Shows`.
- Counts the number of titles in each category.
- Finds "pure" titles: titles of a category that are not mixed with categories that change its character (for example, dramas that are not also comedies, musicals or family movies).
- Compares how many movies and TV shows were added to Netflix each year (2015–2020).
- Ranks the top 10 producing countries (titles with several countries count for each one).
- Saves four charts in the `charts/` folder.

## Results

| Category | All titles | "Pure" titles | Share |
|---|---:|---:|---:|
| Dramas | 2,106 | 1,328 | 63.1% |
| Comedies | 1,471 | 625 | 42.5% |
| Documentaries | 786 | 385 | 49.0% |
| Romantic Movies | 531 | 266 | 50.1% |
| Crime TV Shows | 427 | 300 | 70.3% |
| Horror Movies | 312 | 270 | 86.5% |

Some observations:

- Horror is the most "self-contained" category: almost 9 in 10 horror movies are not mixed with comedy, romance, drama or family content. Comedies are the opposite, with most of them blended with another category.
- Netflix added movies much faster than TV shows until 2019, but in 2020 movie additions dropped while TV show additions kept growing.
- The United States leads by far, followed by India and the United Kingdom.

![Top categories](charts/top_categories.png)
![Pure categories](charts/pure_categories.png)
![Added per year](charts/added_per_year.png)
![Top countries](charts/top_countries.png)

## How to Use

1. Clone this repository to your local machine.
2. Install the dependencies: `pip install -r requirements.txt`.
3. Run the script: `python netflix_analysis.py`.
4. Review the console output and the charts generated in the `charts/` folder.

## Dataset

The dataset is the [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows) dataset by Shivam Bansal (CC0: Public Domain), in the version published by [TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/master/data/2021/2021-04-20).

## Dependencies

- Python 3.x
- Pandas
- Matplotlib

## Contribution

Contributions are welcome! If you find any issues or have suggestions for improvements, feel free to open an issue or submit a pull request.

## License

This project is licensed under the [MIT License](LICENSE).
