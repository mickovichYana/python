import numpy as np

m1 = np.random.randint(1, 11, size=10)
m2 = np.random.randint(1, 11, size=10)
print("Исходный массив m1:")
print(m1)
print("Исходный массив m2:")
print(m2)

onlym1 = np.setdiff1d(m1, m2)
onlym2 = np.setdiff1d(m2, m1)
m3 = np.union1d(onlym1, onlym2)
print("\n1. Массив m3 (элементы только в m1 или только в m2):")
print(m3)

m1modif = m1.copy()
for i in range(len(m1modif)):
    if m1modif[i] % 2 == 0 or m1modif[i] % 3 == 0:
        m1modif[i] = 1
print("\n2. Массив m1 после замены чисел кратных 2 или 3 на 1:")
print(m1modif)

combined = np.concatenate([m1, m2])
matrix = combined.reshape(4, 5)
print("\n3. Матрица 4x5 из объединенных массивов m1 и m2:")
print(matrix)

nocols = matrix[:, [1, 2, 4]]
print("\n4. Матрица после удаления 1 и 4 столбцов:")
print(nocols)

transpose = nocols.T
print("\n5. Транспонированная матрица:")
print(transpose)