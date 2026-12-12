# pi_string.py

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

This program reads a multi-line file containing the first million digits of pi and **rebuilds them into a single string** with no whitespace.

- Read the file with `read_text()`.
- Split into lines with `splitlines()`.
- Loop over the lines, calling **`.lstrip()`** on each — `lstrip` returns a copy with leading whitespace removed (the file has indentation on each line).
- Append the cleaned line to `pi_string`.
- After the loop, print:
  - `pi_string[:52]` — a slice of the first 52 characters (the first 50 digits plus `"3."`).
  - `len(pi_string)` — the total length, which should be over a million.

Sample output:

```
3.14159265358979323846264338327950288419716939937510...
1000002
```

The `1000002` includes the `3` and the `.`, plus the million digits.

Performance note: for very long strings, repeated `+=` is slower than `''.join(parts)` because each `+=` creates a brand new string. For a million-digit file this still runs in a fraction of a second, but for production code prefer `''.join(...)`.

### Methods / Concepts used

- **`Path.read_text()`**, **`str.splitlines()`**.
- **`str.lstrip()`** — remove leading whitespace.
- **String slicing** `s[:52]`.
- **`len()`**.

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

Эта программа читает многострочный файл с первым миллионом цифр числа π и **собирает их в одну строку** без пробелов.

- Чтение файла через `read_text()`.
- Разбиение на строки через `splitlines()`.
- Перебор строк, на каждой вызывается **`.lstrip()`** — возвращает копию строки без ведущих пробелов (в файле есть отступ на каждой строке).
- Очищенная строка дописывается в `pi_string`.
- После цикла выводятся:
  - `pi_string[:52]` — срез из 52 первых символов (первые 50 цифр плюс `"3."`).
  - `len(pi_string)` — общая длина, должна быть больше миллиона.

Пример вывода:

```
3.14159265358979323846264338327950288419716939937510...
1000002
```

`1000002` включает `3` и точку плюс миллион цифр.

Замечание по производительности: для очень длинных строк многократное `+=` медленнее, чем `''.join(parts)`, потому что каждое `+=` создаёт новую строку. Для миллиона цифр это всё ещё доли секунды, но в продакшен-коде лучше `''.join(...)`.

### Использованные методы / концепции

- **`Path.read_text()`**, **`str.splitlines()`**.
- **`str.lstrip()`** — удаление ведущих пробелов.
- **Срез строки** `s[:52]`.
- **`len()`**.
