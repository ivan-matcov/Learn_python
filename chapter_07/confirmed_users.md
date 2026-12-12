# confirmed_users.py

## Section 1: English explanation

### Code

```python
# Start with users that need to be verified,
# and an empty list to hold confirmed users.
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []

# Verify each user until there are no more unconfirmed users.
# Move each verified user into the list of confirmed users.
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)
    
# Display all confirmed users.
print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())
```

### Explanation

This program demonstrates **moving items between two lists** with a `while` loop, plus the **truthiness of lists**.

- **Lines 3–4:** Start with one list of pending users and one empty list for confirmed users.
- **Line 8:** `while unconfirmed_users:` — a Python list is **truthy** when it has items and **falsy** when it's empty. So this is the same as writing `while len(unconfirmed_users) > 0:`, just shorter and more idiomatic.
- **Line 9:** `unconfirmed_users.pop()` removes **and returns** the **last** item of the list. (You can also write `.pop(0)` to remove and return the first item.)
- **Line 10:** Print a status message with the user's name in title case.
- **Line 11:** Append the same user to `confirmed_users`.
- **Lines 14–16:** After the loop, print a header and iterate over the confirmed list to display each name.

Output:

```
Verifying user: Candace
Verifying user: Brian
Verifying user: Alice

The following users have been confirmed:
Candace
Brian
Alice
```

Notice the order: because `.pop()` takes from the end of the list, users are processed last-to-first. To process in original order instead, use `.pop(0)`.

The truthiness shortcut is a Python idiom worth memorizing:

| Value | Truthy? |
|---|---|
| `[]`, `{}`, `''`, `0`, `None`, `False` | Falsy |
| Anything else (non-empty list/dict/str, non-zero number) | Truthy |

### Methods / Concepts used

- **`while` loop** with implicit truthiness check on a list.
- **`.pop()`** to remove and return the last item.
- **`.append()`** to add to a list.

---

## Раздел 2: Русский перевод

### Код

```python
# Start with users that need to be verified,
# and an empty list to hold confirmed users.
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []

# Verify each user until there are no more unconfirmed users.
# Move each verified user into the list of confirmed users.
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)
    
# Display all confirmed users.
print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())
```

### Объяснение

Эта программа демонстрирует **перенос элементов между двумя списками** с помощью цикла `while` и **истинностное значение списков**.

- **Строки 3–4:** Начинаем с одного списка пользователей в ожидании подтверждения и пустого списка подтверждённых.
- **Строка 8:** `while unconfirmed_users:` — список в Python считается **истинным (truthy)**, когда в нём есть элементы, и **ложным (falsy)**, когда он пуст. Это эквивалентно `while len(unconfirmed_users) > 0:`, только короче и идиоматичнее.
- **Строка 9:** `unconfirmed_users.pop()` удаляет **и возвращает** **последний** элемент списка. Можно также написать `.pop(0)`, чтобы удалить и вернуть первый.
- **Строка 10:** Выводит статусное сообщение с именем пользователя в title-case.
- **Строка 11:** Добавляет того же пользователя в `confirmed_users`.
- **Строки 14–16:** После цикла выводит заголовок и перебирает список подтверждённых пользователей, печатая каждое имя.

Вывод:

```
Verifying user: Candace
Verifying user: Brian
Verifying user: Alice

The following users have been confirmed:
Candace
Brian
Alice
```

Обратите внимание на порядок: поскольку `.pop()` берёт элементы с конца списка, пользователи обрабатываются «с конца». Чтобы обрабатывать в исходном порядке, используйте `.pop(0)`.

Идиома с истинностью списков — её стоит запомнить:

| Значение | Truthy? |
|---|---|
| `[]`, `{}`, `''`, `0`, `None`, `False` | Falsy (ложно) |
| Всё остальное (непустой список/словарь/строка, ненулевое число) | Truthy (истинно) |

### Использованные методы / концепции

- Цикл **`while`** с неявной проверкой истинности списка.
- **`.pop()`** — удалить и вернуть последний элемент.
- **`.append()`** — добавить в список.
