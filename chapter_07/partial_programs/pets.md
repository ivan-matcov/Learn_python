# pets.py (partial_programs)

## Section 1: English explanation

### Code

```python
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)

while 'cat' in pets:
    pets.remove('cat')

print(pets)
```

### Explanation

Identical to the chapter's main `pets.py`. Demonstrates a `while` loop using **`in`** as the condition and **`.remove()`** in the body to delete every occurrence of `'cat'` from the list.

- `.remove(value)` only deletes the first match per call.
- The loop keeps removing until `'cat' in pets` becomes `False`.

Output:

```
['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
['dog', 'dog', 'goldfish', 'rabbit']
```

### Methods / Concepts used

- **`while`** + **`in`** as condition.
- **`.remove()`**.

---

## Раздел 2: Русский перевод

### Код

```python
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)

while 'cat' in pets:
    pets.remove('cat')

print(pets)
```

### Объяснение

Идентичен основному `pets.py` главы. Демонстрирует цикл `while` с условием **`in`** и вызовом **`.remove()`** в теле, удаляющим каждое вхождение `'cat'`.

- `.remove(значение)` за один вызов удаляет только первое совпадение.
- Цикл продолжает удалять, пока `'cat' in pets` не станет `False`.

Вывод:

```
['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
['dog', 'dog', 'goldfish', 'rabbit']
```

### Использованные методы / концепции

- **`while`** + **`in`** как условие.
- **`.remove()`**.
