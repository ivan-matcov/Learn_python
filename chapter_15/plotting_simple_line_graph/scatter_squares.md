# scatter_squares.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)

# Set chart title and label axes.
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

# Set size of tick labels.
ax.tick_params(labelsize=14)

# Set the range for each axis.
ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style='plain')

plt.show()
```

### Explanation

This program plots the first 1,000 squares as a **scatter plot** with a color gradient.

#### Generating the data

```python
x_values = range(1, 1001)
y_values = [x**2 for x in x_values]
```

`range(1, 1001)` produces 1 through 1000. The list comprehension squares each x. Two parallel sequences again — the matplotlib pattern.

Note `1_100_000` later — Python lets you put **underscores in numeric literals** for readability. `1_100_000` is exactly the same as `1100000`, just much easier to read.

#### `ax.scatter(x, y, c=..., cmap=..., s=10)`

| Argument | Meaning |
|---|---|
| `x_values, y_values` | The points. |
| `c=y_values` | The **color** of each point. Here we pass the y-values themselves, so points further from zero are colored differently than points close to zero. |
| `cmap=plt.cm.Blues` | The **colormap** to use. `Blues` is a built-in gradient from light blue to dark blue. |
| `s=10` | Marker size. Smaller markers (`s=10`) work well with 1,000 points. |

The combination of `c=y_values` + `cmap=plt.cm.Blues` creates a nice visual where larger values appear in deeper blue.

#### Manual axis ranges and `ticklabel_format`

```python
ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style='plain')
```

- `ax.axis([xmin, xmax, ymin, ymax])` — set the visible range manually. Here we extend a bit beyond the data so points aren't right at the edge.
- `ax.ticklabel_format(style='plain')` — by default, matplotlib uses scientific notation for large numbers (`1.0e6`). `'plain'` forces it to write `1000000` literally.

### Methods / Concepts used

- **`ax.scatter(x, y, c, cmap, s)`** for scatter plots with color/size mapping.
- **Colormaps** (`plt.cm.Blues`, `plt.cm.viridis`, etc.).
- **List comprehension** for the y-values.
- **Numeric literal underscores** (`1_100_000`).
- **`ax.axis([...])`** + **`ticklabel_format(style='plain')`** for explicit axis control.

---

## Раздел 2: Русский перевод

### Код

```python
import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)

ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

ax.tick_params(labelsize=14)

ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style='plain')

plt.show()
```

### Объяснение

Эта программа строит первые 1000 квадратов как **точечный график (scatter)** с цветовым градиентом.

#### Генерация данных

```python
x_values = range(1, 1001)
y_values = [x**2 for x in x_values]
```

`range(1, 1001)` даёт числа от 1 до 1000. List comprehension возводит каждое в квадрат. Снова две параллельные последовательности — паттерн matplotlib.

Заметьте `1_100_000` ниже — Python позволяет ставить **подчёркивания в числовых литералах** для читаемости. `1_100_000` это ровно то же, что `1100000`, но читается сильно проще.

#### `ax.scatter(x, y, c=..., cmap=..., s=10)`

| Аргумент | Значение |
|---|---|
| `x_values, y_values` | Точки. |
| `c=y_values` | **Цвет** каждой точки. Передаём сами y-значения — точки, удалённые от нуля, окрасятся иначе, чем близкие к нулю. |
| `cmap=plt.cm.Blues` | **Колорамапа**. `Blues` — встроенный градиент от светло-голубого к тёмно-синему. |
| `s=10` | Размер маркера. Меньшие маркеры (`s=10`) хороши для 1000 точек. |

Связка `c=y_values` + `cmap=plt.cm.Blues` создаёт красивый визуал: большие значения — насыщеннее синие.

#### Ручные пределы осей и `ticklabel_format`

```python
ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style='plain')
```

- `ax.axis([xmin, xmax, ymin, ymax])` — задать видимый диапазон вручную. Здесь чуть шире данных, чтобы точки не упирались в края.
- `ax.ticklabel_format(style='plain')` — по умолчанию matplotlib для больших чисел использует научную нотацию (`1.0e6`). `'plain'` заставляет писать `1000000` буквально.

### Использованные методы / концепции

- **`ax.scatter(x, y, c, cmap, s)`** — точечный график с маппингом цвета/размера.
- **Колорамапы** (`plt.cm.Blues`, `plt.cm.viridis` и т.д.).
- **List comprehension** для y.
- **Подчёркивания в числовых литералах** (`1_100_000`).
- **`ax.axis([...])`** + **`ticklabel_format(style='plain')`** — явный контроль осей.
