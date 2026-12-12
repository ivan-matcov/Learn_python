# rw_visual.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

from random_walk import RandomWalk

# Keep making new walks, as long as the program is active.
while True:
    # Make a random walk.
    rw = RandomWalk(50_000)
    rw.fill_walk()

    # Plot the points in the walk.
    plt.style.use('classic')
    fig, ax = plt.subplots()
    point_numbers = range(rw.num_points)
    ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues,
       edgecolors='none', s=1)
    ax.set_aspect('equal')

    # Emphasize the first and last points.
    ax.scatter(0, 0, c='green', edgecolors='none', s=100)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none',
        s=100)

    # Remove the axes.
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    
    plt.show()

    keep_running = input("Make another walk? (y/n): ")
    if keep_running == 'n':
        break
```

### Explanation

The visualization driver. Each iteration of the `while True:` loop builds and plots one new random walk; after the user closes the plot window they're prompted whether to make another.

#### `RandomWalk(50_000)` + `fill_walk()`

Creates a 50,000-point walk and computes all the points.

#### Coloring by step number

```python
point_numbers = range(rw.num_points)
ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues, ...)
```

- `point_numbers` is a sequence `0, 1, 2, ..., num_points-1`.
- Passing it as `c=` makes early points light blue, late points dark blue.
- This creates a beautiful **temporal gradient** — you can literally see the order of the steps.

`edgecolors='none'` disables the marker outlines (otherwise, with 50,000 markers, the borders would dominate). `s=1` makes the markers tiny — perfect for dense walks.

#### `ax.set_aspect('equal')`

Forces equal scaling on both axes — without this, matplotlib stretches the plot to fit the window and the walk looks distorted (a step right looks longer than a step up). Critical for square-grid data.

#### Highlighting first and last points

```python
ax.scatter(0, 0, c='green', edgecolors='none', s=100)
ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none', s=100)
```

Two **single-point scatters** are layered on top of the main one:
- A big green dot at the origin (start).
- A big red dot at the last point (end).

The trick of using `scatter` with one point is a clean way to draw an emphasized marker.

#### Hiding axes

```python
ax.get_xaxis().set_visible(False)
ax.get_yaxis().set_visible(False)
```

For a random walk, exact coordinate values aren't meaningful — what matters is the *shape*. Hiding the axes makes the visualization more elegant.

#### Loop control

```python
plt.show()
keep_running = input("Make another walk? (y/n): ")
if keep_running == 'n':
    break
```

`plt.show()` blocks until you close the plot window. After that, `input()` asks if the user wants another walk.

### Methods / Concepts used

- Using a custom data class (`RandomWalk`) inside a plot script.
- **`c=range(...)` + colormap** for temporal gradient effect.
- **`edgecolors='none'`** + small `s` for dense markers.
- **`set_aspect('equal')`** for undistorted spatial plots.
- **Layered scatters** (single point on top) for emphasis.
- **Hiding axes** with `get_xaxis().set_visible(False)`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Драйвер визуализации. Каждая итерация цикла `while True:` строит и отрисовывает одно новое блуждание; после закрытия окна графика пользователю предлагается сделать ещё одно.

#### `RandomWalk(50_000)` + `fill_walk()`

Создаёт блуждание из 50 000 точек и вычисляет все позиции.

#### Окраска по номеру шага

```python
point_numbers = range(rw.num_points)
ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues, ...)
```

- `point_numbers` — последовательность `0, 1, 2, ..., num_points-1`.
- Передача в `c=` делает ранние точки светло-голубыми, поздние — тёмно-синими.
- Получается красивый **временной градиент** — буквально видна последовательность шагов.

`edgecolors='none'` убирает обводку (иначе при 50 000 маркеров она бы доминировала). `s=1` делает маркеры крошечными — идеально для плотных блужданий.

#### `ax.set_aspect('equal')`

Принудительно делает одинаковый масштаб по обеим осям — без этого matplotlib растянет график под окно, и шаг вправо будет визуально длиннее шага вверх. Критично для данных на квадратной сетке.

#### Подсветка первой и последней точки

```python
ax.scatter(0, 0, c='green', edgecolors='none', s=100)
ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none', s=100)
```

Два **одноточечных scatter-а** наложены поверх основного:
- Большая зелёная точка в начале координат (старт).
- Большая красная точка в последней позиции (финиш).

Трюк с `scatter` от одной точки — чистый способ нарисовать акцентный маркер.

#### Скрытие осей

```python
ax.get_xaxis().set_visible(False)
ax.get_yaxis().set_visible(False)
```

Для случайного блуждания точные координаты не важны — важна *форма*. Скрытие осей делает визуализацию изящнее.

#### Управление циклом

```python
plt.show()
keep_running = input("Make another walk? (y/n): ")
if keep_running == 'n':
    break
```

`plt.show()` блокирует выполнение, пока вы не закроете окно. После — `input()` спрашивает, нужно ли ещё блуждание.

### Использованные методы / концепции

- Использование собственного класса данных (`RandomWalk`) внутри скрипта-графика.
- **`c=range(...)` + колорамапа** — эффект временного градиента.
- **`edgecolors='none'`** + маленький `s` для плотных маркеров.
- **`set_aspect('equal')`** для пространственных графиков без искажений.
- **Слоёные scatter-ы** (одна точка сверху) для акцента.
- **Скрытие осей** через `get_xaxis().set_visible(False)`.
