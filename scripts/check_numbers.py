"""
Week 4: re-checks every number used in the findings report.

It reads the cleaned data from Week 1 and recomputes the figures from
Weeks 2 and 3 that the six findings rely on, so anyone can confirm them.
It also draws the one new chart in the report (time to reach Netflix).

Usage:
    python scripts/check_numbers.py data/netflix_titles_cleaned.csv images/
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE = "#2A7DE1"     # movies (same as Week 3)
ORANGE = "#F07432"   # TV shows (same as Week 3)
SLATE = "#3D4B66"    # all titles (same as the Week 3 country chart)
INK = "#1F2937"
GREY = "#6B7280"


def count_in_list(series, name):
    """Count rows where `name` is one item of a comma-separated list.
    Same logic as the four COUNTIFs in Week 2, so 'Germany' does not
    match 'West Germany'."""
    items = series.fillna("").str.split(",").apply(lambda xs: [x.strip() for x in xs])
    return int(items.apply(lambda xs: name in xs).sum())


def main(csv_path, img_dir):
    df = pd.read_csv(csv_path)
    df["date_added"] = pd.to_datetime(df["date_added"])
    df["year_added"] = df["date_added"].dt.year
    df["years_to_netflix"] = df["year_added"] - df["release_year"]
    movies = df[df["type"] == "Movie"]
    tv = df[df["type"] == "TV Show"]

    print("=== About the data")
    print(f"Titles: {len(df):,}  movies: {len(movies):,}  TV shows: {len(tv):,}")
    print(f"Added between {df.date_added.min():%d %b %Y} and {df.date_added.max():%d %b %Y}")
    print(f"Release years {df.release_year.min()} to {df.release_year.max()}")

    print("\n=== Finding 1: titles added each year")
    by_year = (df[df.year_added.between(2015, 2021)]
               .pivot_table(index="year_added", columns="type", values="show_id",
                            aggfunc="count"))
    by_year["Total"] = by_year.sum(axis=1)
    by_year["TV share %"] = (by_year["TV Show"] / by_year["Total"] * 100).round(1)
    print(by_year)

    print("\n=== Finding 2: top 10 countries")
    countries = (df["country"].str.split(",").explode().str.strip()
                 .loc[lambda s: s.ne("Unknown")].unique())
    counts = pd.Series({c: count_in_list(df["country"], c) for c in countries})
    counts = counts.sort_values(ascending=False)
    top = counts.head(10)
    for c, n in top.items():
        print(f"{c:<16}{n:>6,}  {n / len(df) * 100:5.1f}%")
    print(f"Unknown country: {(df.country == 'Unknown').sum():,}")
    print(f"US vs India: {top.iloc[0] / top.iloc[1]:.1f}x")
    print(f"Countries and regions: {len(counts)}")

    print("\n=== Finding 3: genres, share of movies vs TV shows")
    pairs = {
        "International": ("International Movies", "International TV Shows"),
        "Drama": ("Dramas", "TV Dramas"),
        "Comedy": ("Comedies", "TV Comedies"),
        "Documentary": ("Documentaries", "Docuseries"),
        "Kids & family": ("Children & Family Movies", "Kids' TV"),
        "Action & adventure": ("Action & Adventure", "TV Action & Adventure"),
    }
    for label, (m, t) in pairs.items():
        nm = count_in_list(movies["listed_in"], m)
        nt = count_in_list(tv["listed_in"], t)
        print(f"{label:<20} movies {nm:>5,} ({nm / len(movies) * 100:4.1f}%)   "
              f"TV {nt:>5,} ({nt / len(tv) * 100:4.1f}%)")

    print("\n=== Finding 4: audience ratings")
    groups = {
        "Adults": ["TV-MA", "R", "NC-17"],
        "Teens": ["TV-14", "PG-13"],
        "Older kids": ["TV-PG", "PG", "TV-Y7", "TV-Y7-FV"],
        "All ages": ["TV-Y", "TV-G", "G"],
        "Not rated": ["NR"],
    }
    for g, codes in groups.items():
        n = df["rating"].isin(codes).sum()
        print(f"{g:<12}{n:>6,}  {n / len(df) * 100:5.1f}%")
    teen_adult = df["rating"].isin(groups["Adults"] + groups["Teens"]).sum()
    print(f"Teens or adults: {teen_adult / len(df) * 100:.1f}%")
    for name, part in (("Movies", movies), ("TV shows", tv)):
        n = part["rating"].isin(groups["All ages"]).sum()
        print(f"All ages among {name}: {n:,} ({n / len(part) * 100:.1f}%)")

    print("\n=== Finding 5: movie length")
    m = movies.copy()
    m["decade"] = (m.release_year // 10) * 10
    print(m.groupby("decade")["duration_value"].agg(["mean", "count"]).round(1))
    print(f"Average movie: {m.duration_value.mean():.1f} min")
    share = m.duration_value.between(90, 119).mean() * 100
    print(f"90 to 119 min: {share:.1f}%")
    print(f"90 to 104 min: {m.duration_value.between(90, 104).sum():,} movies")

    print("\n=== Finding 6: time to reach Netflix")
    gap = (df[df.year_added.between(2015, 2021)].groupby("year_added")
           .agg(avg_gap=("years_to_netflix", "mean"),
                same_year=("years_to_netflix", lambda s: (s == 0).mean() * 100),
                titles=("show_id", "count")).round(1))
    print(gap)
    print(f"All titles: {df.years_to_netflix.mean():.1f} years")

    # New chart for finding 6, styled like the Week 3 charts
    img_dir = Path(img_dir)
    img_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "Carlito", "font.size": 13})
    fig, ax = plt.subplots(figsize=(9.6, 4.6), dpi=150)
    years = gap.index.astype(int)
    # One series (all titles), so slate like the Week 3 country chart, no legend
    bars = ax.bar(years, gap["avg_gap"], color=SLATE, width=0.6, zorder=3)
    for b, v in zip(bars, gap["avg_gap"]):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.12, f"{v:.1f}",
                ha="center", va="bottom", color=INK, fontsize=14)
    ax.set_ylabel("Average years after release", color=GREY)
    ax.set_xlabel("Year added to Netflix (2021 data ends on 25 September)", color=GREY)
    ax.set_xticks(years)
    ax.set_ylim(0, 7)
    ax.grid(axis="y", color="#E5E7EB", zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#9CA3AF")
    ax.tick_params(colors=GREY, length=0)
    ax.set_title("How many years after release titles reach Netflix",
                 fontsize=18, fontweight="bold", color=INK, pad=14)
    fig.tight_layout()
    out = img_dir / "chart6_time_to_netflix.png"
    fig.savefig(out, facecolor="white")
    print(f"\nSaved {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "images")
