# write_message.py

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

This program demonstrates writing text to a file using the modern **`pathlib.Path`** API.

- **Line 1:** `from pathlib import Path` — `pathlib` is Python's modern, object-oriented module for working with file paths. It replaces older `os.path` string-juggling.
- **Lines 4–6:** Build a multi-line string. `\n` is the newline escape. `+=` appends to the existing string.
- **Line 8:** `Path('programming.txt')` — creates a `Path` object pointing to a file called `programming.txt` in the current working directory.
- **Line 9:** `path.write_text(contents)` — writes the string to the file. If the file doesn't exist, it's created. **If it does exist, it's completely overwritten** (no warning, no append).

After running, you'll find a file `programming.txt` next to the script with three lines.

### Important things to know

- **No file open/close needed.** `write_text` handles opening and closing the file safely behind the scenes.
- **`write_text` always overwrites.** To append, use the older `with open(path, 'a') as f: f.write(...)` form.
- **Encoding defaults** vary by OS. For portable code, pass `encoding='utf-8'` explicitly: `path.write_text(contents, encoding='utf-8')`.

### Methods / Concepts used

- **`pathlib.Path`** — modern path object.
- **`.write_text(s)`** — write a string to a file (overwrites).
- **`\n`** newline; **`+=`** string append.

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

Эта программа демонстрирует запись текста в файл через современный API **`pathlib.Path`**.

- **Строка 1:** `from pathlib import Path` — `pathlib` — современный объектно-ориентированный модуль Python для работы с путями. Заменяет старые манипуляции со строками через `os.path`.
- **Строки 4–6:** Строим многострочную строку. `\n` — экранированный перевод строки. `+=` дописывает к существующей строке.
- **Строка 8:** `Path('programming.txt')` — создаёт объект `Path`, указывающий на файл `programming.txt` в текущей рабочей директории.
- **Строка 9:** `path.write_text(contents)` — записывает строку в файл. Если файла нет — он создаётся. **Если файл есть — он полностью перезаписывается** (без предупреждения, без дозаписи).

После запуска рядом со скриптом появится файл `programming.txt` из трёх строк.

### Важные детали

- **Открывать/закрывать файл не нужно.** `write_text` сам открывает и безопасно закрывает файл.
- **`write_text` всегда перезаписывает.** Для дозаписи используйте старый вариант `with open(path, 'a') as f: f.write(...)`.
- **Кодировка по умолчанию** зависит от ОС. Для переносимого кода передавайте `encoding='utf-8'` явно: `path.write_text(contents, encoding='utf-8')`.

### Использованные методы / концепции

- **`pathlib.Path`** — современный объект пути.
- **`.write_text(s)`** — запись строки в файл (с перезаписью).
- **`\n`** перевод строки; **`+=`** конкатенация строк.
