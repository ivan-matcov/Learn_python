# amusement_park.py

## Section 1: English explanation

### Code

```python
age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f"Your admission cost is ${price}.")
```

### Explanation

This program introduces the **`elif`** keyword (short for "else if") — a way to chain multiple, mutually exclusive conditions.

- **Line 1:** Sets `age` to 12.
- **Lines 3–10:** A multi-branch decision:
  1. `if age < 4:` — under 4 years old, free.
  2. `elif age < 18:` — at least 4 but under 18, $25.
  3. `elif age < 65:` — at least 18 but under 65, $40.
  4. `elif age >= 65:` — 65 or older, $20.
- **Line 12:** Prints the chosen price using an f-string. The `$` here is just a literal dollar sign (it has no special meaning in f-strings unless followed by `{`).

How `if`/`elif` works:
- Python checks each condition **top to bottom**.
- The **first** condition that is `True` causes its block to run, and the rest are skipped.
- That's why each `elif` only needs to express the *upper* bound — by the time Python reaches `elif age < 18`, it already knows `age >= 4`.

For `age = 12`:
- `age < 4` → `False`, skip.
- `age < 18` → `True`, run `price = 25`, then jump past the rest of the chain.
- `print(...)` outputs:

```
Your admission cost is $25.
```

A subtle improvement: the last `elif age >= 65` could simply be `else:`, since by that point we know nothing else matched. The book does this in a follow-up listing (`amusement_park_3_omitting_else.py`).

### Methods / Concepts used

- **`if` / `elif` / (`else`)** chain.
- **First-match-wins** evaluation order.
- **f-string** with a literal `$` sign.

---

## Раздел 2: Русский перевод

### Код

```python
age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f"Your admission cost is ${price}.")
```

### Объяснение

Эта программа знакомит с ключевым словом **`elif`** (сокращение от "else if") — способом связывать несколько взаимоисключающих условий.

- **Строка 1:** Задаёт `age = 12`.
- **Строки 3–10:** Многоветочное принятие решения:
  1. `if age < 4:` — младше 4 лет — бесплатно.
  2. `elif age < 18:` — от 4 до 18 — $25.
  3. `elif age < 65:` — от 18 до 65 — $40.
  4. `elif age >= 65:` — 65 и старше — $20.
- **Строка 12:** Выводит выбранную цену через f-строку. Знак `$` здесь — просто литеральный доллар (в f-строках он не имеет специального значения, если за ним не идёт `{`).

Как работает `if`/`elif`:
- Python проверяет условия **сверху вниз**.
- **Первое** условие, оказавшееся `True`, запускает свой блок, остальные пропускаются.
- Поэтому каждое `elif` достаточно описывает только *верхнюю* границу — к моменту достижения `elif age < 18` Python уже знает, что `age >= 4`.

Для `age = 12`:
- `age < 4` → `False`, пропуск.
- `age < 18` → `True`, выполняется `price = 25`, остальные ветки пропускаются.
- `print(...)` выводит:

```
Your admission cost is $25.
```

Тонкое улучшение: последний `elif age >= 65` можно заменить просто на `else:`, потому что к тому моменту мы знаем, что ничего другого не подошло. Книга делает это в следующем листинге (`amusement_park_3_omitting_else.py`).

### Использованные методы / концепции

- Цепочка **`if` / `elif` / (`else`)**.
- Порядок вычисления **«первое совпадение побеждает»**.
- **f-строка** с литеральным знаком `$`.
