# remember_me_4_refactoring_three_functions.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json


def get_stored_username(path):
    """Get stored username if available."""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    """Prompt for a new username."""
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """Greet the user by name."""
    path = Path('username.json')
    username = get_stored_username(path)
    if username:
        print(f"Welcome back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

greet_user()
```

### Explanation

Final step of the book's `remember_me` series — identical to the chapter's `storing_data/remember_me.py`. Refactors a single big block into **three small functions**, each with one responsibility:

- `get_stored_username` — read username from disk, or `None`.
- `get_new_username` — prompt + save + return the new username.
- `greet_user` — orchestrates the flow.

This pattern (one task per function, then a coordinator function) is the cornerstone of clean code.

### Methods / Concepts used

- Multi-function design.
- **`pathlib.Path`**, **`json`** module.
- **`path.exists()`** as a guard.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json


def get_stored_username(path):
    """Get stored username if available."""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    """Prompt for a new username."""
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """Greet the user by name."""
    path = Path('username.json')
    username = get_stored_username(path)
    if username:
        print(f"Welcome back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

greet_user()
```

### Объяснение

Финальный шаг книжной серии `remember_me` — идентичен `storing_data/remember_me.py` главы. Рефакторит один большой блок на **три небольшие функции** с одной обязанностью у каждой:

- `get_stored_username` — прочитать имя с диска или вернуть `None`.
- `get_new_username` — запросить + сохранить + вернуть новое имя.
- `greet_user` — оркеструет поток.

Этот шаблон (одна задача на функцию плюс функция-координатор) — основа чистого кода.

### Использованные методы / концепции

- Многофункциональный дизайн.
- **`pathlib.Path`**, модуль **`json`**.
- **`path.exists()`** как проверка-защита.
