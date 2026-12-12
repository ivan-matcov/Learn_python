# pets.py

## Section 1: English explanation

### Code

```python
def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
```

### Explanation

This program demonstrates **default parameter values** and **keyword arguments**.

- **Line 1:** `def describe_pet(pet_name, animal_type='dog'):`
  - `pet_name` is required (no default).
  - `animal_type='dog'` is a **default value**: if the caller doesn't pass `animal_type`, it's `'dog'`.
- **Lines 3–4:** Print two lines about the pet.
- **Line 6:** `describe_pet(pet_name='willie')` — calling with a **keyword argument** (`pet_name=`) makes the call self-documenting and order-independent. Since `animal_type` isn't passed, it falls back to `'dog'`.

Output:

```

I have a dog.
My dog's name is Willie.
```

### Rules to remember

1. **Parameters with defaults must come after parameters without defaults** in `def`.
2. **Keyword arguments** in calls let you skip earlier arguments and document intent. `describe_pet('willie')` and `describe_pet(pet_name='willie')` produce the same result here.
3. **Don't use mutable defaults like `[]` or `{}`** in `def`. They're a famous trap because they're shared across calls. Use `None` and create a fresh container inside the function instead:

```python
def add(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### Methods / Concepts used

- **Default parameter values**.
- **Keyword arguments** in function calls.
- **f-strings** with **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
```

### Объяснение

Эта программа демонстрирует **значения параметров по умолчанию** и **именованные (keyword) аргументы**.

- **Строка 1:** `def describe_pet(pet_name, animal_type='dog'):`
  - `pet_name` обязателен (без значения по умолчанию).
  - `animal_type='dog'` — **значение по умолчанию**: если вызывающий не передал `animal_type`, оно будет `'dog'`.
- **Строки 3–4:** Выводят две строки о питомце.
- **Строка 6:** `describe_pet(pet_name='willie')` — вызов с **именованным аргументом** (`pet_name=`) делает вызов самодокументирующимся и независимым от порядка. Поскольку `animal_type` не передано, используется значение по умолчанию `'dog'`.

Вывод:

```

I have a dog.
My dog's name is Willie.
```

### Правила, которые надо помнить

1. **Параметры со значениями по умолчанию должны идти после параметров без них** в `def`.
2. **Именованные аргументы** в вызовах позволяют пропускать предыдущие и документируют намерение. `describe_pet('willie')` и `describe_pet(pet_name='willie')` дают здесь одинаковый результат.
3. **Не используйте изменяемые значения по умолчанию** (`[]`, `{}`) в `def`. Это знаменитая ловушка — они общие между вызовами. Используйте `None` и создавайте свежий контейнер внутри функции:

```python
def add(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### Использованные методы / концепции

- **Значения параметров по умолчанию**.
- **Именованные аргументы** в вызовах функций.
- **f-строки** с **`.title()`**.
