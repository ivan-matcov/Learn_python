# die.py

## Section 1: English explanation

### Code

```python
from random import randint

class Die:
    """A class representing a single die."""

    def __init__(self, num_sides=6):
        """Assume a six-sided die."""
        self.num_sides = num_sides

    def roll(self):
        """"Return a random value between 1 and number of sides."""
        return randint(1, self.num_sides)
```

### Explanation

A minimal class modeling a die (singular of "dice").

- **`from random import randint`** — `randint(a, b)` returns a random integer in the **inclusive** range `[a, b]`. So `randint(1, 6)` returns 1, 2, 3, 4, 5, or 6 with equal probability.
- **`__init__(self, num_sides=6)`** — defaults to a 6-sided die. Pass `Die(20)` for a 20-sided die used in tabletop RPGs, `Die(10)` for a D10, etc.
- **`roll()`** — returns one random face value.

#### Why a class for something so small?

Three reasons:

1. **Customizable**: `Die(10)` and `Die(20)` reuse the same code.
2. **Composable**: you can have many `Die` instances — `die_1 = Die(); die_2 = Die(10)` — and roll each independently. The `dice_visual` programs do exactly this.
3. **Testable**: you can mock or seed `random` to write deterministic tests.

#### Tiny detail

Look closely at the docstring: `""""..."""` has **four quotes** at the start. That's a typo in the book — the first one is treated as part of the docstring text, the next three open the docstring. It works, but it's slightly unusual; the convention is three quotes (`"""..."""`).

### Methods / Concepts used

- **`random.randint(a, b)`** — random integer in `[a, b]`.
- **Default parameter** for flexibility.
- **Encapsulation** — die-rolling logic in one class.

---

## Раздел 2: Русский перевод

### Код

```python
from random import randint

class Die:
    """A class representing a single die."""

    def __init__(self, num_sides=6):
        """Assume a six-sided die."""
        self.num_sides = num_sides

    def roll(self):
        """"Return a random value between 1 and number of sides."""
        return randint(1, self.num_sides)
```

### Объяснение

Минимальный класс, моделирующий кубик.

- **`from random import randint`** — `randint(a, b)` возвращает случайное целое в **включающем** диапазоне `[a, b]`. То есть `randint(1, 6)` равновероятно даёт 1, 2, 3, 4, 5 или 6.
- **`__init__(self, num_sides=6)`** — по умолчанию 6-гранник. `Die(20)` для D20 (настольные RPG), `Die(10)` для D10 и т.д.
- **`roll()`** — возвращает одно случайное значение грани.

#### Зачем класс для такой мелочи?

Три причины:

1. **Настраиваемость**: `Die(10)` и `Die(20)` используют один и тот же код.
2. **Композиция**: можно иметь много экземпляров — `die_1 = Die(); die_2 = Die(10)` — и бросать независимо. Программы `dice_visual` именно так и делают.
3. **Тестируемость**: можно «замокать» или зерном детерминировать `random` для предсказуемых тестов.

#### Маленькая деталь

Посмотрите внимательно на docstring: `""""..."""` начинается с **четырёх кавычек**. Это опечатка в книге — первая считается частью текста docstring-а, следующие три открывают сам docstring. Работает, но нетипично; конвенция — три кавычки (`"""..."""`).

### Использованные методы / концепции

- **`random.randint(a, b)`** — случайное целое из `[a, b]`.
- **Параметр по умолчанию** для гибкости.
- **Инкапсуляция** — логика броска в одном классе.
