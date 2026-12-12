# mpl_squares.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(input_values, squares, linewidth=3)

# Set chart title and label axes.
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

# Set size of tick labels.
ax.tick_params(labelsize=14)

plt.show()
```

### Explanation

This is the **first matplotlib plot** in the book — a simple line graph of the squares 1²=1, 2²=4, …, 5²=25.

#### `import matplotlib.pyplot as plt`

`matplotlib` is the most popular Python plotting library. `pyplot` is its top-level interface, traditionally imported as **`plt`**. Install with `pip install matplotlib`.

#### Two parallel lists, then style

```python
input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
```

Matplotlib expects two parallel sequences: the x-values and y-values. `plt.style.use(...)` applies a built-in stylesheet — `'seaborn-v0_8'` mimics the Seaborn library's clean look (lighter background, soft grid lines).

You can list available styles with `print(plt.style.available)`.

#### `fig, ax = plt.subplots()` — figure and axes

This is **the** standard way to make a chart in modern matplotlib:

- A **`Figure`** is the whole window/canvas.
- An **`Axes`** is a single plot area inside the figure.
- `plt.subplots()` returns both — `fig` is the canvas, `ax` is the plot. Tuple unpacking lets you grab them in one line.

This pattern (called the **object-oriented API**) is preferred over the older `plt.plot(...)` / `plt.title(...)` "global state" style. It scales cleanly when you have multiple subplots later.

#### `ax.plot(x, y, linewidth=3)`

Draws a line from each `(x, y)` to the next. `linewidth=3` makes the line three pixels thick (default is 1.5).

#### Titles and labels

```python
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)
ax.tick_params(labelsize=14)
```

Self-explanatory but important: a chart without a title and labels is much harder to read.

#### `plt.show()`

Opens an interactive window (or, in Jupyter/Colab, displays inline). Without this call, your script computes the plot but you never see it.

### Methods / Concepts used

- **matplotlib pyplot** import.
- **Figure/Axes** object-oriented API.
- **`ax.plot()`** for line charts.
- **Stylesheets** with `plt.style.use(...)`.
- Title, axis labels, tick label sizes.

---

## Раздел 2: Русский перевод

### Код

```python
import matplotlib.pyplot as plt

input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(input_values, squares, linewidth=3)

ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

ax.tick_params(labelsize=14)

plt.show()
```

### Объяснение

Это **первый график matplotlib** в книге — простая линия квадратов 1²=1, 2²=4, …, 5²=25.

#### `import matplotlib.pyplot as plt`

`matplotlib` — самая популярная библиотека построения графиков в Python. `pyplot` — её верхнеуровневый интерфейс, традиционно импортируется как **`plt`**. Установка: `pip install matplotlib`.

#### Два параллельных списка, затем стиль

```python
input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
```

Matplotlib ждёт две параллельные последовательности: x и y. `plt.style.use(...)` применяет встроенную тему — `'seaborn-v0_8'` имитирует чистый стиль библиотеки Seaborn (светлый фон, мягкие линии сетки).

Список доступных стилей: `print(plt.style.available)`.

#### `fig, ax = plt.subplots()` — фигура и оси

**Стандартный** способ создать график в современном matplotlib:

- **`Figure`** — весь холст / окно.
- **`Axes`** — одна область графика внутри фигуры.
- `plt.subplots()` возвращает оба — `fig` это холст, `ax` это сам график. Распаковка кортежа берёт их одной строкой.

Этот паттерн (**объектно-ориентированный API**) предпочтительнее старого «глобального» стиля `plt.plot(...)` / `plt.title(...)`. Он чисто масштабируется, когда позже понадобятся несколько графиков.

#### `ax.plot(x, y, linewidth=3)`

Рисует линию через все `(x, y)`. `linewidth=3` делает линию толщиной 3 пикселя (по умолчанию 1.5).

#### Заголовки и подписи

```python
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)
ax.tick_params(labelsize=14)
```

Очевидно, но важно: график без заголовка и подписей читать гораздо сложнее.

#### `plt.show()`

Открывает интерактивное окно (или показывает встроенно в Jupyter/Colab). Без этого вызова скрипт построит график, но вы его не увидите.

### Использованные методы / концепции

- Импорт **matplotlib pyplot**.
- ОО-API **Figure/Axes**.
- **`ax.plot()`** — линейный график.
- **Стили** через `plt.style.use(...)`.
- Заголовок, подписи осей, размер тиков.
