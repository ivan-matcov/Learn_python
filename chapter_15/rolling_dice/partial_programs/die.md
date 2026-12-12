# die.py (partial_programs)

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

Identical to the chapter's `rolling_dice/die.py`. A small `Die` class with a default 6 sides and a `.roll()` method built on `random.randint(1, num_sides)`.

For a detailed walkthrough see the main `die.md`.

### Methods / Concepts used

- Same as `die.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Идентичен `rolling_dice/die.py` главы. Маленький класс `Die` с дефолтным числом граней 6 и методом `.roll()` на основе `random.randint(1, num_sides)`.

Подробное объяснение — см. основной `die.md`.

### Использованные методы / концепции

- То же, что в `die.md`.
