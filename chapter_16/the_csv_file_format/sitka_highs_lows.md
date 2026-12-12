# sitka_highs_lows.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt


path = Path('weather_data/sitka_weather_2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Extract dates, and high and low temperatures.
dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[4])
    low = int(row[5])
    dates.append(current_date)
    highs.append(high)
    lows.append(low)

# Plot the high and low temperatures.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

# Format plot.
ax.set_title("Daily High and Low Temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

Builds on `sitka_highs.py` by adding a **second line** for daily lows and **shading** the band between highs and lows.

#### Three parallel lists

```python
dates, highs, lows = [], [], []
```

A natural extension to three lists: dates, highs (column 4), lows (column 5). Same pattern as before — append each row's value to the matching list.

#### Two `ax.plot(...)` calls

```python
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
```

Calling `ax.plot` multiple times **layers** lines on the same axes. Each line gets its own color. The new `alpha=0.5` parameter sets transparency:

- `alpha=1.0` (default) — fully opaque.
- `alpha=0.0` — invisible.
- `alpha=0.5` — half transparent. Useful when colors might overlap; the underlying gridlines and other lines remain visible.

#### `ax.fill_between(x, y1, y2, ...)` — the shaded band

```python
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)
```

`fill_between` paints the region between two y-curves at each x. So at every date, it shades from `lows[i]` up to `highs[i]`. The result is a colored "envelope" showing the **temperature range** for each day at a glance.

The very low `alpha=0.1` makes the shade subtle — it doesn't overpower the line plots.

This trio (`plot` + `plot` + `fill_between`) is a classic recipe for any "high/low/median" or "min/max/mean" visualization.

### Methods / Concepts used

- **Multiple `ax.plot()` calls** to overlay lines.
- **`alpha=`** for transparency.
- **`ax.fill_between(x, y1, y2)`** for shaded band between two curves.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Развитие `sitka_highs.py` — добавляем **вторую линию** для минимумов и **закраску** полосы между максимумами и минимумами.

#### Три параллельных списка

```python
dates, highs, lows = [], [], []
```

Естественное расширение до трёх списков: даты, максимумы (колонка 4), минимумы (колонка 5). Тот же паттерн — добавляем значения каждой строки в соответствующий список.

#### Два вызова `ax.plot(...)`

```python
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
```

Многократный вызов `ax.plot` **накладывает** линии на одной системе координат. Каждая линия — свой цвет. Новый параметр `alpha=0.5` задаёт прозрачность:

- `alpha=1.0` (по умолчанию) — полностью непрозрачно.
- `alpha=0.0` — невидимо.
- `alpha=0.5` — полупрозрачно. Полезно, когда цвета могут перекрываться; сетка и другие линии остаются видны.

#### `ax.fill_between(x, y1, y2, ...)` — закрашенная полоса

```python
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)
```

`fill_between` закрашивает область между двумя y-кривыми на каждом x. То есть в каждой дате — закраска от `lows[i]` до `highs[i]`. Получается цветная «огибающая», показывающая **температурный диапазон** дня одним взглядом.

Очень малое `alpha=0.1` делает заливку ненавязчивой — она не перекрывает линии.

Эта тройка (`plot` + `plot` + `fill_between`) — классический рецепт для любых «high/low/median» или «min/max/mean» визуализаций.

### Использованные методы / концепции

- **Несколько `ax.plot()`** для наложения линий.
- **`alpha=`** для прозрачности.
- **`ax.fill_between(x, y1, y2)`** — закраска между двумя кривыми.
