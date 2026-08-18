'''import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 11)
y = x * x # Quadrado de x

# 1. Criamos a Figura (fig) e o Gráfico (ax) simultaneamente
fig, ax = plt.subplots()

# 2. Chamamos os métodos a partir do objeto 'ax' (o gráfico)
ax.plot(x, y, color='blue', label='x²', linestyle= '-', marker = '.')

# 3. Customizações na Orientação a Objetos usam o prefixo 'set_'
ax.set_title("Gráfico Orientado a Objetos")
ax.set_xlabel("Valores de X")
ax.set_ylabel("X ao Quadrado")
ax.legend() # Mostra a legenda definida no ax.plot

ax.set_yticks([0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100])

ax.annotate('Mensagem',
        xy = (5, 25),
        xytext = (0, 28),
        arrowprops = dict(facecolor='black', shrink = 1)
    )
# 4. Exibe a figura
plt.show()'''

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 10)
'''
# Criando uma grade com 2 linhas e 2 colunas
fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(8, 6))

# 'axes' agora é uma matriz NumPy 2x2. Acessamos cada gráfico por índices:
axes[0, 0].plot(x, x, color='blue')       # Linha 0, Coluna 0 (Topo-Esquerda)
axes[0, 0].set_title("Linear")

axes[0, 1].plot(x, x**2, color='red')     # Linha 0, Coluna 1 (Topo-Direita)
axes[0, 1].set_title("Quadrático")

axes[1, 0].plot(x, x**3, color='green')   # Linha 1, Coluna 0 (Base-Esquerda)
axes[1, 0].set_title("Cúbico")


axes[1, 1].plot(x, np.sqrt(x), color='k') # Linha 1, Coluna 1 (Base-Direita)
axes[1, 1].set_title("Raiz Quadrada")


# Ajusta o espaçamento automaticamente para os textos não se sobreporem
plt.tight_layout()
plt.show()'''

fig = plt.figure()

# Cria 1 linha, 2 colunas, e ativa o gráfico 1
plt.subplot(1, 2, 1)
plt.plot(x, x, color='blue')
plt.title("Gráfico 1")

# Continua na grade de 1 linha, 2 colunas, mas ativa o gráfico 2
plt.subplot(1, 2, 2)
plt.plot(x, x**2, color='red')
plt.title("Gráfico 2")

plt.show()