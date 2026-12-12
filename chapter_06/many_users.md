# many_users.py

## Section 1: English explanation

### Code

```python
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
        },

    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
        },

    }

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']
    
    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")
```

### Explanation

This program introduces a **dictionary of dictionaries** — a powerful pattern when each entry has multiple attributes (here: each user has first name, last name, and location).

- **Lines 1–14:** The outer dictionary `users` maps each username (the **key**) to an inner dictionary describing that user (the **value**). Indentation is purely cosmetic — Python only cares about the curly braces and commas.
- **Line 16:** `for username, user_info in users.items():` — iterate, unpacking each pair into:
  - `username` — the outer key (e.g., `'aeinstein'`).
  - `user_info` — the inner dictionary (e.g., `{'first': 'albert', ...}`).
- **Lines 17–22:** Inside the loop:
  - Print the username on its own line.
  - Build `full_name` by looking up the inner dict's `'first'` and `'last'` keys and combining them in an f-string.
  - Read the `'location'` value into a separate variable.
  - Print both with title-case capitalization, indented with `\t`.

Output:

```

Username: aeinstein
	Full name: Albert Einstein
	Location: Princeton

Username: mcurie
	Full name: Marie Curie
	Location: Paris
```

This pattern (dict of dicts) is common when modeling small databases in memory. For larger datasets, you'd typically reach for a real database or a structured class — but for tens or hundreds of records, a nested dict is perfect.

### Methods / Concepts used

- **Nested dictionaries** (dictionary as a value).
- **`.items()`** with tuple unpacking in `for`.
- **Subscript access** on the inner dict (`user_info['first']`).
- **f-strings** with **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
        },

    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
        },

    }

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']
    
    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")
```

### Объяснение

Эта программа знакомит со **словарём словарей** — мощным шаблоном, когда у каждой записи несколько атрибутов (здесь: у каждого пользователя есть имя, фамилия и местоположение).

- **Строки 1–14:** Внешний словарь `users` сопоставляет каждое имя пользователя (**ключ**) с внутренним словарём, описывающим этого пользователя (**значение**). Отступы — чисто косметические; Python смотрит только на фигурные скобки и запятые.
- **Строка 16:** `for username, user_info in users.items():` — перебор с распаковкой каждой пары в:
  - `username` — внешний ключ (например, `'aeinstein'`).
  - `user_info` — внутренний словарь (например, `{'first': 'albert', ...}`).
- **Строки 17–22:** Внутри цикла:
  - Выводит имя пользователя на отдельной строке.
  - Строит `full_name`, обращаясь к ключам `'first'` и `'last'` внутреннего словаря и объединяя их в f-строке.
  - Читает значение `'location'` в отдельную переменную.
  - Выводит оба с заглавной буквы (`.title()`), с отступом `\t`.

Вывод:

```

Username: aeinstein
	Full name: Albert Einstein
	Location: Princeton

Username: mcurie
	Full name: Marie Curie
	Location: Paris
```

Этот шаблон (словарь словарей) часто встречается при моделировании маленьких баз данных в памяти. Для больших наборов данных обычно используют настоящую БД или структурированные классы — но для десятков или сотен записей вложенный словарь идеален.

### Использованные методы / концепции

- **Вложенные словари** (словарь в качестве значения).
- **`.items()`** с распаковкой кортежа в `for`.
- **Доступ по ключу** во внутреннем словаре (`user_info['first']`).
- **f-строки** с **`.title()`**.
