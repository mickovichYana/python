import datetime


class Hub:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            # Создаем экземпляр через object.__new__ вместо super()
            cls._instance = object.__new__(cls)
            cls._instance._date = datetime.date.today()
            cls._instance._items = []
        return cls._instance

    def add_item(self, item):
        """Добавление предмета в список _items"""
        self._items.append(item)

    def remove_item_by_id(self, item_id):
        """Удаление предмета из списка по id"""
        self._items = [item for item in self._items if item.get_id() != item_id]

    def __getitem__(self, index):
        """Обращение к предмету по индексу"""
        return self._items[index]

    def __len__(self):
        """Подсчет количества предметов на складе"""
        return len(self._items)

    def __str__(self):
        """Вывод информации о складе"""
        return f"Склад создан: {self._date}, Количество предметов: {len(self._items)}"

    def find_by_tags(self, tags):
        """Возвращает контейнер с предметами, у которых есть ВСЕ указанные теги"""
        result = []
        for item in self._items:
            if item.is_tagged(tags):
                result.append(item)
        return result

    def set_date(self, date):
        """Установка даты склада"""
        self._date = date

    def get_date(self):
        """Получение даты склада"""
        return self._date

    def find_by_date(self, *args):
        """Поиск предметов по дате"""
        if len(args) == 1:
            target_date = args[0]
            return [item for item in self._items if item.date_add <= target_date]
        elif len(args) == 2:
            start_date, end_date = args
            return [item for item in self._items if start_date <= item.date_add <= end_date]
        else:
            raise ValueError("Метод принимает только 1 или 2 аргумента")

    def find_most_valuable(self, amount=1):
        """Возвращает amount самых дорогих предметов"""
        sorted_items = sorted(self._items, key=lambda x: x.get_cost(), reverse=True)
        return sorted_items[:amount] if len(sorted_items) >= amount else sorted_items


class Item:
    next_id = 1

    def __init__(self, name, description, date_add=None, tags=None, cost=0):
        self._id = Item.next_id
        Item.next_id += 1
        self.name = name
        self.description = description
        self.date_add = date_add if date_add else datetime.date.today()
        self._tags = tags if tags else []
        self._cost = cost

    def get_id(self):
        return self._id

    def __str__(self):
        """Вывод информации об отдельном предмете"""
        tags_str = ", ".join(self._tags) if self._tags else "нет"
        return f"ID: {self._id}, Название: {self.name}, Описание: {self.description}, " \
               f"Дата добавления: {self.date_add}, Теги: {tags_str}, Стоимость: {self._cost}"

    def add_tags(self, tags):
        """Добавление одного или нескольких тегов"""
        if isinstance(tags, str):
            if tags not in self._tags:
                self._tags.append(tags)
        elif isinstance(tags, list):
            for tag in tags:
                if tag not in self._tags:
                    self._tags.append(tag)

    def rm_tags(self, tags):
        """Удаление тега или нескольких тегов"""
        if isinstance(tags, str):
            if tags in self._tags:
                self._tags.remove(tags)
        elif isinstance(tags, list):
            for tag in tags:
                if tag in self._tags:
                    self._tags.remove(tag)

    def is_tagged(self, tags):
        """Проверка наличия одного или группы тегов"""
        if isinstance(tags, str):
            return tags in self._tags
        elif isinstance(tags, list):
            return all(tag in self._tags for tag in tags)
        return False

    def __len__(self):
        """Подсчет количества характеристик у предмета"""
        return len(self._tags)

    def set_cost(self, cost):
        """Изменение стоимости предмета"""
        self._cost = cost

    def get_cost(self):
        """Извлечение стоимости предмета"""
        return self._cost


# Создание объектов
# 1) Создаем склад и добавляем 10 предметов

# Создаем склад (синглтон)
warehouse = Hub()

# Создаем и добавляем 10 предметов
items_data = [
    {"name": "Стол", "description": "Деревянный обеденный стол", "tags": ["дерево", "мебель", "Россия"], "cost": 15000},
    {"name": "Стул", "description": "Офисный стул", "tags": ["пластик", "мебель", "Китай"], "cost": 3500},
    {"name": "Ваза", "description": "Стеклянная ваза для цветов", "tags": ["стекло", "хрупкий", "декор"], "cost": 2500},
    {"name": "Книга", "description": "Энциклопедия", "tags": ["бумага", "знания", "Россия"], "cost": 800},
    {"name": "Ноутбук", "description": "Игровой ноутбук", "tags": ["электроника", "техника", "Китай"], "cost": 75000},
    {"name": "Телефон", "description": "Смартфон", "tags": ["электроника", "связь", "Корея"], "cost": 45000},
    {"name": "Часы", "description": "Наручные часы", "tags": ["аксессуар", "люкс", "Швейцария"], "cost": 120000},
    {"name": "Лампа", "description": "Настольная лампа", "tags": ["освещение", "электроника", "Китай"], "cost": 1500},
    {"name": "Ковер", "description": "Персидский ковер", "tags": ["текстиль", "декор", "Иран"], "cost": 30000},
    {"name": "Зеркало", "description": "Настенное зеркало", "tags": ["стекло", "хрупкий", "декор", "Россия"],
     "cost": 5000}
]

# Добавляем предметы на склад с разными датами
base_date = datetime.date.today()
for i, item_data in enumerate(items_data):
    date_add = base_date - datetime.timedelta(days=i * 2)
    item = Item(
        name=item_data["name"],
        description=item_data["description"],
        date_add=date_add,
        tags=item_data["tags"],
        cost=item_data["cost"]
    )
    warehouse.add_item(item)

# 2) Выводим информацию про склад и про каждый предмет
print("=" * 50)
print("ИНФОРМАЦИЯ О СКЛАДЕ:")
print(warehouse)
print("=" * 50)

print("\nПРЕДМЕТЫ НА СКЛАДЕ:")
print("=" * 80)
for i, item in enumerate(warehouse._items, 1):
    print(f"Предмет {i}: {item}")

# Демонстрация дополнительных методов
print("\n" + "=" * 50)
print("ДОПОЛНИТЕЛЬНЫЕ МЕТОДЫ:")
print("=" * 50)

# Поиск по тегам
print("\nПредметы с тегами ['стекло', 'хрупкий']:")
glass_fragile_items = warehouse.find_by_tags(["стекло", "хрупкий"])
for item in glass_fragile_items:
    print(f"  - {item.name}")

# Поиск по дате
print(f"\nПредметы добавленные до {base_date - datetime.timedelta(days=10)}:")
old_items = warehouse.find_by_date(base_date - datetime.timedelta(days=10))
for item in old_items:
    print(f"  - {item.name} (добавлен: {item.date_add})")

# Самые дорогие предметы
print(f"\n3 самых дорогих предмета:")
valuable_items = warehouse.find_most_valuable(3)
for item in valuable_items:
    print(f"  - {item.name} (стоимость: {item.get_cost()})")

# Проверка синглтона
print(f"\nПроверка синглтона:")
warehouse2 = Hub()
print(f"warehouse id: {id(warehouse)}")
print(f"warehouse2 id: {id(warehouse2)}")
print(f"Это один и тот же объект: {warehouse is warehouse2}")
print(f"Количество предметов в warehouse2: {len(warehouse2)}")