
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "DATA_PATH = BASE_DIR / "spotify_tracks.csv""
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Remove unnecessary index column
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# Remove rows missing popularity
df = df.dropna(subset=["popularity"])

# General dataset information
print("Dataset Overview")
print(df.info())

print("\nDescriptive Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

# Visualization 1: Popularity distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["popularity"], bins=40, kde=True)
plt.title("Distribution of Spotify Track Popularity")
plt.xlabel("Popularity")
plt.ylabel("Number of Tracks")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "popularity_distribution.png", dpi=150)
plt.close()

# Visualization 2: Popularity excluding zero
plt.figure(figsize=(10, 6))
sns.histplot(
    df.loc[df["popularity"] > 0, "popularity"],
    bins=40,
    kde=True
)
plt.title("Track Popularity Excluding Zero-Popularity Tracks")
plt.xlabel("Popularity")
plt.ylabel("Number of Tracks")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "popularity_excluding_zero.png", dpi=150)
plt.close()

# Visualization 3: Danceability vs popularity
plt.figure(figsize=(9, 6))
sns.regplot(
    data=df,
    x="danceability",
    y="popularity",
    scatter_kws={"alpha": 0.25},
    line_kws={"linewidth": 2}
)
plt.title("Danceability vs. Track Popularity")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "danceability_vs_popularity.png", dpi=150)
plt.close()

# Visualization 4: Energy vs popularity
plt.figure(figsize=(9, 6))
sns.regplot(
    data=df,
    x="energy",
    y="popularity",
    scatter_kws={"alpha": 0.25},
    line_kws={"linewidth": 2}
)
plt.title("Energy vs. Track Popularity")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "energy_vs_popularity.png", dpi=150)
plt.close()

# Visualization 5: Feature correlations
numeric_columns = [
    "popularity", "danceability", "energy", "loudness",
    "speechiness", "acousticness", "instrumentalness",
    "liveness", "valence", "tempo", "duration_ms"
]

correlations = df[numeric_columns].corr()

plt.figure(figsize=(11, 8))
sns.heatmap(
    correlations,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0
)
plt.title("Correlation Between Spotify Audio Features")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "feature_correlations.png", dpi=150)
plt.close()

# Print correlations with popularity
print("\nCorrelations with Track Popularity")
print(
    correlations["popularity"]
    .sort_values(ascending=False)
)

print(f"\nAnalysis complete. Visualizations saved to: {OUTPUT_DIR}")
