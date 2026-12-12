# magic_number.py

## Section 1: English explanation

### Code

```python
answer = 17

if answer != 42:
    print("That is not the correct answer. Please try again!")
```

### Explanation

This program introduces the **inequality operator (`!=`)** — "not equal to."

- **Line 1:** Stores the integer `17` in `answer`.
- **Line 3:** `if answer != 42:` — checks whether `answer` is **not** equal to `42`. Since `17 != 42` is `True`, the `if` body runs.
- **Line 4:** Prints the failure message.

Note: there's no `else` branch, which is perfectly fine — `if` without `else` simply does nothing when the test is `False`.

Output:

```
That is not the correct answer. Please try again!
```

The `!=` operator works on any types that support equality comparison — numbers, strings, lists, etc. It's the inverse of `==`.

The number `42` is a famous reference to *The Hitchhiker's Guide to the Galaxy*, where it's the answer to "the ultimate question of life, the universe, and everything."

### Methods / Concepts used

- **`!=`** inequality operator.
- **`if` without `else`**.

---

## Раздел 2: Русский перевод

### Код

```python
answer = 17

if answer != 42:
    print("That is not the correct answer. Please try again!")
```

### Объяснение

Эта программа знакомит с оператором **неравенства (`!=`)** — «не равно».

- **Строка 1:** Сохраняет целое `17` в `answer`.
- **Строка 3:** `if answer != 42:` — проверяет, **не** равно ли `answer` числу `42`. Поскольку `17 != 42` — это `True`, тело `if` выполняется.
- **Строка 4:** Выводит сообщение об ошибке.

Замечание: ветки `else` нет, и это нормально — `if` без `else` просто ничего не делает, если проверка вернула `False`.

Вывод:

```
That is not the correct answer. Please try again!
```

Оператор `!=` работает с любыми типами, поддерживающими сравнение на равенство — числа, строки, списки и т.д. Это противоположность `==`.

Число `42` — известная отсылка к роману *«Автостопом по галактике»*, где это ответ на «главный вопрос жизни, Вселенной и всего такого».

### Использованные методы / концепции

- Оператор неравенства **`!=`**.
- **`if` без `else`**.
