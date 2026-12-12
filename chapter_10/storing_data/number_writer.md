# number_writer.py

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

This program writes a Python **list** to a file using JSON serialization.

- `numbers = [2, 3, 5, 7, 11, 13]` — a list of integers.
- `json.dumps(numbers)` returns the JSON string `"[2, 3, 5, 7, 11, 13]"`.
- `path.write_text(...)` saves it to `numbers.json`.

JSON can handle the basic Python types out of the box: `dict`, `list`, `tuple` (becomes JSON array), `str`, `int`, `float`, `True`/`False`/`None`. Custom classes need extra work (a custom encoder).

After running, you'll have a file `numbers.json` containing:

```json
[2, 3, 5, 7, 11, 13]
```

The companion program `number_reader.py` reads it back.

### Methods / Concepts used

- **`json.dumps(list)`** — list to JSON string.
- **`Path.write_text()`** — save string to file.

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

Эта программа записывает **список** Python в файл через JSON-сериализацию.

- `numbers = [2, 3, 5, 7, 11, 13]` — список целых.
- `json.dumps(numbers)` возвращает JSON-строку `"[2, 3, 5, 7, 11, 13]"`.
- `path.write_text(...)` сохраняет её в `numbers.json`.

JSON «из коробки» поддерживает базовые типы Python: `dict`, `list`, `tuple` (становится JSON-массивом), `str`, `int`, `float`, `True`/`False`/`None`. Для пользовательских классов нужен отдельный энкодер.

После запуска появится файл `numbers.json` с содержимым:

```json
[2, 3, 5, 7, 11, 13]
```

Спутник-программа `number_reader.py` читает его обратно.

### Использованные методы / концепции

- **`json.dumps(список)`** — список в JSON-строку.
- **`Path.write_text()`** — сохранение строки в файл.
