import os


def read_words_from_file(filename):
    """Чтение слов из файла с проверками."""
    # FIXME: Добавлена проверка существования файла
    # with open(filename, 'r', encoding='utf-8') as file:
    #     lines = file.readlines()
    #     words = [word.strip() for word in lines]
    if not os.path.exists(filename):
        print(f"Ошибка: файл '{filename}' не найден.")
        return None

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла '{filename}'.")
        return None
    except UnicodeDecodeError:
        print(f"Ошибка: файл '{filename}' должен быть в кодировке UTF-8.")
        return None
    except Exception as e:
        print(f"Ошибка при чтении файла '{filename}': {e}")
        return None

    # FIXME: Проверка, что файл не пустой
    if not lines:
        print(f"Ошибка: файл '{filename}' пуст.")
        return None

    # FIXME: Очистка слов от пробелов и проверка на пустые строки
    words = []
    for i, word in enumerate(lines, 1):
        cleaned_word = word.strip()
        if not cleaned_word:
            print(f"Предупреждение: строка {i} в файле '{filename}' "
                  f"пуста и будет пропущена.")
            words.append("")
        else:
            if contains_digits(cleaned_word):
                print(f"Предупреждение: строка {i} в файле '{filename}' "
                      f"содержит цифры ('{cleaned_word}') и будет пропущена.")
                words.append("")
            else:
                words.append(cleaned_word)

    return words


def calculate_grade(percentage):
    """Вычисляет оценку по проценту правильных ответов."""
    # FIXME: Вынесено в отдельную функцию
    # Старый код: вычисление внутри main()
    if percentage >= 90:
        return 5
    elif percentage >= 70:
        return 4
    elif percentage >= 60:
        return 3
    else:
        return 2

# FIXME: Добавлена функция проверки на цифры
def contains_digits(text):
    """Проверяет, содержит ли строка цифры."""
    return any(char.isdigit() for char in text)

def main():
    """Основная функция программы тестирования."""
    # FIXME: Чтение файлов с проверками
    # with open('russian.txt', 'r', encoding='utf-8') as rus_file:
    #     russ_lines = rus_file.readlines()
    #     russ_words = [word.strip() for word in russ_lines]
    # with open('english.txt', 'r', encoding='utf-8') as eng_file:
    #     eng_lines = eng_file.readlines()
    #     eng_words = [word.strip() for word in eng_lines]
    russian_words = read_words_from_file('russian.txt')
    english_words = read_words_from_file('english.txt')

    # FIXME: Проверка, что оба файла прочитаны успешно
    if russian_words is None or english_words is None:
        print("Программа завершена из-за ошибки чтения файлов.")
        return

    # FIXME: Проверка соответствия количества слов в файлах
    if len(russian_words) != len(english_words):
        print("Ошибка: количество слов в файлах не совпадает.")
        print(f"Русских слов: {len(russian_words)}")
        print(f"Английских слов: {len(english_words)}")
        return

    total_words = len(russian_words)

    # FIXME: Проверка, что есть слова для тестирования
    if total_words == 0:
        print("Ошибка: нет слов для тестирования.")
        return

    # FIXME: Фильтрация пустых строк
    valid_pairs = []
    for i in range(total_words):
        if russian_words[i] and english_words[i]:
            valid_pairs.append((russian_words[i], english_words[i]))
        else:
            print(f"Предупреждение: строка {i + 1} пропущена из-за "
                  f"пустого слова в одном из файлов.")

    if not valid_pairs:
        print("Ошибка: после фильтрации не осталось слов для тестирования.")
        return

    total_valid = len(valid_pairs)

    # FIXME: Основной цикл тестирования
    correct = 0
    print("\nНачинаем тестирование!")

    for i, (rus_word, eng_word) in enumerate(valid_pairs, 1):
        print(f"\nСлово {i} из {total_valid}: {rus_word}")

        # FIXME: Проверка ввода перевода
        # answer = input("Ваш перевод: ")
        while True:
            answer = input("Ваш перевод: ").strip()
            # FIXME: Проверка на пустой ввод
            if not answer:
                print("Ошибка: перевод не может быть пустым. "
                      "Попробуйте ещё раз.")
                continue
            if contains_digits(answer):
                print("Ошибка: перевод не должен содержать цифр. "
                      "Попробуйте ещё раз.")
                continue
            break

        # FIXME: Сравнение с правильным ответом
        # if answer.lower() == eng_words[i].lower():
        if answer.lower() == eng_word.lower():
            print("Верно! ✓")
            correct += 1
        else:
            print(f"Неверно! ✗ Правильный ответ: {eng_word}")

    # FIXME: Вывод результатов
    print("\n" + "=" * 40)
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО!")

    # FIXME: Вычисление статистики
    # percent = (correct / total_words) * 100
    percentage = (correct / total_valid) * 100
    grade = calculate_grade(percentage)

    print(f"\nПравильных ответов: {correct} из {total_valid}")
    if total_valid != total_words:
        print(f"(Всего слов в файлах: {total_words}, "
              f"протестировано: {total_valid})")

    print(f"Процент выполнения: {percentage:.1f}%")

    # FIXME: Вывод оценки с комментарием
    # if percent >= 90:
    #     print("оценка: 5")
    grade_comments = {
        5: "Отлично!",
        4: "Хорошо!",
        3: "Удовлетворительно.",
        2: "Нужно ещё позаниматься."
    }
    print(f"Оценка: {grade} ({grade_comments[grade]})")


if __name__ == "__main__":
    main()