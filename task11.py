##Create a histogram and a scatter plot using matplotlib from your student data. Save as PNG

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
student_scores = np.random.randint(50, 100, 50)
study_hours = np.random.randint(1, 10, 50)

plt.figure(figsize=(8, 6))
plt.hist(student_scores, bins=10, edgecolor= 'black')
plt.title('Distribution of student scores')
plt.xlabel('Score')
plt.ylabel('Frequency')
plt.savefig('histogram.png')
# print(plt.show())

plt.figure(figsize=(8,6))
plt.scatter(study_hours, student_scores, color= 'blue')
plt.title('Students scores vs study hours ')
plt.xlabel('study hours')
plt.ylabel('scores')
plt.savefig('scatterplot.png')
print(plt.show())


