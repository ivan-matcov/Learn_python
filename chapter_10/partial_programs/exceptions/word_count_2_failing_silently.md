# word_count_2_failing_silently.py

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

Final step of the book's `word_count` series — identical to `exceptions/word_count.py`. Demonstrates **failing silently** with `pass` inside an `except` block: when a file is missing, the function quietly skips it instead of printing an error.

### Methods / Concepts used

- **`try`/`except`/`else`** with **`pass`**.
- Function wrapping the safe read.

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

Финальный шаг книжной серии `word_count` — идентичен `exceptions/word_count.py`. Демонстрирует **тихий пропуск** через `pass` в блоке `except`: когда файл отсутствует, функция молча пропускает его вместо вывода ошибки.

### Использованные методы / концепции

- **`try`/`except`/`else`** с **`pass`**.
- Функция, оборачивающая безопасное чтение.
