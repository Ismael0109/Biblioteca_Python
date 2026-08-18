import numpy as np
#Ex1
arr = np.arange(2, 25, 2)
print(arr)

arr = arr.reshape(3, -1)
print(arr)

#Ex2
arr2 = arr[-2:, 0:2]
print(arr2)

#Ex3
A = np.array([[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]])

B = np.array([10, 20, 30])

Resutl = A + B
print(Resutl)
#Formato 3 x 3 (3,3)

#Ex4
Soma = np.sum(A, axis=0)
print(Soma)

maior = np.max(A, axis=1)
print(maior)

#ERx5
notas = np.array([5.5, 8.0, 9.5, 4.0, 7.5, 6.0])
notas_maiores = notas[notas>=7]
print(notas_maiores)

formatado = np.where(notas < 7 , "Recuperação", "Aprovado")
print(formatado)