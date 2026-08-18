import matplotlib.pyplot as plt

fig, ax = plt.subplots()

categorias = ['A', 'B', 'C', 'D']
valores = [15, 30, 45, 10]

ax.bar(categorias, valores, color = 'lightblue')

plt.show()