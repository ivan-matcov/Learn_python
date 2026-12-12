# random_walk.py (partial_programs)

## Section 1: English explanation

### Code

```python
from random import choice


class RandomWalk:
    """A class to generate random walks."""

    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance

            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            if x_step == 0 and y_step == 0:
                continue

            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)
```

### Explanation

Identical to the chapter's `random_walks/random_walk.py`. Defines a 2D random-walk generator using `random.choice` for direction and distance, with rejection of zero-magnitude steps.

For a detailed walkthrough see the main `random_walk.md`.

### Methods / Concepts used

- Same as `random_walk.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Идентичен `random_walks/random_walk.py` главы. Определяет генератор двумерных случайных блужданий через `random.choice` для направления и расстояния, с отбрасыванием нулевых шагов.

Подробное объяснение — см. основной `random_walk.md`.

### Использованные методы / концепции

- То же, что в `random_walk.md`.
