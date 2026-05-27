def main():
    """Основная функция программы для поиска страны по городу."""
    cities = {}
    # FIXME: Добавлена проверка ввода количества стран
    # k = int(input("Кол-во стран: "))
    while True:
        try:
            k_input = input("Кол-во стран: ")
            if not k_input.strip():
                print("Ошибка: введите число.")
                continue
            k = int(k_input)
            if k > 0:
                break
            else:
                print("Ошибка: количество стран должно быть больше нуля.")
        except ValueError:
            print("Ошибка: введите целое число.")

    # FIXME: Добавлена проверка входных данных для стран
    # country_data = input(f"{i + 1} страна: ").split()
    for i in range(k):
        while True:
            country_input = input(f"{i + 1} страна: ")
            if not country_input.strip():
                print("Ошибка: строка не может быть пустой.")
                continue

            country_data = country_input.split()
            if len(country_data) < 2:
                print("Ошибка: укажите страну и хотя бы один город.")
                continue

            country = country_data[0]
            country_cities = country_data[1:]

            # FIXME: Добавлена проверка на корректность названий городов
            has_valid_cities = False
            for city in country_cities:
                if not city.isalpha():
                    print(f"Предупреждение: '{city}' не является "
                          f"корректным названием города и будет "
                          f"пропущено.")
                    continue

                city_lower = city.lower()
                if city_lower in cities:
                    print(f"Предупреждение: город {city} уже добавлен "
                          f"для страны {cities[city_lower]}.")
                cities[city_lower] = country
                has_valid_cities = True

            if has_valid_cities:
                break
            else:
                print("Ошибка: не добавлено ни одного корректного города. "
                      "Повторите ввод.")


    # FIXME: Замена бесконечного цикла на фиксированное количество городов
    # counter = 1
    # while True:
    #     city = input(f"{counter} город: ")
    #     if city == "0":
    #         print("Программа завершена.")
    #         break
    for counter in range(1, 4):
        while True:
            city = input(f"{counter} город: ")

            # FIXME: Проверка на пустой ввод
            # if city_lower in cities:
            #     print(f"Город {city} расположен в стране {cities[city_lower]}.")
            # else:
            #     print(f"По городу {city} данных нет.")
            if not city.strip():
                print("Ошибка: название города не может быть пустым.")
                continue

            city_lower = city.lower()
            if city_lower in cities:
                print(f"Город {city} расположен в стране "
                      f"{cities[city_lower]}.\n")
            else:
                print(f"По городу {city} данных нет.\n")
            break


if __name__ == "__main__":
    main()