# alice.py

## Section 1: English explanation

### Code

```python
from pathlib import Path


path = Path('alice.txt')
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")
else:
    # Count the approximate number of words in the file:
    words = contents.split()
    num_words = len(words)
    print(f"The file {path} has about {num_words} words.")
```

### Explanation

This program introduces **`try`/`except`/`else`** — Python's exception-handling mechanism — and uses it to safely count words in a text file.

#### The structure

| Block | When it runs |
|---|---|
| `try:` | Code that **might** raise an exception. |
| `except SomeError:` | Runs only if the matching exception was raised in `try`. |
| `else:` | Runs only if `try` completed **without** any exception. |

So in this program:
- If `alice.txt` exists, `read_text()` succeeds, and the `else` block counts and reports the words.
- If `alice.txt` is missing, `read_text()` raises `FileNotFoundError`, the `except` block prints a friendly message, and the `else` block is skipped.

#### Why use `else` instead of putting the success code in `try`?

Two reasons:
1. **Narrower scope** — the `try` block should contain *only* the code that can raise the exception. Moving the success path to `else` makes it explicit and prevents accidentally catching exceptions from unrelated code (like a typo in the print statement).
2. **Readability** — readers can tell at a glance which code is "the protected operation" vs "what to do on success."

#### `str.split()`

Called with no arguments, `.split()` splits a string on **runs of whitespace** — spaces, tabs, newlines — and discards empty strings. So it works perfectly to roughly count words in a book.

`encoding='utf-8'` is best practice — it ensures the file is read consistently across operating systems.

Example output (if `alice.txt` exists):

```
The file alice.txt has about 29465 words.
```

If it doesn't:

```
Sorry, the file alice.txt does not exist.
```

### Methods / Concepts used

- **`try`/`except`/`else`** for handling exceptions.
- **`FileNotFoundError`**.
- **`Path.read_text(encoding='utf-8')`**.
- **`str.split()`** (whitespace mode).

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path


path = Path('alice.txt')
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")
else:
    # Count the approximate number of words in the file:
    words = contents.split()
    num_words = len(words)
    print(f"The file {path} has about {num_words} words.")
```

### Объяснение

Эта программа знакомит с **`try`/`except`/`else`** — механизмом обработки исключений в Python — и использует его, чтобы безопасно посчитать слова в текстовом файле.

#### Структура

| Блок | Когда выполняется |
|---|---|
| `try:` | Код, который **может** выбросить исключение. |
| `except КакоеТоИсключение:` | Выполняется, только если в `try` возникло соответствующее исключение. |
| `else:` | Выполняется, только если `try` завершился **без** исключений. |

В этой программе:
- Если `alice.txt` существует, `read_text()` отрабатывает, и блок `else` считает и сообщает количество слов.
- Если `alice.txt` нет, `read_text()` выбрасывает `FileNotFoundError`, блок `except` выводит сообщение, а блок `else` пропускается.

#### Зачем `else` вместо размещения успешного кода в `try`?

Две причины:
1. **Узкая область** — в `try` должен быть *только* код, способный выбросить исключение. Перенос успешного пути в `else` делает это явным и защищает от случайного перехвата исключений из несвязанного кода (например, опечатки в `print`).
2. **Читаемость** — читатель сразу видит, какая часть — «защищаемая операция», а какая — «что делать при успехе».

#### `str.split()`

Вызванный без аргументов `.split()` разделяет строку по **последовательностям пробелов** — пробелы, табы, переносы строк — и отбрасывает пустые. Идеально подходит, чтобы примерно посчитать слова в книге.

`encoding='utf-8'` — хорошая практика: гарантирует одинаковое чтение файла на разных ОС.

Пример вывода (если `alice.txt` есть):

```
The file alice.txt has about 29465 words.
```

Если нет:

```
Sorry, the file alice.txt does not exist.
```

### Использованные методы / концепции

- **`try`/`except`/`else`** для обработки исключений.
- **`FileNotFoundError`**.
- **`Path.read_text(encoding='utf-8')`**.
- **`str.split()`** (по пробелам).
