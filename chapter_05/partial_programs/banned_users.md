# banned_users.py (partial_programs)

## Section 1: English explanation

### Code

```python
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
```

### Explanation

Identical to the chapter's main `banned_users.py`. Demonstrates the **`not in`** operator — checking that a value is *absent* from a list.

- `user not in banned_users` returns `True` if `user` is not present in the list.
- `'marie'` is not banned, so the test is `True` and the welcome message prints.

Output:

```
Marie, you can post a response if you wish.
```

### Methods / Concepts used

- **`not in`** membership check.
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

Идентичен основному `banned_users.py` главы. Демонстрирует оператор **`not in`** — проверку *отсутствия* значения в списке.

- `user not in banned_users` возвращает `True`, если `user` отсутствует в списке.
- `'marie'` не забанена, поэтому проверка — `True`, и выводится приветственное сообщение.

Вывод:

```
Marie, you can post a response if you wish.
```

### Использованные методы / концепции

- Проверка принадлежности **`not in`**.
- **f-строка** с **`.title()`**.
