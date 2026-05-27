first = input("Первая строка: ")
second = input("Вторая строка: ")

if len(first) != len(second):
    print("Первую строку нельзя получить из второй с помощью циклического сдвига")
else:
    doubledsecond = second + second
    if first in doubledsecond:
        position = doubledsecond.find(first)
        print(f"Первая строка получается из второй со сдвигом {position}")
    else:
        print("Первую строку нельзя получить из второй с помощью циклического сдвига")