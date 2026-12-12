# user.py

## Section 1: English explanation

### Code

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

### Explanation

This program introduces **dictionaries** and shows how to **iterate over their key/value pairs**.

A **dictionary** is a collection of **key → value** pairs, written with curly braces `{ }`. Unlike a list (where items are accessed by integer index), dictionary items are accessed by their **key**, which can be any immutable value (most often a string).

- **Lines 1–5:** Create a dictionary `user_0` with three string keys (`'username'`, `'first'`, `'last'`) and three string values. The trailing comma after the last pair is allowed and harmless — it makes adding new entries easier.
- **Line 7:** `for key, value in user_0.items():` — uses the **`.items()`** method, which yields tuples of `(key, value)` for every entry. Python automatically **unpacks** each tuple into the two loop variables `key` and `value`. (You can name them anything; `k, v` would also work.)
- **Lines 8–9:** Print each pair, separated by a blank line (`\n`).

Output:

```

Key: username
Value: efermi

Key: first
Value: enrico

Key: last
Value: fermi
```

Three related dictionary-iteration methods:

| Method | Yields |
|---|---|
| `.items()` | `(key, value)` pairs |
| `.keys()` | just the keys (often used when you only care about names) |
| `.values()` | just the values |

Iteration order is the **insertion order** (guaranteed since Python 3.7).

### Methods / Concepts used

- **Dictionary literal** with `{key: value, ...}`.
- **`.items()`** — iterates over `(key, value)` pairs.
- **Tuple unpacking** in the `for` statement.

---

## Раздел 2: Русский перевод

### Код

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

### Объяснение

Эта программа знакомит со **словарями (dictionaries)** и показывает, как **перебирать их пары ключ/значение**.

**Словарь** — это коллекция пар **ключ → значение**, записанная в фигурных скобках `{ }`. В отличие от списка (где элементы получают по целочисленному индексу), элементы словаря получают по **ключу**, которым может быть любое неизменяемое значение (чаще всего строка).

- **Строки 1–5:** Создают словарь `user_0` с тремя строковыми ключами (`'username'`, `'first'`, `'last'`) и тремя строковыми значениями. Завершающая запятая после последней пары допустима и безопасна — она упрощает добавление новых записей.
- **Строка 7:** `for key, value in user_0.items():` — использует метод **`.items()`**, выдающий кортежи `(ключ, значение)` для каждой записи. Python автоматически **распаковывает** каждый кортеж в две переменные цикла — `key` и `value`. (Имена могут быть любыми; `k, v` тоже сработает.)
- **Строки 8–9:** Выводят каждую пару, разделяя их пустой строкой (`\n`).

Вывод:

```

Key: username
Value: efermi

Key: first
Value: enrico

Key: last
Value: fermi
```

Три связанных метода перебора словаря:

| Метод | Выдаёт |
|---|---|
| `.items()` | пары `(ключ, значение)` |
| `.keys()` | только ключи (часто, когда нужны только имена) |
| `.values()` | только значения |

Порядок перебора — **порядок вставки** (гарантирован начиная с Python 3.7).

### Использованные методы / концепции

- **Литерал словаря** `{ключ: значение, ...}`.
- **`.items()`** — перебор пар `(ключ, значение)`.
- **Распаковка кортежа** в инструкции `for`.
