# apostrophe.py

## Section 1: English explanation

### Code

```python
message = "One of Python's strengths is its diverse community."
print(message)
```

### Explanation

This program demonstrates how to include an **apostrophe** (single quote) inside a string.

- The string is wrapped in **double quotes** (`"..."`). Because of that, the apostrophe in `Python's` is treated as a regular character — it does not end the string.
- If you tried to wrap the same text in **single quotes** (`'One of Python's strengths...'`), Python would interpret the apostrophe after `Python` as the closing quote of the string, and you'd get a `SyntaxError`.

Two ways to handle apostrophes (and quotes more generally):
1. Use the **other type** of quotes around the string — as in this file.
2. **Escape** the apostrophe with a backslash: `'One of Python\'s strengths...'`.

Output:

```
One of Python's strengths is its diverse community.
```

### Methods / Concepts used

- **Double-quoted strings** vs single-quoted strings.
- **Embedded apostrophes** in strings.
- **Variable assignment** and **`print()`**.

---

## Раздел 2: Русский перевод

### Код

```python
message = "One of Python's strengths is its diverse community."
print(message)
```

### Объяснение

Эта программа показывает, как включить **апостроф** (одинарную кавычку) внутрь строки.

- Строка обёрнута в **двойные кавычки** (`"..."`). Благодаря этому апостроф в `Python's` воспринимается как обычный символ — он не завершает строку.
- Если попытаться обернуть тот же текст в **одинарные кавычки** (`'One of Python's strengths...'`), Python воспримет апостроф после `Python` как закрывающую кавычку строки, и возникнет `SyntaxError`.

Два способа работать с апострофами (и кавычками вообще):
1. Использовать **другой тип** кавычек вокруг строки — как в этом файле.
2. **Экранировать** апостроф обратной косой чертой: `'One of Python\'s strengths...'`.

Вывод:

```
One of Python's strengths is its diverse community.
```

### Использованные методы / концепции

- **Строки в двойных кавычках** vs строки в одинарных кавычках.
- **Апострофы внутри строк**.
- **Присваивание переменной** и **`print()`**.
