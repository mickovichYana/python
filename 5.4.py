def calculate_heights(tree, root):
    heights = {}

    def traverse(node, height):
        """Обход дерева в глубину."""
        heights[node] = height
        if node in tree:
            for child in tree[node]:
                traverse(child, height + 1)

    traverse(root, 0)
    return heights


def main():
    """Основная функция программы."""
    tree = {}
    all_people = set()
    children_set = set()

    while True:
        try:
            n_input = input("Введите количество человек: ")
            if not n_input.strip():
                print("Ошибка: введите число.")
                continue
            n = int(n_input)
            if n > 1:
                break
            else:
                print("Ошибка: количество человек должно быть больше 1.")
        except ValueError:
            print("Ошибка: введите целое число.")

    for i in range(n - 1):
        while True:
            pair_input = input(f"{i + 1} пара: ")

            if not pair_input.strip():
                print("Ошибка: строка не может быть пустой.")
                continue

            parts = pair_input.split()

            if len(parts) != 2:
                print("Ошибка: введите данные в формате: "
                      "имя_потомка имя_родителя")
                continue

            child, parent = parts[0], parts[1]

            for name in (child, parent):
                if not name.replace('_', '').isalnum():
                    print(f"Ошибка: имя '{name}' должно содержать "
                          f"только буквы, цифры и символ подчёркивания.")
                    continue

            if child == parent:
                print("Ошибка: потомок и родитель не могут быть "
                      "одним человеком.")
                continue

            if parent not in tree:
                tree[parent] = []
            tree[parent].append(child)

            all_people.add(child)
            all_people.add(parent)
            children_set.add(child)
            break

    roots = all_people - children_set

    if not roots:
        print("Ошибка: не найден родоначальник (корень дерева).")
        return

    if len(roots) > 1:
        print("Ошибка: найдено несколько родоначальников. "
              "Дерево должно иметь один корень.")
        return

    root = roots.pop()

    if len(all_people) != n:
        print(f"Предупреждение: заявлено {n} человек, "
              f"но в данных указано {len(all_people)}.")

    visited = set()

    def has_cycle(node):
        """Проверка на наличие циклов в дереве."""
        if node in visited:
            return True
        visited.add(node)
        if node in tree:
            for child in tree[node]:
                if has_cycle(child):
                    return True
        visited.remove(node)
        return False

    if has_cycle(root):
        print("Ошибка: в дереве обнаружен цикл.")
        return

    heights = calculate_heights(tree, root)

    print('\n"Высота" каждого члена семьи:')
    for name in sorted(heights.keys()):
        print(f"{name} {heights[name]}")


if __name__ == "__main__":
    main()