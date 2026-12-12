# toppings_5_multiple_lists.py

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

Final step of the book's `toppings` series — identical to the chapter's main `toppings.py`. It validates a customer's pizza request against a list of available toppings using a `for` loop, an `if`/`else`, and the **`in`** membership operator.

- For each requested topping, `requested_topping in available_toppings` returns `True` or `False`.
- `'french fries'` is not on the menu, so the `else` branch runs for it.
- After the loop, a final closing message is printed (with `\n` for a blank line).

Output:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

### Methods / Concepts used

- **`for`** + **`if`/`else`**.
- **`in`** membership operator.
- **f-strings** for formatted output.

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

Финальный шаг книжной серии `toppings` — идентичен основному `toppings.py` главы. Сверяет запрос клиента со списком доступных начинок, используя цикл `for`, `if`/`else` и оператор принадлежности **`in`**.

- Для каждой запрошенной начинки `requested_topping in available_toppings` возвращает `True` или `False`.
- `'french fries'` нет в меню, поэтому для него срабатывает ветка `else`.
- После цикла выводится финальное сообщение (с `\n` для пустой строки).

Вывод:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

### Использованные методы / концепции

- **`for`** + **`if`/`else`**.
- Оператор принадлежности **`in`**.
- **f-строки** для форматированного вывода.
