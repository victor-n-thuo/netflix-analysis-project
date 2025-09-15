# An Analysis of the Netflix Content Library

### A strategic overview to inform content production pitches for the Netflix platform.



### 1. Project Objective

This analysis was conducted for "Streamlytics Consulting" to provide data-driven insights for a client—a production company aiming to pitch new content to Netflix. The goal is to understand the composition of the Netflix library to identify trends and strategic opportunities. This report answers key questions about content type, ideal movie duration, and dominant genres.

*   **Stakeholder:** Head of Content Strategy
*   **Tools Used:** Python (Pandas, Matplotlib, Seaborn) for data cleaning, analysis, and visualization.
*   **Dataset:** `netflix_data.csv`, a snapshot of the Netflix library containing over 7,700 titles.

### 2. Executive Summary

An analysis of the Netflix library reveals a content strategy heavily favoring **movies, which make up over 70% of the catalog**. However, the rate of TV show additions has significantly accelerated since 2016, indicating a strategic shift towards episodic content. The ideal runtime for a feature film pitch is between **80 and 120 minutes**, which captures the bulk of Netflix's current movie offerings. **Dramas and Comedies** dominate both film and television genres, representing the safest and most common content categories for a production pitch.

### 3. Analysis & Key Findings

The analysis followed a structured process of data cleaning, exploratory analysis, and visualization to derive actionable insights.

#### Phase 1: Data Cleaning and Preparation
The raw dataset required several steps to prepare it for analysis:
*   **Filtered Data:** Separated the dataset into two primary DataFrames: one for 'Movie' and one for 'TV Show'.
*   **Cleaned `duration` Column:** Converted the `duration` column for movies (e.g., "94 min") into a clean integer format.
*   **Processed `date_added` Column:** Converted the `date_added` string into a datetime object and extracted the year to analyze content trends over time.

#### Phase 2: Exploratory Data Analysis & Visualizations

**Finding 1: The Netflix Library is Dominated by Movies**

Movies constitute the vast majority of the content available on Netflix. This indicates that while Netflix is investing heavily in original series, its library foundation is built on a large and diverse collection of feature films.

![Movies vs TV Shows](content_split.png)

**Finding 2: Most Netflix Movies Run Between 80-120 Minutes**

The distribution of movie runtimes is heavily concentrated around the 90-100 minute mark, with an average runtime of 99 minutes. This suggests a "sweet spot" for feature film length on the platform. Extremely short or long films are outliers.

![Movie Duration Distribution](movie_duration_distribution.png)

**Finding 3: TV Show Additions Have Accelerated, Catching Up to Movies**

While the total number of movies added each year still outpaces TV shows, the growth rate for TV show additions has been dramatic since 2016. This signals a clear strategic pivot by Netflix to bolster its library of episodic, binge-watchable content.

![Content Added Over Time](content_added_over_time.png)

**Finding 4: International Dramas, Comedies, and Documentaries Reign Supreme**

A look at the top genres reveals a strong preference for universally appealing categories. When broken down by content type, "International" becomes a key descriptor, highlighting Netflix's global content acquisition strategy.

![Top Genres](top_genres_split.png)


### 4. Strategic Recommendations

Based on the analysis, the following recommendations are provided to the production company:

1.  **Pitch Feature Films in the "Sweet Spot":** For the highest chance of acceptance, new movie pitches should target a runtime between **90 and 120 minutes**.
2.  **Focus on Globally Appealing Genres:** Pitches should focus on **Dramas and Comedies**. For a more niche but still viable option, consider a **Documentary** series. Adding an "International" element or appeal is a significant plus.
3.  **Consider Limited Series:** Given the rapid growth of TV show acquisitions, pitching a limited-run TV series (1-2 seasons) is a strong strategic move that aligns with Netflix's current focus on binge-worthy content.

### 5. Caveats & Assumptions

*   This analysis is based on a static dataset from a specific point in time and does not reflect real-time changes to the Netflix library.
*   The `genre` column often contains only the primary genre. A more detailed analysis could be done on sub-genres if the data were available.
*   Null values in the `director`, `cast`, and `country` columns were noted but did not impact the core analysis of content type, duration, and genre.