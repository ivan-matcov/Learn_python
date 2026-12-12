# user_profile.py

## Section 1: English explanation

### Code

```python
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)
```

### Explanation

This program demonstrates **`**kwargs`** — a function parameter that collects an arbitrary number of **keyword arguments** into a dictionary.

- **Line 1:** `def build_profile(first, last, **user_info):`
  - `first` and `last` are ordinary positional parameters.
  - `**user_info` collects **all extra keyword arguments** the caller passes into a dictionary named `user_info`. The `**` is what makes this happen.
- **Line 2:** A **docstring** — a triple-quoted string at the start of a function body. It describes what the function does. Tools like `help(build_profile)` and IDEs read it.
- **Lines 3–4:** Add `first_name` and `last_name` keys to the `user_info` dictionary. Since `user_info` started with whatever extras were passed, it now also includes the two required positional arguments — packaged together neatly.
- **Line 5:** Return the dictionary.
- **Lines 7–9:** Call `build_profile` with two positional arguments and **two keyword arguments** (`location='princeton'` and `field='physics'`). Those two end up inside `user_info`.
- **Line 10:** Print the resulting dictionary.

Output:

```
{'location': 'princeton', 'field': 'physics', 'first_name': 'albert', 'last_name': 'einstein'}
```

`*args` vs `**kwargs`:

| Parameter | Collects | As |
|---|---|---|
| `*args` | extra **positional** arguments | tuple |
| `**kwargs` | extra **keyword** arguments | dict |

These names are conventions; `*foo` and `**bar` work the same way. What matters are the `*` and `**`.

### Methods / Concepts used

- **`**kwargs`** — collect arbitrary keyword arguments into a dictionary.
- **Docstring** for self-documenting functions.
- **`return`** to send a value back from a function.

---

## Раздел 2: Русский перевод

### Код

```python
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)
```

### Объяснение

Эта программа демонстрирует **`**kwargs`** — параметр функции, собирающий произвольное число **именованных (keyword) аргументов** в словарь.

- **Строка 1:** `def build_profile(first, last, **user_info):`
  - `first` и `last` — обычные позиционные параметры.
  - `**user_info` собирает **все дополнительные именованные аргументы** в словарь `user_info`. Это поведение даёт `**`.
- **Строка 2:** **Docstring** — строка в тройных кавычках в начале тела функции. Описывает, что функция делает. Её читают `help(build_profile)`, IDE и др.
- **Строки 3–4:** Добавляют ключи `first_name` и `last_name` в словарь `user_info`. Поскольку `user_info` уже содержал «лишние» аргументы, теперь в нём вместе с ними и два обязательных позиционных — упакованных красиво.
- **Строка 5:** Возвращает словарь.
- **Строки 7–9:** Вызывают `build_profile` с двумя позиционными и **двумя именованными** аргументами (`location='princeton'`, `field='physics'`). Эти два попадают в `user_info`.
- **Строка 10:** Выводит итоговый словарь.

Вывод:

```
{'location': 'princeton', 'field': 'physics', 'first_name': 'albert', 'last_name': 'einstein'}
```

Сравнение `*args` и `**kwargs`:

| Параметр | Собирает | Куда |
|---|---|---|
| `*args` | дополнительные **позиционные** аргументы | в кортеж |
| `**kwargs` | дополнительные **именованные** аргументы | в словарь |

Имена — это соглашение; `*foo` и `**bar` работают так же. Важны `*` и `**`.

### Использованные методы / концепции

- **`**kwargs`** — сбор произвольных именованных аргументов в словарь.
- **Docstring** для самодокументирующихся функций.
- **`return`** для возврата значения из функции.
