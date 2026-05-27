orders = {}
n = int(input("Введите количество заказов: "))

for i in range(n):
    order_data = input(f"{i + 1} заказ: ")
    parts = order_data.split()
    customer = parts[0]
    pizza = parts[1]
    kolich = int(parts[2])
    if customer not in orders:
        orders[customer] = {}
    if pizza in orders[customer]:
        orders[customer][pizza] += kolich
    else:
        orders[customer][pizza] = kolich
sorted_customers = sorted(orders.keys())
for customer in sorted_customers:
    print(f"{customer}:")
    customer_orders = orders[customer]
    sorted_pizzas = sorted(customer_orders.keys())
    for pizza in sorted_pizzas:
        print(f"{pizza}: {customer_orders[pizza]}")