import math

a = float(input("Введите коэффициент a: "))
b = float(input("Введите коэффициент b: "))
c = float(input("Введите коэффициент c: "))

if a == 0 and b == 0 and c == 0:
    print("Бесконечное множество решений")
elif a == 0 and b == 0:
    print("Нет решений")
elif a == 0:
    x = -c / b  # bx + c = 0
    print("Уравнение линейное")
    print("x =", x)
else:
    D = b ** 2 - 4 * a * c
    if D > 0: # Два корня
        x1 = (-b + math.sqrt(D)) / (2 * a)
        x2 = (-b - math.sqrt(D)) / (2 * a)
        print("Два корня:")
        print("x1 =", x1)
        print("x2 =", x2)
    elif D == 0: # Один корень
        x = -b / (2 * a)
        print("Один корень:")
        print("x =", x)
    else:
        print("Нет корней")