# random_walk.py

## Section 1: English explanation

### Code

```python
from random import choice


class RandomWalk:
    """A class to generate random walks."""

    def __init__(self, num_points=5000):
        """Initialize attributes of a walk."""
        self.num_points = num_points

        # All walks start at (0, 0).
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        """Calculate all the points in the walk."""
        # Keep taking steps until the walk reaches the desired length.
        while len(self.x_values) < self.num_points:

            # Decide which direction to go, and how far to go.
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance

            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            # Reject moves that go nowhere.
            if x_step == 0 and y_step == 0:
                continue

            # Calculate the new position.
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)
```

### Explanation

A **random walk** is a path made of successive random steps. Real-world examples: a pollen grain jiggling in water (Brownian motion), a slowly diffusing scent, a grazing animal looking for food. This class produces 2D random walks for visualization.

#### `from random import choice`

`random` is in Python's standard library. `choice(seq)` returns one element picked uniformly at random from the given sequence.

#### `__init__` — starting state

```python
self.num_points = num_points
self.x_values = [0]
self.y_values = [0]
```

Every walk starts at the origin `(0, 0)`. The two lists will grow as the walk proceeds — they always have the same length.

#### `fill_walk` — the algorithm

A `while` loop keeps adding steps until the lists are long enough.

For each iteration:

1. **Pick a direction** with `choice([1, -1])` — either +1 (right/up) or -1 (left/down). Equal probability.
2. **Pick a distance** with `choice([0, 1, 2, 3, 4])` — between 0 and 4 cells. The `0` matters: it means a coordinate may not move at all this step.
3. **Multiply** to get the signed step.
4. **Reject 0,0 steps** — `if x_step == 0 and y_step == 0: continue` — both axes must not be zero, otherwise we'd be standing still.
5. **Compute the new position** by adding the step to the last position.
6. **Append** to both lists.

#### Why `x_values[-1]` and not a counter?

Slick: `self.x_values[-1]` is "the current x" without storing it separately. The list itself **is** the path; the last element is always the current position.

#### Why `0` is in the distance choices

Including `0` allows for steps purely along one axis (move only horizontally or only vertically). Without `0`, every step would always move diagonally, producing a less interesting walk pattern.

This class is **just data** — no plotting. The companion `rw_visual.py` reads the produced lists and plots them. Separating data generation from visualization is the **MVC-ish principle**: model (data) and view (plot) live in different files.

### Methods / Concepts used

- **`random.choice(seq)`** — uniform random pick.
- **`while len(...) < ...:`** loop with `continue` for rejection.
- **List growing** as state with `[-1]` for current position.
- **Separation of concerns** — model file vs visualization file.

---

## Раздел 2: Русский перевод

### Код

```python
from random import choice


class RandomWalk:
    """A class to generate random walks."""

    def __init__(self, num_points=5000):
        """Initialize attributes of a walk."""
        self.num_points = num_points

        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        """Calculate all the points in the walk."""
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

### Объяснение

**Случайное блуждание** — путь из последовательных случайных шагов. Реальные примеры: дрожание пыльцы в воде (броуновское движение), распространение запаха, поиск пищи пасущимся животным. Этот класс создаёт двумерные блуждания для визуализации.

#### `from random import choice`

`random` — стандартная библиотека Python. `choice(seq)` возвращает один элемент, выбранный равновероятно из последовательности.

#### `__init__` — стартовое состояние

```python
self.num_points = num_points
self.x_values = [0]
self.y_values = [0]
```

Любое блуждание стартует из начала координат `(0, 0)`. Два списка растут по мере шагов — они всегда одинаковой длины.

#### `fill_walk` — алгоритм

Цикл `while` добавляет шаги, пока списки не достигнут нужной длины.

На каждой итерации:

1. **Выбор направления** через `choice([1, -1])` — +1 (вправо/вверх) или -1 (влево/вниз). Равные вероятности.
2. **Выбор расстояния** через `choice([0, 1, 2, 3, 4])` — от 0 до 4 клеток. `0` важен: значит, координата может не двинуться вовсе.
3. **Умножение** даёт знаковый шаг.
4. **Отклонение шагов 0,0** — `if x_step == 0 and y_step == 0: continue` — обе оси не должны быть нулевыми, иначе стоим на месте.
5. **Новая позиция** = последняя + шаг.
6. **Добавление** в оба списка.

#### Почему `x_values[-1]`, а не счётчик?

Изящно: `self.x_values[-1]` — это «текущий x» без отдельной переменной. Список сам по себе **и есть** путь; последний элемент — всегда текущая позиция.

#### Почему `0` в списке расстояний

Включение `0` позволяет шаги строго по одной оси (только по горизонтали или только по вертикали). Без `0` каждый шаг был бы диагональным, и узор оказался бы менее интересным.

Класс — **только данные**, без отрисовки. Спутник-файл `rw_visual.py` читает готовые списки и рисует их. Разделение генерации данных и визуализации — **MVC-подобный принцип**: модель (данные) и представление (график) живут в разных файлах.

### Использованные методы / концепции

- **`random.choice(seq)`** — равновероятный выбор.
- Цикл **`while len(...) < ...:`** с `continue` для отбрасывания.
- **Растущий список** как состояние, `[-1]` — текущая позиция.
- **Разделение ответственностей** — файл модели vs файл визуализации.
