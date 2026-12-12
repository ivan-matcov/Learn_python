# hello_world_variables_2.py

## Section 1: English explanation

### Code

```python
message = "Hello Python world!"
print(message)

message = "Hello Python Crash Course world!"
print(message)
```

### Explanation

This program demonstrates that **a variable's value can change at any time**.

- **Lines 1–2:** Create the variable `message` with the value `"Hello Python world!"` and print it.
- **Line 4:** Reassign `message` to a new value: `"Hello Python Crash Course world!"`. The old value is discarded, and `message` now refers to the new string.
- **Line 5:** Print `message` again — this time it shows the new value.

When the program runs, the output is:

```
Hello Python world!
Hello Python Crash Course world!
```

The key takeaway: in Python, you can reassign a variable as many times as you like, and at any moment its value is whatever was assigned to it most recently.

### Methods / Concepts used

- **Variable reassignment** — assigning a new value to an existing variable.
- **`print()`** called multiple times for sequential output.

---

## Раздел 2: Русский перевод

### Код

```python
message = "Hello Python world!"
print(message)

message = "Hello Python Crash Course world!"
print(message)
```

### Объяснение

Эта программа показывает, что **значение переменной может меняться в любое время**.

- **Строки 1–2:** Создают переменную `message` со значением `"Hello Python world!"` и выводят её.
- **Строка 4:** Переприсваивает `message` новое значение: `"Hello Python Crash Course world!"`. Старое значение теряется, и `message` теперь указывает на новую строку.
- **Строка 5:** Снова выводит `message` — на этот раз отображается новое значение.

При запуске программы вывод будет таким:

```
Hello Python world!
Hello Python Crash Course world!
```

Главный вывод: в Python можно переприсваивать переменную сколько угодно раз, и в любой момент её значение — то, что было присвоено последним.

### Использованные методы / концепции

- **Переприсваивание переменной** — присваивание нового значения существующей переменной.
- **`print()`**, вызванная несколько раз для последовательного вывода.
