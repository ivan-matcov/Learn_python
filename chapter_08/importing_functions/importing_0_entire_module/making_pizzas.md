# making_pizzas.py (importing_0_entire_module)

## Section 1: English explanation

### Code

```python
import pizza


pizza.make_pizza(16, 'pepperoni')
pizza.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

This file demonstrates **import style 0**: importing the **entire module**.

- **Line 1:** `import pizza` — looks for a file `pizza.py` in the same folder (or anywhere on Python's search path) and runs it once. After this, the name `pizza` refers to the whole module.
- **Lines 4–5:** To call the function, you must prefix it with the module name: `pizza.make_pizza(...)`. The dot is what tells Python "look inside the `pizza` module for `make_pizza`."

**Pros:** Very clear where each function comes from — no ambiguity.
**Cons:** A little more verbose; you have to type the module name each time.

This is the **safest** and most readable style when you're using many modules in the same file — there's never confusion about which module a name belongs to.

Output (same for all 5 import styles):

```

Making a 16-inch pizza with the following toppings:
- pepperoni

Making a 12-inch pizza with the following toppings:
- mushrooms
- green peppers
- extra cheese
```

### Methods / Concepts used

- **`import module_name`** — import the entire module.
- **Dotted access** `module.function()`.

---

## Раздел 2: Русский перевод

### Код

```python
import pizza


pizza.make_pizza(16, 'pepperoni')
pizza.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Этот файл демонстрирует **стиль импорта 0**: импорт **целого модуля**.

- **Строка 1:** `import pizza` — Python ищет файл `pizza.py` в той же папке (или где-нибудь по пути поиска Python) и однократно его выполняет. После этого имя `pizza` ссылается на весь модуль.
- **Строки 4–5:** Чтобы вызвать функцию, нужно указать модуль через точку: `pizza.make_pizza(...)`. Точка говорит Python: «ищи `make_pizza` внутри модуля `pizza`».

**Плюсы:** Очень понятно, откуда какая функция — никакой неоднозначности.
**Минусы:** Чуть многословнее; нужно каждый раз писать имя модуля.

Это **самый безопасный** и читабельный стиль, когда в одном файле используются много модулей — никогда не возникает путаницы, какому модулю принадлежит имя.

Вывод (одинаков для всех 5 стилей импорта):

```

Making a 16-inch pizza with the following toppings:
- pepperoni

Making a 12-inch pizza with the following toppings:
- mushrooms
- green peppers
- extra cheese
```

### Использованные методы / концепции

- **`import имя_модуля`** — импорт всего модуля.
- **Доступ через точку** `module.function()`.
