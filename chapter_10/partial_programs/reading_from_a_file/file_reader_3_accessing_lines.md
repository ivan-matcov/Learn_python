# file_reader_3_accessing_lines.py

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

Final step of the book's `file_reader` series — identical to `reading_from_a_file/file_reader.py`. Reads a text file, splits it into lines using `splitlines()`, and prints each line.

(Minor note: this version uses 2-space indentation under the `for` loop, while most Python style guides — and the rest of the book — use 4 spaces. Both work; 4 spaces is the recommended convention per PEP 8.)

### Methods / Concepts used

- **`Path.read_text`** + **`str.splitlines`**.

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

Финальный шаг книжной серии `file_reader` — идентичен `reading_from_a_file/file_reader.py`. Читает текстовый файл, разбивает на строки через `splitlines()` и выводит каждую.

(Небольшое замечание: в этой версии под `for` стоит отступ в 2 пробела, тогда как большинство стайл-гайдов Python — и остальная часть книги — используют 4 пробела. Оба варианта работают; 4 пробела — рекомендация PEP 8.)

### Использованные методы / концепции

- **`Path.read_text`** + **`str.splitlines`**.
