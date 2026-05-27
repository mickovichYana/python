def kollats(x):
    current = x
    while current != 1:
        yield current
        if current % 2 == 1:
            current = 3 * current + 1
        else:
            current = current // 2
    yield current

while True:
    user = input("Введите начальное число для последовательности Коллатца: ")
    if user.isdigit():
        x = int(user)
        if x > 0:
            break
        else:
            print("Число должно быть больше 0!")
    else:
        print("Введите целое положительное число!")
    print("Попробуйте еще раз.\n")

result = list(kollats(x))
print(f"Последовательность Коллатца для числа {x}:")
print(" ".join(str(num) for num in result))
