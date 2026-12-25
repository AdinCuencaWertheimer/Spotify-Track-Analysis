# Findings

## Histogram of Popularity

The dataset contains 6,096 tracks with valid popularity scores. Popularity ranges from 0 to 93, with a median of 43 and an average of approximately 36.31. The dataset also contains a substantial number of zero-popularity tracks.

## Histogram (Excluding Zeros)

After excluding tracks with zero popularity, the distribution focuses on tracks with a recorded popularity score above zero. This makes it easier to examine the popularity distribution among those tracks.

## Danceability vs. Popularity

Danceability has a weak negative correlation with popularity (r = -0.117). This suggests that danceability has little linear relationship with track popularity in this dataset.

## Energy vs. Popularity

Energy has a weak negative correlation with popularity (r = -0.167). Although the relationship is negative, its strength is limited, suggesting energy alone is not a strong indicator of popularity.

## Correlation Heatmap

Among the analyzed audio features, valence has the strongest negative correlation with popularity (r = -0.218). Acousticness has a weak positive correlation (r = 0.142), while loudness (r = -0.120), danceability (r = -0.117), and energy (r = -0.167) have weak negative correlations. Overall, the relationships are relatively weak.

## Dataset Limitations

The analysis uses a dataset of 6,097 rows, with one row missing a popularity value. Correlations describe associations, not causation. The results should not be interpreted as proof that any individual audio feature causes a track to become more or less popular.
