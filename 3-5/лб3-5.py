with open('russian.txt', 'r', encoding='utf-8') as rus_file:
    russ_lines = rus_file.readlines()
    russ_words = [word.strip() for word in russ_lines]
with open('english.txt', 'r', encoding='utf-8') as eng_file:
    eng_lines = eng_file.readlines()
    eng_words = [word.strip() for word in eng_lines]

correct = 0
total_words = len(russ_words)
print("Начинаем!")
for i in range(total_words):
    print(f"\nСлово {i + 1}: {russ_words[i]}")
    answer = input("Ваш перевод: ")
    if answer.lower() == eng_words[i].lower():
        print("Верно!")
        correct += 1
    else:
        print(f"Неверно! Правильно: {eng_words[i]}")
print("Итог!")
percent = (correct / total_words) * 100

print(f"Правильных ответов: {correct} из {total_words}")
print(f"Процент выполнения: {percent:.1f}%")
if percent >= 90:
    print("оценка: 5")
elif percent >= 75:
    print("оценка: 4")
elif percent >= 60:
    print("оценка: 3")
else:
    print("оценка: 2")