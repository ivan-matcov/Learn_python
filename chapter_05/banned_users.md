# banned_users.py

## Section 1: English explanation

### Code

```python
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
```

### Explanation

This program demonstrates the **`not in` operator** — checking that a value is *absent* from a collection.

- **Line 1:** A list of banned usernames.
- **Line 2:** The current user's name.
- **Line 4:** `if user not in banned_users:` — `not in` returns `True` if `user` is **not** found in the list. Since `'marie'` isn't in `banned_users`, the test is `True` and the body runs.
- **Line 5:** Prints a personalized welcome using an f-string with `.title()` to capitalize the name.

`not in` is just the logical negation of `in`. It is more readable than writing `if not (user in banned_users):`, and is the idiomatic Python way to express "this isn't a member."

Output:

```
Marie, you can post a response if you wish.
```

If `user` had been `'andrew'`, the test would be `False` and nothing would print.

### Methods / Concepts used

- **`not in`** — membership check (negated).
- **`if`** without `else`.
- **f-string** with **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
```

### Объяснение

Эта программа демонстрирует оператор **`not in`** — проверку *отсутствия* значения в коллекции.

- **Строка 1:** Список заблокированных имён пользователей.
- **Строка 2:** Имя текущего пользователя.
- **Строка 4:** `if user not in banned_users:` — `not in` возвращает `True`, если `user` **не** найден в списке. Поскольку `'marie'` нет в `banned_users`, проверка возвращает `True` и тело выполняется.
- **Строка 5:** Выводит персонализированное приветствие через f-строку с `.title()` для заглавной буквы в имени.

`not in` — это просто логическое отрицание `in`. Так читается лучше, чем `if not (user in banned_users):`, и это идиоматический способ Python выразить «этого элемента нет в коллекции».

Вывод:

```
Marie, you can post a response if you wish.
```

Если бы `user` был `'andrew'`, проверка вернула бы `False`, и ничего не вывелось бы.

### Использованные методы / концепции

- **`not in`** — проверка принадлежности (с отрицанием).
- **`if`** без `else`.
- **f-строка** с **`.title()`**.
