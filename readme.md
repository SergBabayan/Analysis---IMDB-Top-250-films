# Analysis of "IMDb Top 250 Movies" Dataset

This document provides an analysis of the IMDb Top 250 movies dataset. The goal is to identify key characteristics and trends, including distribution by release year, ratings, and runtime.

## 1. Data Overview

The dataset contains information on 250 films and includes the following fields:

*   **Rank**: The film's position in the ranking (1 to 250).
*   **Title**: The name of the film.
*   **Release**: The year of release.
*   **Runtime**: The duration of the film.
*   **Rated**: The age rating (e.g., R, PG-13).
*   **Ratings**: The IMDb score (from 8.0 to 9.3).

### Key Statistics:

| Metric | Release Year | IMDb Rating | Runtime (min) |
| :--- | :--- | :--- | :--- |
| **Mean** | 1988 | 8.31 | 130 |
| **Minimum** | 1921 | 8.0 | 45 |
| **Maximum** | 2024 | 9.3 | 238 |
| **Median** | 1995 | 8.2 | 128 |

### Key Insights from the Data:

*   **Time Span**: The list covers films released over more than a century, from 1921 to 2024.
*   **Focus on Modern Films**: Half of the films on the list (the median) were released after 1995, indicating a preference for more contemporary movies.
*   **High-Quality Selection**: All films in the Top 250 have a rating of 8.0 or higher.
*   **Average Runtime**: The average film duration is approximately 2 hours and 10 minutes.
*   **Age Ratings**: The most common rating is **R**, accounting for 101 of the 250 films. This suggests that many highly-rated films are aimed at an adult audience.

---

## 2. Visual Analysis

### Distribution of Films by Year of Release

![Distribution of films by year](images/distribution_by_year.png)

*   **Peak Popularity**: The largest number of films in the Top 250 were released from the late 1990s to the late 2000s, with a peak in the 2000s.
*   **Rise of "Classics"**: Starting from the 1950s, there is a steady increase in the number of films from each decade that make it onto the list.

### Average Rating of Films by Year

![Average rating by year](images/average_rating_by_year.png)

*   **Outstanding Years**: The chart shows sharp peaks, indicating years that produced films with exceptionally high average ratings. For example, the spike in 1972 is likely related to the release of "The Godfather" (rating 9.2).
*   **Consistent Quality**: Despite fluctuations, the average rating has remained consistently high over the decades, mostly within the 8.1 to 8.5 range.

### Portrait of the "Ideal" Film (Decade × Duration)

![Portrait of the ideal film](images/ideal_film_heatmap.png)

*   **The "Golden Era" of Long Films**: The highest average ratings belong to films released in the **1970s** with a runtime of **150–180 minutes** (average rating of 9.20). This decade and format produced some of the most iconic films in history.
*   **Success of Very Long Films**: Movies with a runtime of **over 180 minutes (3+ hours)** also perform exceptionally well, especially those from the 1990s and 2000s (average ratings of 8.80 and 9.00, respectively).
*   **Short-form Success**: Films under **90 minutes** can also be highly successful, particularly in recent years (2020s decade, average rating of 8.60).

---

## Overall Conclusion

The analysis shows that the IMDb Top 250 is dominated by modern films (released after the 1990s) and is largely aimed at an adult audience (R-rated).

From a rating perspective, the "ideal" film is likely a drama or crime epic with a runtime of about 2.5–3 hours, made in the 1970s. However, long, epic films from other eras also consistently achieve top-tier ratings from critics and audiences.
