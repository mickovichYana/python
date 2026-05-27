number = float(input("Введите число: "))
if number == 0:
    print("Формат плавающей точки: x = 0.0 * 10 ** 0")
else:
    if number < 0:
        znak = -1
    else:
        znak = 1
    absolznach = abs(number)
    stepen = 0

    # Если число >= 1, делим на 10 пока не получим число от 1 до 10
    if absolznach >= 1:
        while absolznach >= 10:
            absolznach /= 10
            stepen += 1
    # Если число < 1, умножаем на 10 пока не получим число от 1 до 10
    else:
        while absolznach < 1:
            absolznach *= 10
            stepen -= 1
    mantissa = znak * absolznach
    mantissa = round(mantissa, 15)
    if abs(mantissa) >= 10:
        mantissa /= 10
        stepen += 1
    elif 0 < abs(mantissa) < 1:
        mantissa *= 10
        stepen -= 1
    mantissa = mantissa if mantissa % 1 != 0 else int(mantissa)
    print(f"Формат плавающей точки: x = {mantissa} * 10 ** {stepen}")