import matplotlib.pyplot as plt

categories = ['equipo1', 'Equipo2', 'Equipo3', 'Equipo4', 'Equipo5']
values = [19, 18, 16, 13, 12]

colors = ['blue', 'red', 'yellow', 'green', 'orange']

plt.bar(categories, values, color=colors)

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()