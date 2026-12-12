# foods.py

## Section 1: English explanation

### Code

```python
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)
```

### Explanation

This program demonstrates how to **copy a list** correctly using a slice, so that two variables can be modified independently.

- **Line 1:** Creates the list `my_foods`.
- **Line 2:** `friend_foods = my_foods[:]` — the **slice `[:]`** with no start/stop returns a *new* list containing the same elements. So `friend_foods` is now a separate list (a **shallow copy**) that just happens to start with the same items.
- **Line 4:** Appends `'cannoli'` to `my_foods` only.
- **Line 5:** Appends `'ice cream'` to `friend_foods` only.
- **Lines 7–11:** Print both lists, confirming they're independent.

The crucial contrast is with the *incorrect* version (`partial_programs/foods_2_incorrect_approach.py`), which writes `friend_foods = my_foods` (no slice). That makes both names point to the **same** list, so any change is visible through both.

Output:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'ice cream']
```

### Methods / Concepts used

- **List copying** with the slice `[:]` (shallow copy).
- **Reference vs copy semantics** — assigning a list aliases it; slicing copies it.
- **`.append()`** list method.

---

## Раздел 2: Русский перевод

### Код

```python
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)
```

### Объяснение

Эта программа показывает, как правильно **скопировать список** с помощью среза, чтобы две переменные можно было изменять независимо.

- **Строка 1:** Создаёт список `my_foods`.
- **Строка 2:** `friend_foods = my_foods[:]` — **срез `[:]`** без начала/конца возвращает *новый* список с теми же элементами. Так что `friend_foods` теперь отдельный список (**поверхностная копия**, shallow copy), просто содержащий те же элементы.
- **Строка 4:** Добавляет `'cannoli'` только в `my_foods`.
- **Строка 5:** Добавляет `'ice cream'` только в `friend_foods`.
- **Строки 7–11:** Выводят оба списка, подтверждая их независимость.

Важный контраст — с *неправильной* версией (`partial_programs/foods_2_incorrect_approach.py`), где написано `friend_foods = my_foods` (без среза). Тогда оба имени ссылаются на **один и тот же** список, и любое изменение видно через оба.

Вывод:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'ice cream']
```

### Использованные методы / концепции

- **Копирование списка** срезом `[:]` (поверхностная копия).
- **Семантика ссылок vs копий** — присваивание создаёт алиас, срез создаёт копию.
- **Метод `.append()`** списка.
