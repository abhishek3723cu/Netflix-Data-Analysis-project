import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Dataset
df = pd.read_csv('netflix_titles.csv')

# 2. Basic Information
print("Shape of dataset:", df.shape)
print("Column names:", df.columns.tolist())
print(df.info())
print(df.isnull().sum())  # Check missing values

# 3. Drop duplicates
df.drop_duplicates(inplace=True)

# 4. Convert 'date_added' to datetime
df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')

# 5. Fill missing values (if any)
df['country'].fillna('Unknown', inplace=True)
df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Unknown', inplace=True)

# ---------------------- ANALYSIS ----------------------

# 6. Count of Movies vs TV Shows
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x='type', palette='Set2')
plt.title('Count of Movies vs TV Shows')
plt.show()

# 7. Top 10 Countries Producing Content
top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(8, 4))
sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
plt.title('Top 10 Countries by Content Count')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.show()

# 8. Year-wise Content Added on Netflix
df['year_added'] = df['date_added'].dt.year
yearly_additions = df['year_added'].value_counts().sort_index()
plt.figure(figsize=(10, 5))
sns.lineplot(x=yearly_additions.index, y=yearly_additions.values)
plt.title('Content Added Each Year on Netflix')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.grid(True)
plt.show()

# 9. Top 10 Directors with Most Content
top_directors = df[df['director'] != 'Unknown']['director'].value_counts().head(10)
plt.figure(figsize=(8, 4))
sns.barplot(x=top_directors.values, y=top_directors.index)
plt.title('Top 10 Directors on Netflix')
plt.xlabel('Number of Titles')
plt.show()

# 10. Most Common Ratings
plt.figure(figsize=(8, 4))
sns.countplot(data=df, y='rating', order=df['rating'].value_counts().index[:10])
plt.title('Most Common Ratings')
plt.show()

# 11. Top 10 Genres (Listed_in)
from collections import Counter
genre_list = df['listed_in'].str.split(', ').sum()
top_genres = Counter(genre_list).most_common(10)
genres, counts = zip(*top_genres)
plt.figure(figsize=(8, 4))
sns.barplot(x=counts, y=genres)
plt.title('Top 10 Genres')
plt.xlabel('Number of Titles')
plt.show()

# 12. Most Frequent Cast Members (Optional - Heavy Computation)
from collections import Counter
cast_list = df['cast'].str.split(', ').sum()
cast_count = Counter(cast_list)
top_cast = cast_count.most_common(10)
print("Top 10 Most Frequent Actors/Actresses:")
for actor, count in top_cast:
    print(f"{actor}: {count} appearances")
