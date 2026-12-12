# alice_2_analyzing_text.py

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

Final step of the book's `alice` series — identical to `exceptions/alice.py`. Counts the approximate number of words in *Alice in Wonderland* using **`try`/`except`/`else`** to handle a possibly-missing file.

- The `try` block contains *only* the risky operation (reading the file).
- The `except` block prints a friendly message if the file is missing.
- The `else` block runs only on success — it does the actual word counting.

### Methods / Concepts used

- **`try`/`except`/`else`** with **`FileNotFoundError`**.
- **`str.split()`** (default whitespace mode).
- **`Path.read_text(encoding='utf-8')`**.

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

Финальный шаг книжной серии `alice` — идентичен `exceptions/alice.py`. Считает примерное количество слов в «Алисе в Стране чудес» через **`try`/`except`/`else`**, чтобы обработать возможное отсутствие файла.

- В блоке `try` *только* рискованная операция (чтение файла).
- Блок `except` выводит дружелюбное сообщение, если файла нет.
- Блок `else` выполняется только при успехе — выполняет сам подсчёт слов.

### Использованные методы / концепции

- **`try`/`except`/`else`** с **`FileNotFoundError`**.
- **`str.split()`** (по умолчанию по пробелам).
- **`Path.read_text(encoding='utf-8')`**.
