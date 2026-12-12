# magicians_7_errors_forgetting_colon.py

## Section 1: English explanation

### Code

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians
    print(magician)
```

### Explanation

This is an **intentional error example** from the book. Notice line 2: there is **no colon (`:`) at the end of the `for` statement**. Python requires a colon to mark the start of an indented block (loops, conditionals, function/class definitions, etc.).

Running this file produces:

```
  File "magicians_7_errors_forgetting_colon.py", line 2
    for magician in magicians
                             ^
SyntaxError: expected ':'
```

The fix is simply:

```python
for magician in magicians:
    print(magician)
```

Common Python "block-starting" keywords that all require a trailing colon: `for`, `while`, `if`, `elif`, `else`, `def`, `class`, `try`, `except`, `finally`, `with`.

### Methods / Concepts used

- **`for` loop** syntax.
- **`SyntaxError`** raised at compile time.
- The mandatory **colon** at the end of block-starting statements.

---

## Раздел 2: Русский перевод

### Код

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians
    print(magician)
```

### Объяснение

Это **намеренный пример ошибки** из книги. Обратите внимание на строку 2: в конце оператора `for` **нет двоеточия (`:`)**. Python требует двоеточие, чтобы обозначить начало блока с отступом (циклы, условия, объявления функций/классов и т.д.).

При запуске этого файла получим:

```
  File "magicians_7_errors_forgetting_colon.py", line 2
    for magician in magicians
                             ^
SyntaxError: expected ':'
```

Исправление — просто:

```python
for magician in magicians:
    print(magician)
```

Стандартные «блокобразующие» ключевые слова Python, требующие двоеточия в конце: `for`, `while`, `if`, `elif`, `else`, `def`, `class`, `try`, `except`, `finally`, `with`.

### Использованные методы / концепции

- Синтаксис **цикла `for`**.
- **`SyntaxError`**, возникающий на этапе компиляции.
- Обязательное **двоеточие** в конце блокобразующих операторов.
