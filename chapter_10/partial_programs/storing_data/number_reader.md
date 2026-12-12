# number_reader.py (partial_programs)

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json

path = Path('numbers.json')
contents = path.read_text()
numbers = json.loads(contents)

print(numbers)
```

### Explanation

Identical to the chapter's `storing_data/number_reader.py`. Reads `numbers.json` from disk and parses it back into a Python list.

### Methods / Concepts used

- **`Path.read_text`**, **`json.loads`**.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json

path = Path('numbers.json')
contents = path.read_text()
numbers = json.loads(contents)

print(numbers)
```

### Объяснение

Идентичен `storing_data/number_reader.py` главы. Читает `numbers.json` с диска и преобразует обратно в список Python.

### Использованные методы / концепции

- **`Path.read_text`**, **`json.loads`**.
