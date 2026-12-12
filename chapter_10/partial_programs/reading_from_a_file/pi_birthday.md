# pi_birthday.py (partial_programs)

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

birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
    print("Your birthday appears in the first million digits of pi!")
else:
    print("Your birthday does not appear in the first million digits of pi.")
```

### Explanation

Identical to the chapter's `reading_from_a_file/pi_birthday.py`. Reads the million-digit pi string and checks whether the user's birthday (entered as a 6-character string) appears anywhere inside it using the `in` operator on strings.

### Methods / Concepts used

- File reading + string assembly.
- **`in`** for substring search.
- **`input()`**.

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

birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
    print("Your birthday appears in the first million digits of pi!")
else:
    print("Your birthday does not appear in the first million digits of pi.")
```

### Объяснение

Идентичен `reading_from_a_file/pi_birthday.py` главы. Читает строку с миллионом цифр π и проверяет, встречается ли в ней дата рождения пользователя (введённая как 6-символьная строка), через оператор `in` на строках.

### Использованные методы / концепции

- Чтение файла + сборка строки.
- **`in`** для поиска подстроки.
- **`input()`**.
