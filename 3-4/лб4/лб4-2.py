import numpy as np

matrix = np.random.randint(-10, 11, size=(8, 8))
print("1. Исходная матрица 8x8:")
print(matrix)

srow = 2  # Начинаю с 3 строки (индекс 2)
erow = 6    # Заканчиваю 6 строкой (индекс 5)
scol = 2
ecol = 6
central = matrix[srow:erow, scol:ecol]
print("\n2. Центральная часть матрицы 4x4:")
print(central)

minel = np.min(matrix)
print(f"\nМинимальный элемент матрицы: {minel}")

nomin = []
for i in range(matrix.shape[0]):
    if not np.any(matrix[i] == minel):
        nomin.append(i)
matrixnomin = matrix[nomin]
print("\n3. Матрица после удаления строк с минимальным элементом:")
print(matrixnomin)

min_row = np.full((1, matrix.shape[1]), minel)
matrix_with_min = np.vstack([min_row, matrix])
print("\n4. Матрица с добавленной строкой из минимального элемента:")
print(matrix_with_min)

tsum = np.sum(matrix)
average = np.mean(matrix)
print(f"\n5. Сумма всех элементов: {tsum}")
print(f"Среднее арифметическое: {average:.2f}")