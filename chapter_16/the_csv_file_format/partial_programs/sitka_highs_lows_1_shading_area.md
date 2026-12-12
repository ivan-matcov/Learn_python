# sitka_highs_lows_1_shading_area.py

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

dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[4])
    low = int(row[5])
    dates.append(current_date)
    highs.append(high)
    lows.append(low)

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

ax.set_title("Daily High and Low Temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

Final step of the book's `sitka_highs_lows` series — identical to the chapter's `the_csv_file_format/sitka_highs_lows.py`. Plots highs and lows as two separate red/blue lines with `alpha=0.5` transparency and a translucent shaded band between them via `ax.fill_between`.

For a detailed walkthrough see the main `sitka_highs_lows.md`.

### Methods / Concepts used

- Same as `sitka_highs_lows.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `sitka_highs_lows` — идентичен `the_csv_file_format/sitka_highs_lows.py` главы. Строит максимумы и минимумы как две красно-синие линии с `alpha=0.5` и полупрозрачную закраску между ними через `ax.fill_between`.

Подробное объяснение — см. основной `sitka_highs_lows.md`.

### Использованные методы / концепции

- То же, что в `sitka_highs_lows.md`.
