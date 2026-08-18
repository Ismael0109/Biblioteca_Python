import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Criando um DataFrame de exemplo
dados = {
    'Vendas_A': [10, 15, 14, 20],
    'Vendas_B': [5, 12, 18, 25]
}
df = pd.DataFrame(dados, index=['Jan', 'Fev', 'Mar', 'Abr'])
'''
# Plotagem direta via Pandas
df.plot()
plt.title("Vendas por Mês")
plt.show()
'''
# 1. Criamos a grade com o Matplotlib
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))

# 2. Mandamos o Pandas desenhar no PRIMEIRO gráfico (axes[0])
df.plot(kind='line', ax=axes[0])
axes[0].set_title("Gráfico de Linha (Matplotlib + Pandas)")

# 3. Mandamos o Pandas desenhar no SEGUNDO gráfico (axes[1])
df.plot(kind='bar', ax=axes[1], color=['blue', 'orange'])
axes[1].set_title("Gráfico de Barras")

plt.tight_layout()
plt.show()