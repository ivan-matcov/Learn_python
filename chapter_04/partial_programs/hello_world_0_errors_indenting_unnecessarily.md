# hello_world_0_errors_indenting_unnecessarily.py

## Section 1: English explanation

### Code

```python
message = "Hello Python world!"
    print(message)
```

### Explanation

Another **intentional error example** from the book. Line 2 starts with an unnecessary indent. There's no `for`, `if`, `def`, or any other block-opening statement above it that would justify an indented block, so Python complains.

Running this file produces:

```
  File "hello_world_0_errors_indenting_unnecessarily.py", line 2
    print(message)
IndentationError: unexpected indent
```

In Python, **whitespace at the start of a line is part of the syntax**: it determines which block a statement belongs to. Random indentation is not allowed.

The fix is to align the second line with the first (no leading spaces):

```python
message = "Hello Python world!"
print(message)
```

### Methods / Concepts used

- **`IndentationError`**.
- **Indentation as syntax** in Python.

---

## Раздел 2: Русский перевод

### Код

```python
message = "Hello Python world!"
    print(message)
```

### Объяснение

Ещё один **намеренный пример ошибки** из книги. Строка 2 начинается с лишнего отступа. Над ней нет ни `for`, ни `if`, ни `def`, ни какого-либо другого блокобразующего оператора, который оправдал бы отступ, поэтому Python ругается.

При запуске файла получим:

```
  File "hello_world_0_errors_indenting_unnecessarily.py", line 2
    print(message)
IndentationError: unexpected indent
```

В Python **пробелы в начале строки — часть синтаксиса**: они определяют, к какому блоку относится оператор. Произвольные отступы не допускаются.

Исправление — выровнять вторую строку с первой (без ведущих пробелов):

```python
message = "Hello Python world!"
print(message)
```

### Использованные методы / концепции

- **`IndentationError`**.
- **Отступы как часть синтаксиса** Python.
