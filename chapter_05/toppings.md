# toppings.py

## Section 1: English explanation

### Code

```python
available_toppings = ['mushrooms', 'olives', 'green peppers',
                        'pepperoni', 'pineapple', 'extra cheese']

requested_toppings = ['mushrooms', 'french fries', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
        
print("\nFinished making your pizza!")
```

### Explanation

This program combines a **`for` loop**, an **`if`/`else`** test, and the **`in` membership operator** to validate a customer's pizza order.

- **Lines 1–2:** Defines `available_toppings`, a list of toppings the pizzeria offers. Notice the list spans two lines — Python allows that as long as you're inside `[ ]`, `( )`, or `{ }`. The continuation indentation has no syntactic meaning, just visual alignment.
- **Line 4:** Defines `requested_toppings`, what the customer asked for.
- **Line 6:** Loops over each requested topping.
- **Line 7:** `if requested_topping in available_toppings:` — the **`in` operator** checks whether the value is found in the collection on the right. It returns `True` or `False`.
- **Line 8:** If the topping is on the menu, print "Adding ...".
- **Lines 9–10:** Otherwise (`else`), print a "Sorry, we don't have ..." message.
- **Line 12:** After the loop finishes, prints a closing message. The `\n` adds a blank line for separation.

For `'french fries'` (which is *not* in `available_toppings`), the `in` test is `False`, so the `else` branch runs.

Output:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

Companion operator: **`not in`** — returns `True` when an item is *not* in the collection. (See `banned_users.py` for an example.)

### Methods / Concepts used

- **`for` loop** combined with **`if`/`else`**.
- **`in`** membership operator on a list.
- **f-strings** for output formatting.
- **Multi-line list literal** — splitting a list across multiple lines for readability.

---

## Раздел 2: Русский перевод

### Код

```python
available_toppings = ['mushrooms', 'olives', 'green peppers',
                        'pepperoni', 'pineapple', 'extra cheese']

requested_toppings = ['mushrooms', 'french fries', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
        
print("\nFinished making your pizza!")
```

### Объяснение

Эта программа объединяет **цикл `for`**, проверку **`if`/`else`** и оператор принадлежности **`in`**, чтобы проверить заказ пиццы клиента.

- **Строки 1–2:** Определяют `available_toppings` — список начинок, которые предлагает пиццерия. Обратите внимание, что список занимает две строки — Python это разрешает, пока вы внутри `[ ]`, `( )` или `{ }`. Отступ продолжения не имеет синтаксического значения, это только визуальное выравнивание.
- **Строка 4:** Определяет `requested_toppings` — то, что заказал клиент.
- **Строка 6:** Цикл по каждой запрошенной начинке.
- **Строка 7:** `if requested_topping in available_toppings:` — оператор **`in`** проверяет, находится ли значение в коллекции справа. Возвращает `True` или `False`.
- **Строка 8:** Если начинка есть в меню, выводит «Adding ...».
- **Строки 9–10:** Иначе (`else`) выводит сообщение «Sorry, we don't have ...».
- **Строка 12:** После завершения цикла выводит финальное сообщение. `\n` добавляет пустую строку для разделения.

Для `'french fries'` (которой *нет* в `available_toppings`) проверка `in` возвращает `False`, поэтому выполняется ветка `else`.

Вывод:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

Парный оператор: **`not in`** — возвращает `True`, когда элемента *нет* в коллекции. (См. `banned_users.py` как пример.)

### Использованные методы / концепции

- **Цикл `for`** в сочетании с **`if`/`else`**.
- Оператор принадлежности **`in`** на списке.
- **f-строки** для форматирования вывода.
- **Многострочный литерал списка** — разбиение списка на несколько строк для читаемости.
