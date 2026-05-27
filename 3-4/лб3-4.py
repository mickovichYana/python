import zipfile
from collections import Counter

with zipfile.ZipFile('voyna-i-mir.zip', 'r') as archive:
    files_in_archive = archive.namelist() # Получаю список всех файлов в архиве
    with archive.open(files_in_archive[0]) as file:
        file_content = file.read()
        # Пробую разные кодировки для русскоязычного текста
        try:
            text = file_content.decode('utf-8')
        except:
            text = file_content.decode('cp1251')

letters_count = Counter()
total_letters = 0
for character in text:
    if character.isalpha():
        letters_count[character] += 1
        total_letters += 1
sorted_result = sorted(letters_count.items(),
                       key=lambda item: item[1])
with open('result.txt', 'w', encoding='utf-8') as result_file:
    for letter, count in sorted_result:
        frequency = count / total_letters
        result_file.write(f"{letter} {frequency:.8f}\n")

print("Готово! Статистика сохранена в файл 'result.txt'")