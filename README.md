# Netflix Movies and TV Shows: Findings and Recommendations

This is Week 4, the last part of my internship project on the Netflix titles dataset from Kaggle. In Week 1 I cleaned the data, in Week 2 I answered my questions with formulas and pivot tables, and in Week 3 I built five charts and a dashboard. This week I brought it all together in a short report: what the data is, what I asked, six key findings, three recommendations and the limits of the data.

**Report:** [`report/Netflix Findings and Recommendations Report.pdf`](report/Netflix%20Findings%20and%20Recommendations%20Report.pdf) (4 pages, also as `.docx`)
**Google Sheet (Week 2):** [Netflix Titles Analysis - Week 2](https://docs.google.com/spreadsheets/d/1oAdWLRP2wEk74giVIG81_ce-0lLXsU_oMJxcK9q7KsQ/edit)
**Dashboard (Week 3):** [Netflix Titles Dashboard - Week 3](https://docs.google.com/spreadsheets/d/1cGkgZ4gWyyeqyzxpkclmn7getyuhKnw7B53qCdxyT1c/edit)
**Dataset:** [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows) on Kaggle (CC0 public domain)

## About the data

8,793 movies and TV shows (6,128 movies and 2,665 TV shows) that were on Netflix up to 25 September 2021, after cleaning in Week 1. Each row has the type, title, director, cast, country, date added, release year, age rating, length, genres and a short description.

## Questions asked

| No. | Question |
|---|---|
| Q1 | How many titles did Netflix add each year from 2015 to 2021, and did movies or TV shows grow faster? |
| Q2 | Which 10 countries produce the most titles, and where does India rank? |
| Q3 | Which genres are most common, and are they different for movies and TV shows? |
| Q4 | Has the average movie length changed between older and newer releases? |
| Q5 | How long does a title take to reach Netflix after release, and is that gap getting shorter? |
| Q6 | Who is the catalogue made for, judging by age rating? |

## Key findings

| | Finding | Numbers |
|---|---|---|
| 1 | Growth peaked in 2019, and TV shows are a growing share of new titles | 82 titles added in 2015, 2,013 in 2019. TV share of new titles: 25.0% (2018) to 33.7% (2021) |
| 2 | The catalogue leans heavily on the United States, with India second | US 3,683 titles (41.9%), India 1,045 (11.9%), UK 805 |
| 3 | International titles are the top genre, but kids' content sits mostly in TV | International: 44.9% of movies, 50.6% of TV shows. Kids: 10.5% of movies, 16.8% of TV shows |
| 4 | Movies have got about 26 minutes shorter since the 1970s | 119.2 min (1970s) to 93.6 min (2020s); 50.4% run 90 to 119 min |
| 5 | Titles reach Netflix much later after release | Average gap 1.3 years (2015) to 5.8 years (2021) |
| 6 | Three in four titles are for teens or adults | 75.6% teens or adults, 6.4% all ages |

| 1. Titles added each year | 2. Top 10 countries |
|---|---|
| ![Titles added each year](images/chart1_titles_by_year.png) | ![Top 10 countries](images/chart2_top_countries.png) |
| **3. Genres, movies vs TV shows** | **4. Movie length** |
| ![Genres](images/chart4_genres_movies_vs_tv.png) | ![Movie length](images/chart5_movie_length.png) |
| **5. Years from release to Netflix (new this week)** | **6. Audience ratings** |
| ![Time to reach Netflix](images/chart6_time_to_netflix.png) | ![Audience ratings](images/chart3_audience_ratings.png) |

## Recommendations

1. **A streaming content team should add more family and kids' titles, starting with series.** Only 6.4% of titles are rated for all ages, and kids' content already does better as TV (16.8%) than as film (10.5%). Track the share of new additions rated for kids or all ages (23.4% of the catalogue today) on the dashboard.
2. **A production studio pitching to Netflix should lead with series and also offer its older library.** TV shows are the only type whose additions did not fall after 2019, and about 60% of 2021's additions came out in an earlier year.
3. **A government film or culture department should help local films and series reach streaming platforms.** International titles are the biggest genre, but after the US, India and the UK no country has more than 445 titles. Subtitling and dubbing grants and co-production support could help.

## Limitations

- The data is a snapshot up to 25 September 2021, so 2021 is a part year, and titles that had already left Netflix are missing.
- It shows what Netflix offers, not what people watch: there are no viewing figures.
- Netflix's library differs by country, and the dataset doesn't say which country it reflects.
- 829 titles (9.4%) have no country listed.
- A title with several countries or genres counts once for each.
- Length is only in minutes for movies; TV shows are measured in seasons.

## Check the numbers yourself

Every number in the report can be recomputed from the cleaned data. The script prints them all and draws the new chart (Figure 5).

```bash
pip install pandas matplotlib
python scripts/check_numbers.py data/netflix_titles_cleaned.csv images/
```

## Files

| Path | What it is |
|---|---|
| `report/Netflix Findings and Recommendations Report.pdf` | 4-page report (also as `.docx`) |
| `data/netflix_titles_cleaned.csv` | The cleaned data from Week 1 that the analysis uses |
| `scripts/check_numbers.py` | Recomputes every number in the report and draws Figure 5 |
| `images/` | The five Week 3 charts, the new time-to-Netflix chart and the dashboard |

## The whole project

| Week | Task |
|---|---|
| 1 | Data cleaning |
| 2 | Formulas and pivot tables |
| 3 | Data visualisation and dashboard |
| 4 | Findings and recommendations (this repo) |

## Tools

Excel, Google Sheets, Python (pandas, matplotlib), Word

---
Urmila Sirokha
