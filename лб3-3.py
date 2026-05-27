import random

n = int(input("Введите максимальное число: "))
secret_number = random.randint(1, n)
possible_numbers = set(range(1, n + 1))
while True:
    guess = input("Нужное число есть среди вот этих чисел: ")
    if guess == "помогите":
        break
    guess_set = set(map(int, guess.split()))
    if secret_number in guess_set:
        print("Ответ Ивана: Да")
        possible_numbers &= guess_set
    else:
        print("Ответ Ивана: Нет")
        possible_numbers -= guess_set
    if len(possible_numbers) == 1:
        print("Сергей угадал число!")
        break
print("Иван мог загадать следующие числа:", *sorted(possible_numbers))