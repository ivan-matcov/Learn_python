# pi_birthday.py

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

This program builds on `pi_string.py` by adding an interactive feature: it asks for the user's birthday and checks whether that string appears anywhere in the first million digits of pi.

- The first ten lines build `pi_string` exactly as in `pi_string.py`.
- `input(...)` reads a string like `"032395"` (March 23, 1995).
- `if birthday in pi_string:` — the **`in`** operator on strings checks for **substring** membership. So it returns `True` if `"032395"` appears anywhere inside `pi_string`.

For most 6-digit dates, the answer is **yes** — by simple probability, almost every short string of digits shows up somewhere in a million digits.

Example session:

```
Enter your birthday, in the form mmddyy: 032395
Your birthday appears in the first million digits of pi!
```

### Methods / Concepts used

- **`in`** for substring search on strings.
- File reading + string assembly (same as `pi_string.py`).
- **`input()`** for user interaction.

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

Эта программа развивает `pi_string.py`, добавляя интерактивность: спрашивает дату рождения пользователя и проверяет, встречается ли она где-нибудь в первом миллионе цифр числа π.

- Первые десять строк собирают `pi_string` так же, как в `pi_string.py`.
- `input(...)` принимает строку вроде `"032395"` (23 марта 1995).
- `if birthday in pi_string:` — оператор **`in`** для строк проверяет принадлежность **подстроки**. Возвращает `True`, если `"032395"` встречается где-либо внутри `pi_string`.

Для большинства 6-значных дат ответ **да** — по простой вероятности, почти любая короткая числовая строка встречается где-то в миллионе цифр.

Пример сессии:

```
Enter your birthday, in the form mmddyy: 032395
Your birthday appears in the first million digits of pi!
```

### Использованные методы / концепции

- **`in`** для поиска подстроки в строке.
- Чтение файла + сборка строки (как в `pi_string.py`).
- **`input()`** для взаимодействия с пользователем.
