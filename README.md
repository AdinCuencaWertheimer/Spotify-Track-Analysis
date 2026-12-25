# Spotify Tracks: Exploratory Data Analysis
An exploratory data analysis project examining the relationship between Spotify track characteristics and popularity using Python.

## Project Overview
This project investigates how musical characteristics relate to track popularity through statistical analysis and data visualization. Using a dataset of Spotify tracks, I explored popularity distributions, compared audio features, and examined correlations to identify patterns within the data.

## Research Questions
- How is track popularity distributed?
- Is danceability associated with track popularity?
- Does energy have a relationship with popularity?
- Which audio features have the strongest correlations with popularity?
- What patterns emerge across different musical characteristics?

## Dataset
- **Source:** Spotify Tracks Dataset (Kaggle)
- **Records:** 6,097 rows, including one missing popularity value
- **Valid popularity records:** 6,096
- **Features:** Danceability, energy, loudness, speechiness, acousticness, instrumentalness, liveness, valence, tempo, duration, and popularity.

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## Visualizations
### Track Popularity Distribution

![Popularity Distribution](visualizations/popularity_distribution.png)

### Popularity Distribution Excluding Zero

![Popularity Excluding Zero](visualizations/popularity_excluding_zero.png)

### Danceability vs. Popularity

![Danceability vs Popularity](visualizations/danceability_vs_popularity.png)

### Energy vs. Popularity

![Energy vs Popularity](visualizations/energy_vs_popularity.png)

### Audio Feature Correlations

![Feature Correlations](visualizations/feature_correlations.png)

## Key Findings
- Danceability has a weak negative correlation with popularity (r = -0.117).
- Energy has a weak negative correlation with popularity (r = -0.167).
- Valence has the strongest negative correlation among the analyzed features (r = -0.218).
- Acousticness has a weak positive correlation with popularity (r = 0.142).
- Overall, individual audio features show relatively weak linear relationships with popularity.

## Methodology & Limitations
The analysis uses descriptive statistics, histograms, regression plots, and Pearson correlation coefficients.

Correlations describe associations rather than causation. Track popularity may be influenced by many factors beyond audio characteristics, and these results should be interpreted within the limitations of the dataset.

## Running the Analysis

### 1. Clone the repository

```bash
git clone https://github.com/AdinCuencaWertheimer/Spotify-Track-Analysis.git
cd Spotify-Track-Analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python spotify_eda.py
```

The script reads `spotify_tracks.csv` and saves the generated visualizations in the `visualizations/` directory.

## Project Goals

Develop practical experience in exploratory data analysis, statistical interpretation, data visualization, and Python-based data manipulation.
