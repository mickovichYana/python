import random


def main():
    """Основная функция программы угадывания числа."""

    # FIXME: Добавлена проверка ввода максимального числа
    # n = int(input("Введите максимальное число: "))
    while True:
        try:
            n_input = input("Введите максимальное число: ")
            if not n_input.strip():
                print("Ошибка: введите число.")
                continue
            n = int(n_input)
            if n > 1:
                break
            else:
                print("Ошибка: число должно быть больше 1.")
        except ValueError:
            print("Ошибка: введите целое число.")

    secret_number = random.randint(1, n)
    possible_numbers = set(range(1, n + 1))

    # FIXME: Добавлен счётчик попыток для избежания бесконечного цикла
    max_attempts = n
    attempt = 0

    # FIXME: Добавлена проверка входных данных
    # while True:
    #     guess = input("Нужное число есть среди вот этих чисел: ")
    #     if guess == "помогите":
    #         break
    #     guess_set = set(map(int, guess.split()))
    while True:
        guess = input("Нужное число есть среди вот этих чисел: ")

        if guess.lower().strip() == "помогите":
            print("Программа завершена по запросу пользователя.")
            break

        if not guess.strip():
            print("Ошибка: введите числа через пробел или 'помогите'.")
            continue

        try:
            numbers_list = []
            for num_str in guess.split():
                num = int(num_str)
                if num < 1 or num > n:
                    print(f"Ошибка: число {num} вне диапазона 1-{n}.")
                    raise ValueError
                numbers_list.append(num)

            if len(numbers_list) != len(set(numbers_list)):
                print("Предупреждение: в вводе есть дубликаты, "
                      "они будут проигнорированы.")

            guess_set = set(numbers_list)
        except ValueError:
            print(f"Ошибка: введите только целые числа от 1 до {n} "
                  f"через пробел.")
            continue

        if not guess_set:
            print("Ошибка: введите хотя бы одно число.")
            continue

        # FIXME: Ответ Ивана и обновление множества возможных чисел:
        # if secret_number in guess_set:
        #     print("Ответ Ивана: Да")
        #     possible_numbers &= guess_set
        # else:
        #     print("Ответ Ивана: Нет")
        #     possible_numbers -= guess_set
        if secret_number in guess_set:
            print("Ответ Ивана: Да")
            possible_numbers &= guess_set
        else:
            print("Ответ Ивана: Нет")
            possible_numbers -= guess_set

        attempt += 1

        # FIXME: Проверка на угадывание числа
        if len(possible_numbers) == 1:
            print("Сергей угадал число!")
            break

        # FIXME: Защита от бесконечного цикла
        if attempt >= max_attempts:
            print(f"Достигнуто максимальное количество попыток ({max_attempts}).")
            break

    # FIXME: Вывод результата с проверкой
    # print("Иван мог загадать следующие числа:", *sorted(possible_numbers))
    if len(possible_numbers) == 1:
        print(f"Иван загадал число: {possible_numbers.pop()}")
    else:
        print("Иван мог загадать следующие числа:",
            *sorted(possible_numbers))


if __name__ == "__main__":
    main()