s = input("Введите строку: ")
if s == "":
    print("Закодированная строка: ")
else:
    result = ""
    curr = s[0]
    counter = 1
    for i in range(1, len(s)):
        if s[i] == curr:
            counter += 1
        else:
            result += curr + str(counter)
            curr = s[i]
            counter = 1
    result += curr + str(counter)
    print("Закодированная строка:", result)