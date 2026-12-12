# greet_user.py (partial_programs)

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

Identical to the chapter's `storing_data/greet_user.py`. A simpler version of `remember_me.py` — assumes the username file already exists and just reads it back.

### Methods / Concepts used

- **`Path.read_text`** + **`json.loads`** to load a saved value.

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

Идентичен `storing_data/greet_user.py` главы. Упрощённая версия `remember_me.py` — предполагается, что файл с именем уже существует, и программа его просто читает.

### Использованные методы / концепции

- **`Path.read_text`** + **`json.loads`** для загрузки сохранённого значения.
