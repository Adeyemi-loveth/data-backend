## Use pandas to analyse a real dataset (Kaggle): load, clean, explore, answer 10 questions, create 5 visualisations
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('titanic.csv')
print("Shape:", df.shape)
print(df.head())

print("Missing values before cleaning:", df.isnull().sum())
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
df.drop(columns=['Cabin'], inplace=True)
df.dropna(inplace=True)
print("Missing values after cleaning: ", df.isnull().sum())
print("Data types", df.dtypes)

survival_rate = df['Survived'].mean() * 100
print(f"Overall survival rate: {survival_rate}%")
q2 = df.groupby('Survived')['Age'].mean()
print(f"Average age - survived: {q2[1]:.1f}, Did not survive: {q2[0]:.1f}")
q3 = q3 = df.groupby('Pclass')['Survived'].mean() * 100
print(f" Survival rate by class:{q3.round(1)}")
q4 = df.groupby('Sex')['Survived'].mean() * 100
print(f" Survival rate by gender:{q4.round(1)}")

df['FamilySize'] = df['SibSp'] + df['Parch']
df['TravelledAlone'] = df['FamilySize'] == 0
q5 = df['TravelledAlone'].value_counts()
print(f" Travelled alone: {q5[True]}, With family: {q5[False]}")

q6 = df.groupby('TravelledAlone')['Survived'].mean() * 100
print(f" Survival rate — Alone: {q6[True]:.1f}%, With family: {q6[False]:.1f}%")

q7 = pd.cut(df['Age'], bins=[0,12,18,35,60,100],
            labels=['Child','Teen','Young Adult','Adult','Senior'])
print(f" Passengers by age group:{q7.value_counts().sort_index()}")

q8 = df.groupby('Pclass')['Fare'].mean()
print(f" Average fare by class:{q8.round(2)}")

q9 = df.groupby('Embarked')['Survived'].mean() * 100
print(f" Survival rate by embarkation port:{q9.round(1)}")

q10 = df.groupby(['Pclass','Sex'])['Survived'].mean() * 100
print(f" Survival rate by class and gender:{q10.round(1)}")

plt.figure(figsize=(6, 4))
sns.countplot(x='Survived', data=df, palette='Set2')
plt.xticks([0, 1], ['Did Not Survive', 'Survived'])
plt.title('Overall Survival Count')
plt.ylabel('Number of Passengers')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(x='Pclass', y='Survived', hue='Sex', data=df, palette='Set1')
plt.title('Survival Rate by Class and Gender')
plt.xlabel('Passenger Class')
plt.ylabel('Survival Rate')
plt.legend(title='Gender')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x='Age', hue='Survived', bins=30,
             kde=True, palette='Set2')
plt.title('Age Distribution by Survival')
plt.xlabel('Age')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x='Pclass', y='Fare', data=df, palette='coolwarm')
plt.title('Fare Distribution by Passenger Class')
plt.xlabel('Passenger Class')
plt.ylabel('Fare')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
numeric_df = df.select_dtypes(include='number')
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Feature Correlation Heatmap')
plt.tight_layout()
plt.show()