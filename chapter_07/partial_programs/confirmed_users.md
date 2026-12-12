# confirmed_users.py (partial_programs)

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

Identical to the chapter's main `confirmed_users.py`. Demonstrates **moving items between two lists** with a `while` loop, plus the **truthiness of a list**.

- `while unconfirmed_users:` — a non-empty list is truthy. The loop runs as long as there are users to verify.
- `.pop()` removes and returns the **last** element.
- Each verified user is appended to `confirmed_users`.

### Methods / Concepts used

- **List truthiness** as a `while` condition.
- **`.pop()`** + **`.append()`** to move between lists.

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

Идентичен основному `confirmed_users.py` главы. Демонстрирует **перенос элементов между двумя списками** через цикл `while`, а также **истинность списка**.

- `while unconfirmed_users:` — непустой список истинен. Цикл выполняется, пока есть пользователи на подтверждение.
- `.pop()` удаляет и возвращает **последний** элемент.
- Каждый подтверждённый пользователь добавляется в `confirmed_users`.

### Использованные методы / концепции

- **Истинность списка** как условие `while`.
- **`.pop()`** + **`.append()`** для переноса между списками.
