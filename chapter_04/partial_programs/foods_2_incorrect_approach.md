# foods_2_incorrect_approach.py

## Section 1: English explanation

### Code

```python
my_foods = ['pizza', 'falafel', 'carrot cake']

# This doesn't work:
friend_foods = my_foods

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)
```

### Explanation

This file shows the **wrong way** to copy a list — and the surprising result it produces. The book uses it to motivate the slice-copy technique in the corrected version (`foods.py`).

- **Line 1:** Creates the list `my_foods`.
- **Line 4:** `friend_foods = my_foods` — this does **not** make a copy. It just creates a second name (`friend_foods`) that points to the **exact same list** in memory. Both names refer to one list.
- **Lines 6–7:** Each `.append()` call modifies the one shared list. After both calls, the list contains all four items.
- **Lines 9–13:** Both `print()` calls show the same combined list, which is **not** what we wanted — we expected `my_foods` to contain only `'cannoli'` and `friend_foods` only `'ice cream'`.

Output:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']
```

The fix (used in `foods.py`) is to copy the list with a slice: `friend_foods = my_foods[:]`.

This concept — **multiple names pointing to the same object** — is called **aliasing**, and is one of the most common sources of confusion for beginners.

### Methods / Concepts used

- **Aliasing** (multiple names pointing to one object).
- **Mutable objects** (lists) modified through any reference are seen via all references.
- The **slice copy** `[:]` as the standard fix.

---

## Раздел 2: Русский перевод

### Код

```python
my_foods = ['pizza', 'falafel', 'carrot cake']

# This doesn't work:
friend_foods = my_foods

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)
```

### Объяснение

Этот файл показывает **неправильный способ** скопировать список — и неожиданный результат, который при этом получается. Книга использует его, чтобы мотивировать приём с копированием через срез в исправленной версии (`foods.py`).

- **Строка 1:** Создаёт список `my_foods`.
- **Строка 4:** `friend_foods = my_foods` — **не** создаёт копию. Это лишь даёт второе имя (`friend_foods`), которое указывает на **тот же самый список** в памяти. Оба имени ссылаются на один список.
- **Строки 6–7:** Каждый вызов `.append()` изменяет этот единственный общий список. После обоих вызовов список содержит все четыре элемента.
- **Строки 9–13:** Оба `print()` выводят один и тот же объединённый список — это **не** то, чего мы хотели: ожидалось, что `my_foods` будет содержать только `'cannoli'`, а `friend_foods` — только `'ice cream'`.

Вывод:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']
```

Исправление (использовано в `foods.py`) — копировать список срезом: `friend_foods = my_foods[:]`.

Это явление — **несколько имён, указывающих на один объект** — называется **алиасингом** (aliasing) и является одним из самых распространённых источников путаницы у начинающих.

### Использованные методы / концепции

- **Алиасинг** (несколько имён указывают на один объект).
- **Изменяемые объекты** (списки), изменённые через одну ссылку, видны через все ссылки.
- **Копирование срезом** `[:]` как стандартное решение.
