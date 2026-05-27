def main():
    """Основная функция программы для учёта заказов."""
    orders = {}

    # FIXME: Добавлена проверка ввода количества заказов
    # n = int(input("Введите количество заказов: "))
    while True:
        try:
            n_input = input("Введите количество заказов: ")
            if not n_input.strip():
                print("Ошибка: введите число.")
                continue
            n = int(n_input)
            if n > 0:
                break
            else:
                print("Ошибка: количество заказов должно быть больше нуля.")
        except ValueError:
            print("Ошибка: введите целое число.")

    # FIXME: Добавлена проверка входных данных для заказов
    # for i in range(n):
    #     order_data = input(f"{i + 1} заказ: ")
    #     parts = order_data.split()
    #     customer = parts[0]
    #     pizza = parts[1]
    #     kolich = int(parts[2])
    for i in range(n):
        while True:
            order_input = input(f"{i + 1} заказ: ")

            if not order_input.strip():
                print("Ошибка: строка не может быть пустой.")
                continue

            parts = order_input.split()

            if len(parts) != 3:
                print("Ошибка: введите данные в формате: "
                      "Имя Пицца Количество")
                continue

            customer = parts[0]
            pizza = parts[1]

            try:
                quantity = int(parts[2])
                if quantity <= 0:
                    print("Ошибка: количество должно быть больше нуля.")
                    continue
            except ValueError:
                print("Ошибка: количество должно быть целым числом.")
                continue

            if not customer.isalpha():
                print(f"Ошибка: имя '{customer}' должно содержать "
                      f"только буквы.")
                continue

            if not pizza.isalpha():
                print(f"Ошибка: название пиццы '{pizza}' должно содержать "
                      f"только буквы.")
                continue

            # FIXME: Добавление данных в словарь
            # if customer not in orders:
            #     orders[customer] = {}
            # if pizza in orders[customer]:
            #     orders[customer][pizza] += kolich
            # else:
            #     orders[customer][pizza] = kolich
            if customer not in orders:
                orders[customer] = {}

            if pizza in orders[customer]:
                orders[customer][pizza] += quantity
            else:
                orders[customer][pizza] = quantity

            break

    # FIXME: Проверка наличия заказов перед выводом
    # sorted_customers = sorted(orders.keys())
    # for customer in sorted_customers:
    #     print(f"{customer}:")
    #     customer_orders = orders[customer]
    #     sorted_pizzas = sorted(customer_orders.keys())
    #     for pizza in sorted_pizzas:
    #         print(f"{pizza}: {customer_orders[pizza]}")
    if not orders:
        print("Нет данных о заказах.")
        return

    sorted_customers = sorted(orders.keys())
    for customer in sorted_customers:
        print(f"{customer}:")
        customer_orders = orders[customer]
        sorted_pizzas = sorted(customer_orders.keys())
        for pizza in sorted_pizzas:
            print(f"    {pizza}: {customer_orders[pizza]}")


if __name__ == "__main__":
    main()