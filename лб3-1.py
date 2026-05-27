cities = {}
k = int(input("Кол-во стран: "))

for i in range(k):
    country_data = input(f"{i + 1} страна: ").split()
    country = country_data[0]
    country_cities = country_data[1:]
    for city in country_cities:
        cities[city.lower()] = country
counter = 1
while True:
    city = input(f"{counter} город: ")
    if city == "0":
        print("Программа завершена.")
        break
    city_lower = city.lower()
    if city_lower in cities:
        print(f"Город {city} расположен в стране {cities[city_lower]}.")
    else:
        print(f"По городу {city} данных нет.")
    counter += 1