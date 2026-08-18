import matplotlib.pyplot as plt

# Dados de exemplo: Horas estudadas vs. Nota no exame
horas_estudo = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
notas_exame = [45, 50, 62, 60, 75, 78, 81, 85, 98, 95]

# Criando o scatter plot
plt.scatter(horas_estudo, notas_exame, color='blue', s=100, alpha=0.7)

# Customizando o gráfico
plt.title("Relação: Horas de Estudo vs. Nota Final")
plt.xlabel("Horas Estudadas")
plt.ylabel("Nota do Exame")
plt.grid(True)

# Exibindo o resultado
plt.show()
