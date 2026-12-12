# pi_string_2_million_digits.py

## Section 1: English explanation

### Code

```python
from pathlib import Path


path = Path('pi_million_digits.txt')
contents = path.read_text()

lines = contents.splitlines()
pi_string = ''
for line in lines:
    pi_string += line.lstrip()

print(f"{pi_string[:52]}...")
print(len(pi_string))
```

### Explanation

Final step of the book's `pi_string` series — identical to `reading_from_a_file/pi_string.py`. Reads a file with one million digits of pi, strips leading whitespace from each line, and concatenates everything into one big string.

### Methods / Concepts used

- **`Path.read_text`**, **`str.splitlines`**, **`str.lstrip`**.
- **String slicing**, **`len()`**.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path


path = Path('pi_million_digits.txt')
contents = path.read_text()

lines = contents.splitlines()
pi_string = ''
for line in lines:
    pi_string += line.lstrip()

print(f"{pi_string[:52]}...")
print(len(pi_string))
```

### Объяснение

Финальный шаг книжной серии `pi_string` — идентичен `reading_from_a_file/pi_string.py`. Читает файл с миллионом цифр π, удаляет ведущие пробелы у каждой строки и объединяет всё в одну большую строку.

### Использованные методы / концепции

- **`Path.read_text`**, **`str.splitlines`**, **`str.lstrip`**.
- **Срезы строк**, **`len()`**.
