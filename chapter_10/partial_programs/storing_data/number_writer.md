# number_writer.py (partial_programs)

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json


numbers = [2, 3, 5, 7, 11, 13]

path = Path('numbers.json')
contents = json.dumps(numbers)
path.write_text(contents)
```

### Explanation

Identical to the chapter's `storing_data/number_writer.py`. Saves a Python list to a file as JSON.

- `json.dumps(numbers)` → `"[2, 3, 5, 7, 11, 13]"` (a string).
- `path.write_text(...)` writes that string to disk.

### Methods / Concepts used

- **`json.dumps`**, **`Path.write_text`**.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json


numbers = [2, 3, 5, 7, 11, 13]

path = Path('numbers.json')
contents = json.dumps(numbers)
path.write_text(contents)
```

### Объяснение

Идентичен `storing_data/number_writer.py` главы. Сохраняет список Python в файл в формате JSON.

- `json.dumps(numbers)` → `"[2, 3, 5, 7, 11, 13]"` (строка).
- `path.write_text(...)` записывает её на диск.

### Использованные методы / концепции

- **`json.dumps`**, **`Path.write_text`**.
