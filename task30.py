##Install seaborn. Create: heatmap, box plot, violin plot, pair plot from a sample dataset
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('iris')
plt.figure(figsize=(8,6))
sns.heatmap(df.drop(columns='species').corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sns.boxplot(x='species', y='sepal_length', data=df)
plt.title("Sepal Length by Species (Box Plot)")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sns.violinplot(x='species', y='petal_width', data=df)
plt.title("Petal Width by Species (Violin Plot)")
plt.tight_layout()
plt.show()

sns.pairplot(df, hue='species', height=2.5)
plt.show()          