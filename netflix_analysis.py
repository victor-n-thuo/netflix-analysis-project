# Import necessary libraries for data manipulation and visualization
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. Data Loading and Cleaning ---

print("Attempting to load the dataset...")
# Use a try-except block for robust file loading
try:
    netflix_df = pd.read_csv("netflix_data.csv")
    print("Successfully loaded the dataset.")
except FileNotFoundError:
    print("Error: 'netflix_data.csv' not found. Please ensure the file is in the script's directory.")
    exit()

print("\nStarting data cleaning and preprocessing...")

# Standardize the 'date_added' column by removing leading/trailing whitespace
netflix_df['date_added'] = netflix_df['date_added'].str.strip()

# Convert 'date_added' to datetime objects for time-based analysis.
# 'errors='coerce'' will turn any unparseable dates into NaT (Not a Time).
netflix_df['date_added'] = pd.to_datetime(netflix_df['date_added'], errors='coerce')

# Drop rows with invalid 'date_added' values to ensure data integrity
netflix_df.dropna(subset=['date_added'], inplace=True)

# Extract the year from 'date_added' for yearly trend analysis
netflix_df['year_added'] = netflix_df['date_added'].dt.year.astype(int)

# Create separate DataFrames for movies and TV shows for specific analysis
netflix_movies = netflix_df[netflix_df['type'] == 'Movie'].copy()
netflix_tv_shows = netflix_df[netflix_df['type'] == 'TV Show'].copy()

# Clean the 'duration' column for movies for numerical analysis
# 1. Drop rows with missing duration values.
# 2. Convert the column to string type to ensure the .str accessor works reliably.
# 3. Remove the " min" suffix from each entry.
# 4. Convert the cleaned strings to integers.
netflix_movies.dropna(subset=['duration'], inplace=True)
netflix_movies['duration'] = netflix_movies['duration'].astype(str).str.replace(' min', '').astype(int)

print("Data cleaning complete.")


# --- 2. Data Analysis and Visualization ---

print("\nGenerating visualizations...")

# Configure a professional and consistent style for all plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 7)
plt.rcParams['font.size'] = 14
plt.rcParams['figure.facecolor'] = '#f0f0f0'

# VISUALIZATION 1: Content Type Distribution
# Goal: To show the proportion of movies vs. TV shows on Netflix.
plt.figure()
content_split = netflix_df['type'].value_counts()
plt.pie(content_split, labels=content_split.index, autopct='%1.1f%%', startangle=90, colors=['#b20710', '#221f1f'])
plt.title('Netflix Content Split: Movies vs. TV Shows', fontsize=18, fontweight='bold')
plt.ylabel('')
plt.savefig("content_split.png", bbox_inches='tight')
print("Saved 'content_split.png'")

# VISUALIZATION 2: Movie Duration Distribution
# Goal: To understand the common runtimes for movies available on Netflix.
plt.figure()
sns.histplot(netflix_movies['duration'], bins=30, kde=True, color='#b20710')
average_duration = netflix_movies['duration'].mean()
plt.axvline(average_duration, color='black', linestyle='--', linewidth=2, label=f'Average: {average_duration:.0f} min')
plt.title('Distribution of Movie Runtimes on Netflix', fontsize=18, fontweight='bold')
plt.xlabel('Duration (Minutes)')
plt.ylabel('Number of Movies')
plt.legend()
plt.savefig("movie_duration_distribution.png", bbox_inches='tight')
print("Saved 'movie_duration_distribution.png'")

# VISUALIZATION 3: Content Added Over Time
# Goal: To visualize the trend of content addition to Netflix over the years.
plt.figure()
content_by_year = netflix_df.groupby('year_added')['type'].value_counts().unstack().fillna(0)
content_by_year.plot(kind='line', marker='o', color={'Movie': '#b20710', 'TV Show': '#221f1f'})
plt.title('Content Added to Netflix Over Time', fontsize=18, fontweight='bold')
plt.xlabel('Year Added')
plt.ylabel('Number of Titles Added')
plt.legend(title='Content Type')
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.savefig("content_added_over_time.png", bbox_inches='tight')
print("Saved 'content_added_over_time.png'")

# VISUALIZATION 4: Top Genres for Movies and TV Shows
# Goal: To identify the most popular genres for each content type.
fig, axes = plt.subplots(1, 2, figsize=(20, 8))
fig.suptitle('Dominant Genres on Netflix by Content Type', fontsize=22, fontweight='bold')

# Subplot for Movie Genres
top_movie_genres = netflix_movies['genre'].value_counts().nlargest(10)
sns.barplot(x=top_movie_genres.values, y=top_movie_genres.index, ax=axes[0], palette='Reds_r')
axes[0].set_title('Top 10 Movie Genres', fontsize=16, fontweight='bold')
axes[0].set_xlabel('Number of Movies')
axes[0].set_ylabel('Genre')

# Subplot for TV Show Genres
top_tv_genres = netflix_tv_shows['genre'].value_counts().nlargest(10)
sns.barplot(x=top_tv_genres.values, y=top_tv_genres.index, ax=axes[1], palette='Greys_r')
axes[1].set_title('Top 10 TV Show Genres', fontsize=16, fontweight='bold')
axes[1].set_xlabel('Number of TV Shows')
axes[1].set_ylabel('')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig("top_genres_split.png", bbox_inches='tight')
print("Saved 'top_genres_split.png'")

print("\nAnalysis complete. All visualizations have been saved to the project directory.")