import matplotlib.pyplot as plt
import numpy as np

# Gerando 1000 idades simuladas focadas em torno dos 30 anos
idades = np.random.normal(loc=30, scale=5, size=1000)

# Criando o histograma (dividido em 20 barras)
plt.hist(idades, bins=20, color='green', edgecolor='black', alpha=0.7)

# Customização
plt.title("Distribuição de Idades dos Usuários")
plt.xlabel("Idade")
plt.ylabel("Quantidade de Pessoas (Frequência)")

plt.show()
