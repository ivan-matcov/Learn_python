# cars_3_reverse_order.py

## Section 1: English explanation

### Code

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()
print(cars)
```

### Explanation

This is the **final step** in the book's `cars` series, showing how to reverse a list with the **`.reverse()`** list method.

- **Line 1:** Creates the list `cars` with four brand names in alphabetical-ish order.
- **Line 2:** Prints the list in its original order.
- **Line 4:** `cars.reverse()` reverses the list **in place** — it modifies `cars` directly and returns `None`. Don't assign its result back, or you'll overwrite the list with `None`.
- **Line 5:** Prints the reversed list.

Output:

```
['bmw', 'audi', 'toyota', 'subaru']
['subaru', 'toyota', 'audi', 'bmw']
```

Note: this file is identical to the chapter's main `cars.py`. The book uses the `partial_programs/` folder to track progressive code listings as the chapter introduces new concepts.

### Methods / Concepts used

- **`.reverse()`** — reverses a list in place.
- **In-place vs new-value-returning** methods.

---

## Раздел 2: Русский перевод

### Код

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()
print(cars)
```

### Объяснение

Это **финальный шаг** в книжной серии `cars`, демонстрирующий обращение списка методом **`.reverse()`**.

- **Строка 1:** Создаёт список `cars` с четырьмя марками.
- **Строка 2:** Выводит список в исходном порядке.
- **Строка 4:** `cars.reverse()` переворачивает список **на месте** — изменяет `cars` напрямую и возвращает `None`. Не присваивайте результат обратно, иначе перезапишете список значением `None`.
- **Строка 5:** Выводит перевёрнутый список.

Вывод:

```
['bmw', 'audi', 'toyota', 'subaru']
['subaru', 'toyota', 'audi', 'bmw']
```

Замечание: этот файл идентичен основному `cars.py` главы. Папка `partial_programs/` нужна книге, чтобы показать поэтапные листинги кода по мере введения новых концепций.

### Использованные методы / концепции

- **`.reverse()`** — переворачивает список на месте.
- **Методы, изменяющие на месте**, vs **методы, возвращающие новое значение**.
