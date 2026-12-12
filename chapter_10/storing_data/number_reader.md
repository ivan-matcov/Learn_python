# number_reader.py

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

This program is the read-side companion to `number_writer.py`. It loads the JSON file and parses it back into a Python list.

- `path.read_text()` — returns the file's full contents as a string.
- `json.loads(contents)` — parses the JSON string into the original Python type. JSON arrays become lists, JSON objects become dicts, strings stay strings, etc.
- `print(numbers)` — displays the parsed value.

If you run this after `number_writer.py`, you'll see:

```
[2, 3, 5, 7, 11, 13]
```

This pattern (`write_text` + `json.dumps` to save, `read_text` + `json.loads` to load) is the simplest persistence loop in Python and works for almost any small data store.

### Methods / Concepts used

- **`Path.read_text()`** — read file as string.
- **`json.loads()`** — parse JSON string to Python value.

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

Эта программа — «читающая» пара к `number_writer.py`. Загружает JSON-файл и преобразует его обратно в список Python.

- `path.read_text()` — возвращает всё содержимое файла как строку.
- `json.loads(contents)` — парсит JSON-строку в исходный тип Python. JSON-массивы становятся списками, JSON-объекты — словарями, строки остаются строками и т.д.
- `print(numbers)` — выводит распарсенное значение.

Если запустить после `number_writer.py`, увидите:

```
[2, 3, 5, 7, 11, 13]
```

Этот шаблон (`write_text` + `json.dumps` для сохранения, `read_text` + `json.loads` для загрузки) — простейший цикл сохранения данных в Python, работающий почти для любого небольшого хранилища.

### Использованные методы / концепции

- **`Path.read_text()`** — чтение файла как строки.
- **`json.loads()`** — парсинг JSON-строки в значение Python.
