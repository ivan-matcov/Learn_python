# greet_user.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json


path = Path('username.json')
contents = path.read_text()
username = json.loads(contents)

print(f"Welcome back, {username}!")
```

### Explanation

This program is a **simpler version** of `remember_me.py`. It assumes a username has already been saved to `username.json` and just reads it back.

- Read the JSON file.
- Parse the JSON string into a Python value (here, a string).
- Greet the user.

This file would crash with `FileNotFoundError` if `username.json` doesn't exist — the more robust version (`remember_me.py`) handles that case with `path.exists()`.

Example output:

```
Welcome back, Eric!
```

### Methods / Concepts used

- **`Path.read_text()`** + **`json.loads()`** — load a saved value.
- **f-string** for display.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json


path = Path('username.json')
contents = path.read_text()
username = json.loads(contents)

print(f"Welcome back, {username}!")
```

### Объяснение

Это **упрощённая версия** `remember_me.py`. Предполагается, что имя пользователя уже сохранено в `username.json`, и программа просто читает его обратно.

- Читает JSON-файл.
- Парсит JSON-строку в значение Python (здесь строку).
- Приветствует пользователя.

Этот файл упадёт с `FileNotFoundError`, если `username.json` нет — более защищённая версия (`remember_me.py`) обрабатывает этот случай через `path.exists()`.

Пример вывода:

```
Welcome back, Eric!
```

### Использованные методы / концепции

- **`Path.read_text()`** + **`json.loads()`** — загрузка сохранённого значения.
- **f-строка** для вывода.
