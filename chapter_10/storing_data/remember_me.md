# remember_me.py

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

This program demonstrates **persisting data between runs** using **JSON** — combining file I/O with serialization.

The program is split into three small functions:

| Function | Job |
|---|---|
| `get_stored_username(path)` | Try to read a previously saved username from disk. Return `None` if no file exists. |
| `get_new_username(path)` | Ask the user, save the answer to disk, and return it. |
| `greet_user()` | Tie it all together: greet returning users, prompt new ones. |

#### Key concepts

- **`path.exists()`** — returns `True` if the file is present. Crucial guard: trying to read a nonexistent file would raise `FileNotFoundError`.
- **`json.dumps(value)`** — serialize a Python value (string, list, dict, …) into a **JSON string**.
- **`json.loads(s)`** — parse a JSON string back into a Python value. Note: `dump`/`load` (no `s`) work directly on file objects; `dumps`/`loads` work on strings.

JSON is the de facto standard data format on the modern web and a great choice for small persistence needs (config files, user preferences, save games, etc.).

Example session — first run:

```
What is your name? Eric
We'll remember you when you come back, Eric!
```

Second run:

```
Welcome back, Eric!
```

### Methods / Concepts used

- **`pathlib.Path`** — `.exists()`, `.read_text()`, `.write_text()`.
- **`json.dumps()`** and **`json.loads()`** — JSON serialization.
- **Multi-function design** with one responsibility per function.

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

Эта программа демонстрирует **сохранение данных между запусками** через **JSON** — объединяя файловый ввод-вывод и сериализацию.

Программа разбита на три небольшие функции:

| Функция | Задача |
|---|---|
| `get_stored_username(path)` | Попытаться прочитать сохранённое ранее имя пользователя с диска. Вернуть `None`, если файла нет. |
| `get_new_username(path)` | Спросить пользователя, сохранить ответ на диск, вернуть его. |
| `greet_user()` | Связать всё вместе: приветствовать вернувшихся, опрашивать новых. |

#### Ключевые концепции

- **`path.exists()`** — возвращает `True`, если файл существует. Важный «страж»: попытка прочитать несуществующий файл вызвала бы `FileNotFoundError`.
- **`json.dumps(значение)`** — сериализовать значение Python (строку, список, словарь, …) в **JSON-строку**.
- **`json.loads(s)`** — распарсить JSON-строку обратно в значение Python. Примечание: `dump`/`load` (без `s`) работают напрямую с файлами; `dumps`/`loads` — со строками.

JSON — стандарт де-факто для данных в современной вебе и отличный выбор для небольших задач хранения (конфиги, пользовательские настройки, сохранения игр и т.п.).

Пример сессии — первый запуск:

```
What is your name? Eric
We'll remember you when you come back, Eric!
```

Второй запуск:

```
Welcome back, Eric!
```

### Использованные методы / концепции

- **`pathlib.Path`** — `.exists()`, `.read_text()`, `.write_text()`.
- **`json.dumps()`** и **`json.loads()`** — JSON-сериализация.
- **Многофункциональный дизайн** с одной обязанностью на функцию.
