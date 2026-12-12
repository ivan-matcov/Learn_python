# death_valley_highs_lows.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt


path = Path('weather_data/death_valley_2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Extract dates, and high and low temperatures.
dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    try:
        high = int(row[3])
        low = int(row[4])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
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
title = "Daily High and Low Temperatures, 2021\nDeath Valley, CA"
ax.set_title(title, fontsize=20)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

The same plot as `sitka_highs_lows.py`, but for **Death Valley, CA**. The story here is **handling missing data** — a real-world problem with all real datasets.

#### What's different about Death Valley data?

The CSV for Death Valley has different column indices (highs at index `3`, not `4`) AND occasionally has empty cells where temperature data is missing. Calling `int('')` on an empty string raises **`ValueError`**, which would crash the program.

#### `try`/`except`/`else` to the rescue

```python
try:
    high = int(row[3])
    low = int(row[4])
except ValueError:
    print(f"Missing data for {current_date}")
else:
    dates.append(current_date)
    highs.append(high)
    lows.append(low)
```

This block handles every row in one of two ways:

| Outcome | Behavior |
|---|---|
| Both `int()` calls succeed | `else` runs — data is appended to all three lists. |
| Either `int()` raises `ValueError` | `except` prints a friendly note; the date is **skipped entirely** — not appended anywhere. |

The `else` clause is critical here. By keeping the appends out of `try`, we ensure that **`dates`, `highs`, and `lows` always have the same length** — they'll never desynchronize.

If we'd put the appends inside `try` (after the `int` calls), a partial row could append a `dates` entry but fail before adding to `highs`/`lows`, breaking the parallel-list invariant.

#### Multi-line title

```python
title = "Daily High and Low Temperatures, 2021\nDeath Valley, CA"
ax.set_title(title, fontsize=20)
```

`\n` inside the title string puts the location on a second line — handy when you have a long title and don't want to shrink the font further.

#### Real-world data is messy

This program demonstrates a vital principle: **never trust a dataset to be complete or correctly formatted**. Even a published, official dataset can have gaps, weird formats, encoding glitches, etc. Defensive coding (`try`/`except`) and explicit logging (`print` of skipped rows) are non-negotiable for production data work.

### Methods / Concepts used

- **`try`/`except`/`else`** to skip bad rows while keeping parallel lists in sync.
- **`ValueError`** when `int()` fails on an empty string.
- **`\n`** for multi-line titles.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Тот же график, что в `sitka_highs_lows.py`, но для **Долины Смерти (Death Valley, CA)**. История этого файла — **обработка пропущенных данных**, реальная проблема всех настоящих датасетов.

#### Чем отличаются данные Death Valley?

CSV Долины Смерти имеет другие индексы колонок (максимумы на индексе `3`, а не `4`) И иногда пустые ячейки там, где нет температурных данных. Вызов `int('')` на пустой строке выбрасывает **`ValueError`**, который уронит программу.

#### `try`/`except`/`else` спасает положение

```python
try:
    high = int(row[3])
    low = int(row[4])
except ValueError:
    print(f"Missing data for {current_date}")
else:
    dates.append(current_date)
    highs.append(high)
    lows.append(low)
```

Этот блок обрабатывает каждую строку одним из двух способов:

| Исход | Поведение |
|---|---|
| Оба `int()` отработали | `else` — данные добавляются в три списка. |
| Любой `int()` бросил `ValueError` | `except` печатает заметку; дата **полностью пропускается** — никуда не добавляется. |

Ветка `else` здесь критична. Держа `append` вне `try`, мы гарантируем, что **`dates`, `highs`, `lows` всегда одной длины** — они никогда не рассинхронизируются.

Если бы мы положили `append` внутрь `try` (после `int`), частично прошедшая строка могла бы добавить элемент в `dates`, но упасть до добавления в `highs`/`lows`, нарушив инвариант параллельных списков.

#### Многострочный заголовок

```python
title = "Daily High and Low Temperatures, 2021\nDeath Valley, CA"
ax.set_title(title, fontsize=20)
```

`\n` внутри строки заголовка переносит локацию на вторую строку — удобно, когда заголовок длинный и не хочется уменьшать шрифт.

#### Реальные данные грязные

Эта программа демонстрирует жизненно важный принцип: **никогда не доверяйте, что датасет полон и правильно отформатирован**. Даже опубликованный, официальный датасет может иметь пропуски, странные форматы, проблемы с кодировкой и т.п. Защитное программирование (`try`/`except`) и явное логирование (`print` о пропущенных строках) — обязательны в продакшене.

### Использованные методы / концепции

- **`try`/`except`/`else`** для пропуска плохих строк с сохранением синхронности параллельных списков.
- **`ValueError`** при `int()` на пустой строке.
- **`\n`** в многострочных заголовках.
