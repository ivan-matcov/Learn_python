# pets.py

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

This program demonstrates a **`while` loop combined with `.remove()`** to delete **all** occurrences of a value from a list — something that `.remove()` alone can't do (it only removes the first match).

- **Line 1:** A list with multiple repeats of `'cat'`.
- **Line 2:** Print the original list.
- **Line 4:** `while 'cat' in pets:` — the **`while` loop** keeps running as long as the condition is `True`. Here it checks whether `'cat'` is still somewhere in the list.
- **Line 5:** `pets.remove('cat')` removes the **first** `'cat'` it finds. After this, the loop checks the condition again. If there's still a `'cat'`, it removes another, and so on, until none remain.
- **Line 7:** Once `'cat'` is gone from the list, the condition is `False`, the loop stops, and we print the cleaned list.

Output:

```
['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
['dog', 'dog', 'goldfish', 'rabbit']
```

This is the classic **"loop while the condition holds true"** pattern. It's the right tool when you don't know in advance how many times the body needs to run — only when to stop.

A more efficient alternative for "remove all matches" is a list comprehension:

```python
pets = [pet for pet in pets if pet != 'cat']
```

It builds a new list in a single pass, which is faster for big lists. The `while`/`.remove()` form, on the other hand, modifies the existing list in place.

### Methods / Concepts used

- **`while` loop** with a condition that can become `False`.
- **`in`** membership test as a loop condition.
- **`.remove(value)`** removes the first matching element.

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

Эта программа демонстрирует **цикл `while` в сочетании с `.remove()`** для удаления **всех** вхождений значения из списка — чего `.remove()` сам по себе сделать не может (он удаляет только первое совпадение).

- **Строка 1:** Список с несколькими повторениями `'cat'`.
- **Строка 2:** Выводит исходный список.
- **Строка 4:** `while 'cat' in pets:` — **цикл `while`** выполняется, пока условие — `True`. Здесь проверяется, остался ли где-то в списке `'cat'`.
- **Строка 5:** `pets.remove('cat')` удаляет **первое** найденное вхождение `'cat'`. После этого цикл снова проверяет условие. Если `'cat'` ещё остался, удаляет следующий, и так до тех пор, пока ни одного не останется.
- **Строка 7:** Когда `'cat'` исчез из списка, условие — `False`, цикл останавливается, и выводится очищенный список.

Вывод:

```
['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
['dog', 'dog', 'goldfish', 'rabbit']
```

Это классический шаблон **«повторяй, пока выполняется условие»**. Подходит, когда заранее неизвестно, сколько раз выполнить тело цикла — известно только, когда остановиться.

Более эффективная альтернатива для «удалить все совпадения» — списочное включение:

```python
pets = [pet for pet in pets if pet != 'cat']
```

Оно строит новый список за один проход, что быстрее для больших списков. Вариант `while`/`.remove()`, напротив, изменяет существующий список на месте.

### Использованные методы / концепции

- **Цикл `while`** с условием, которое может стать `False`.
- Проверка принадлежности **`in`** как условие цикла.
- **`.remove(значение)`** удаляет первый совпадающий элемент.
