# word_count.py

## Section 1: English explanation

### Code

```python
from pathlib import Path


def count_words(path):
    """Count the approximate number of words in a file."""
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass
    else:
        # Count the approximate number of words in the file:
        words = contents.split()
        num_words = len(words)
        print(f"The file {path} has about {num_words} words.")

filenames = ['alice.txt', 'siddhartha.txt', 'moby_dick.txt',
        'little_women.txt']
for filename in filenames:
    path = Path(filename)
    count_words(path)
```

### Explanation

This program builds on `alice.py` by:
1. Wrapping the logic in a **function** (`count_words`).
2. Looping over **multiple files** instead of just one.
3. Using **`pass`** to **fail silently** when a file is missing.

#### The `pass` keyword

`pass` is Python's "do nothing" statement. It's a no-op placeholder used when syntax requires a statement but you don't actually want to do anything. Common uses:
- Empty function bodies during initial design.
- Empty `except` blocks (as here) — to ignore a specific error and move on.

Here, when `FileNotFoundError` is raised, `pass` makes the function silently skip that file. The next iteration of the loop continues normally.

#### "Failing silently" — pros and cons

| Pro | Con |
|---|---|
| User isn't bothered with errors they can't fix. | Real bugs may be hidden — files you *expected* to exist now disappear without warning. |
| Loops keep running through partial data. | Hard to debug when something goes wrong. |

In this case, the book's lesson is that you **don't always need a message** in `except`. Sometimes the right behavior is just to skip and continue. But use this judgement carefully.

If three of the four files are present, the output is three lines (one per file found) and no message about the missing one.

### Methods / Concepts used

- **Function** wrapping a `try`/`except`/`else`.
- **`pass`** — empty statement / silent failure.
- **Loop over filenames** with a function call inside.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path


def count_words(path):
    """Count the approximate number of words in a file."""
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass
    else:
        # Count the approximate number of words in the file:
        words = contents.split()
        num_words = len(words)
        print(f"The file {path} has about {num_words} words.")

filenames = ['alice.txt', 'siddhartha.txt', 'moby_dick.txt',
        'little_women.txt']
for filename in filenames:
    path = Path(filename)
    count_words(path)
```

### Объяснение

Эта программа развивает `alice.py`, добавляя:
1. Обёртку логики в **функцию** (`count_words`).
2. Цикл по **нескольким файлам** вместо одного.
3. Использование **`pass`** для **тихого пропуска** отсутствующего файла.

#### Ключевое слово `pass`

`pass` — это инструкция Python «ничего не делать». Используется как заглушка-«no-op», когда синтаксис требует инструкцию, но никаких действий не нужно. Типичные случаи:
- Пустые тела функций в момент проектирования.
- Пустые блоки `except` (как здесь) — игнорировать конкретную ошибку и идти дальше.

Здесь при возникновении `FileNotFoundError` `pass` заставляет функцию молча пропустить файл. Следующая итерация цикла идёт как обычно.

#### «Тихий пропуск» — за и против

| За | Против |
|---|---|
| Пользователя не беспокоят ошибки, которые он не может исправить. | Реальные баги могут скрываться — ожидаемые файлы исчезают без предупреждения. |
| Циклы работают на частичных данных. | Сложно отлаживать, когда что-то пошло не так. |

В данном случае урок книги в том, что в `except` **не всегда нужно сообщение**. Иногда правильно просто пропустить и продолжить. Но применяйте с осторожностью.

Если три из четырёх файлов есть, в выводе три строки (по одной на найденный файл) и никакого сообщения об отсутствующем.

### Использованные методы / концепции

- **Функция**, оборачивающая `try`/`except`/`else`.
- **`pass`** — пустая инструкция / тихий сбой.
- **Цикл по именам файлов** с вызовом функции внутри.
