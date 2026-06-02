  ##: Create a multi-panel figure with matplotlib: bar chart, line chart, pie chart, scatter plot on one 
import matplotlib.pyplot as plt
import numpy as np

categories = ['A', 'B', 'C', 'D']
values = [19, 23, 15, 30]
x = np.linspace(0, 10, 100)
y_line = np.sin(x)


fig, axs = plt.subplots(2, 2, figsize=(10,8))
axs[0,0].bar(categories, values, color= 'skyblue')
axs[0,0].set_title('Bar Chart')

axs[0, 1].plot(x, y_line, color='green')
axs[0, 1].set_title('Line chart')

axs[1, 0].pie(values, labels=categories, autopct='%1.1f%%', startangle=90)
axs[1, 0].set_title('Pie Chart')

axs[1, 1].scatter(np.random.rand(50), np.random.rand(50), alpha=0.5)
axs[1, 1].set_title('Scatter Plot')

plt.tight_layout()
plt.show()