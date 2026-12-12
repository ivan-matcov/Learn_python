# making_pizzas.py (importing_1_specific_functions)

## Section 1: English explanation

### Code

```python
from pizza import make_pizza


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

This file demonstrates **import style 1**: importing **specific functions** from a module.

- **Line 1:** `from pizza import make_pizza` — pulls just the `make_pizza` function out of the `pizza` module and into the current namespace.
- **Lines 4–5:** Call the function directly, without any prefix: `make_pizza(...)`. No `pizza.` needed.

You can import multiple names at once by separating them with commas:

```python
from pizza import make_pizza, eat_pizza, deliver_pizza
```

**Pros:** Less typing; reads cleanly when you only need a few functions.
**Cons:** You can't tell at the call site which module `make_pizza` came from. If two modules both define `make_pizza`, the second `from ... import` overrides the first.

### Methods / Concepts used

- **`from module import name`** — selective import.

---

## Раздел 2: Русский перевод

### Код

```python
from pizza import make_pizza


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Этот файл демонстрирует **стиль импорта 1**: импорт **конкретных функций** из модуля.

- **Строка 1:** `from pizza import make_pizza` — берёт только функцию `make_pizza` из модуля `pizza` и помещает её в текущее пространство имён.
- **Строки 4–5:** Функция вызывается напрямую, без префикса: `make_pizza(...)`. Никаких `pizza.` не нужно.

Можно импортировать несколько имён сразу, перечислив через запятую:

```python
from pizza import make_pizza, eat_pizza, deliver_pizza
```

**Плюсы:** Меньше писать; читается чисто, если нужно лишь несколько функций.
**Минусы:** В месте вызова не видно, из какого модуля пришла `make_pizza`. Если два модуля определяют одну `make_pizza`, второй `from ... import` перезапишет первый.

### Использованные методы / концепции

- **`from модуль import имя`** — селективный импорт.
