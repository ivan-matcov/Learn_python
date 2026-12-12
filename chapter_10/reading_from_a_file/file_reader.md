# file_reader.py

## Section 1: English explanation

### Code

```python
from pathlib import Path


path = Path('pi_digits.txt')
contents = path.read_text()

lines = contents.splitlines()
for line in lines:
    print(line)
```

### Explanation

This program demonstrates **reading a text file line by line** using `pathlib`.

- **Line 4:** `Path('pi_digits.txt')` — points to a file in the current directory.
- **Line 5:** `path.read_text()` — returns the entire file as a single string.
- **Line 7:** `contents.splitlines()` — splits the string into a list of lines, **without** the trailing `\n` characters. This is much friendlier than splitting on `'\n'` manually because it handles all newline conventions (Unix `\n`, Windows `\r\n`, classic Mac `\r`).
- **Lines 8–9:** Loop and print each line.

For very large files, reading the whole thing at once may use too much memory. The classic alternative is:

```python
with open('pi_digits.txt', encoding='utf-8') as f:
    for line in f:
        print(line.rstrip())
```

That version reads one line at a time. For book-sized files, both approaches work fine.

Example output (for the book's `pi_digits.txt`):

```
3.1415926535
  8979323846
  2643383279
```

### Methods / Concepts used

- **`Path.read_text()`** — load whole file as string.
- **`str.splitlines()`** — split into lines, removing the line terminators.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path


path = Path('pi_digits.txt')
contents = path.read_text()

lines = contents.splitlines()
for line in lines:
    print(line)
```

### Объяснение

Эта программа демонстрирует **чтение текстового файла построчно** через `pathlib`.

- **Строка 4:** `Path('pi_digits.txt')` — указывает на файл в текущей директории.
- **Строка 5:** `path.read_text()` — возвращает весь файл одной строкой.
- **Строка 7:** `contents.splitlines()` — разбивает строку на список строк, **без** завершающих `\n`. Это удобнее ручного разбиения по `'\n'`, потому что метод поддерживает все варианты переноса строки (Unix `\n`, Windows `\r\n`, классический Mac `\r`).
- **Строки 8–9:** Цикл и вывод каждой строки.

Для очень больших файлов чтение целиком может занять слишком много памяти. Классическая альтернатива:

```python
with open('pi_digits.txt', encoding='utf-8') as f:
    for line in f:
        print(line.rstrip())
```

Эта версия читает по одной строке за раз. Для файлов размером с книгу подходят оба подхода.

Пример вывода (для книжного `pi_digits.txt`):

```
3.1415926535
  8979323846
  2643383279
```

### Использованные методы / концепции

- **`Path.read_text()`** — загрузка всего файла как строки.
- **`str.splitlines()`** — разбиение на строки с удалением символов переноса.
