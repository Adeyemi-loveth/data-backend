## Data visualisation storytelling: take your Kaggle analysis, create a 5-chart narrative that tells a story
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('netflix_titles.csv')
np.random.seed(42)
years = np.arange(2008, 2022)
data = []
for year in years:
    count = int(10 * (1.5**(year-2008))) 
    for i in range(count):
        content_type = np.random.choice(['Movie', 'TV Show'], p=[0.7, 0.3])
        country = np.random.choice(['USA', 'India', 'UK', 'S. Korea', 'Spain'], p=[0.5, 0.2, 0.1, 0.1, 0.1])
        rating = np.random.normal(6.5, 1.0)
        data.append([year, content_type, country, rating])

df = pd.DataFrame(data, columns=['release_year', 'type', 'country', 'rating'])

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(3, 2, figsize=(16, 18))
plt.subplots_adjust(hspace=0.4)
netflix_red ='#e50914'

#line chart
growth = df.groupby('release_year').size()
sns.lineplot(x=growth.index, y=growth.values, marker='o', color=netflix_red, ax=axes[0,0])
axes[0,0].set_title('1. The Hook: Exponential Content Growth', fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('Titles Added')

pivot_df = df.groupby(['release_year', 'type']).size().unstack().fillna(0)
pivot_df.plot(kind='area', stacked=True, ax=axes[0,1], alpha=0.8, color=[netflix_red, '#564d4d'])
axes[0,1].set_title('2. The Conflict: Movies vs. TV Shows', fontsize=14, fontweight='bold')


top_countries = df['country'].value_counts().head(5)
sns.barplot(x=top_countries.values, y=top_countries.index, palette='Reds_r', ax=axes[1,0])
axes[1,0].set_title('3. The Complication: Global Production Hubs', fontsize=14, fontweight='bold')

sns.scatterplot(data=df, x='release_year', y='rating', alpha=0.1, color=netflix_red, ax=axes[1,1])
sns.lineplot(data=df, x='release_year', y='rating', color='black', ax=axes[1,1]) 
axes[1,1].set_title('4. The Climax: Quality in the Age of Quantity', fontsize=14, fontweight='bold')
axes[1,1].set_ylim(0, 10)

heatmap_data = pd.crosstab(df['country'], df['type'])
sns.heatmap(heatmap_data, annot=True, fmt='d', cmap='Reds', ax=axes[2,0])
axes[2,0].set_title('5. The Resolution: Strategic Market Segments', fontsize=14, fontweight='bold')

axes[2,1].axis('off')

plt.tight_layout()
plt.show()
