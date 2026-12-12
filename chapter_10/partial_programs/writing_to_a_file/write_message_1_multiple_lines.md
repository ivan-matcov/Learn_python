# write_message_1_multiple_lines.py

## Section 1: English explanation

### Code

```python
from pathlib import Path


contents = "I love programming.\n"
contents += "I love creating new games.\n"
contents += "I also love working with data.\n"

path = Path('programming.txt')
path.write_text(contents)
```

### Explanation

Final step of the book's `write_message` series — identical to the chapter's `writing_to_a_file/write_message.py`. Demonstrates writing multiple lines to a file by building one big string with `\n` separators.

`Path.write_text()` overwrites the file if it already exists.

### Methods / Concepts used

- **`pathlib.Path`**, **`.write_text()`**.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path


contents = "I love programming.\n"
contents += "I love creating new games.\n"
contents += "I also love working with data.\n"

path = Path('programming.txt')
path.write_text(contents)
```

### Объяснение

Финальный шаг книжной серии `write_message` — идентичен `writing_to_a_file/write_message.py` главы. Демонстрирует запись нескольких строк в файл через построение одной большой строки с разделителями `\n`.

`Path.write_text()` перезаписывает файл, если он уже существует.

### Использованные методы / концепции

- **`pathlib.Path`**, **`.write_text()`**.
