# many_users.py (partial_programs)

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

Identical to the chapter's main `many_users.py`. Demonstrates a **dictionary of dictionaries** — each outer entry maps a username to a smaller dictionary describing that user's attributes.

- Outer iteration with `.items()` unpacks each pair into `username` (the outer key) and `user_info` (the inner dict).
- Inside the loop, subscript access on the inner dict (`user_info['first']`, `user_info['last']`, `user_info['location']`) reads each attribute.
- Output is built with f-strings, formatted with `.title()` and indented with `\t`.

Output:

```

Username: aeinstein
	Full name: Albert Einstein
	Location: Princeton

Username: mcurie
	Full name: Marie Curie
	Location: Paris
```

### Methods / Concepts used

- **Nested dictionaries**.
- **`.items()`** with tuple unpacking.
- Subscript access on the inner dict.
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

Идентичен основному `many_users.py` главы. Демонстрирует **словарь словарей** — каждая внешняя запись сопоставляет имя пользователя с меньшим словарём, описывающим его атрибуты.

- Внешняя итерация через `.items()` распаковывает каждую пару в `username` (внешний ключ) и `user_info` (внутренний словарь).
- Внутри цикла доступ к внутреннему словарю по ключу (`user_info['first']`, `user_info['last']`, `user_info['location']`) читает каждый атрибут.
- Вывод формируется через f-строки с `.title()` и отступом `\t`.

Вывод:

```

Username: aeinstein
	Full name: Albert Einstein
	Location: Princeton

Username: mcurie
	Full name: Marie Curie
	Location: Paris
```

### Использованные методы / концепции

- **Вложенные словари**.
- **`.items()`** с распаковкой кортежа.
- Доступ к внутреннему словарю по ключу.
- **f-строки** с **`.title()`**.
