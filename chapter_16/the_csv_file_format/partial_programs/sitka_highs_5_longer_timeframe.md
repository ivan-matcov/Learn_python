# sitka_highs_5_longer_timeframe.py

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

dates, highs = [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[4])
    dates.append(current_date)
    highs.append(high)

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red')

ax.set_title("Daily High Temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

Final step of the book's `sitka_highs` series — identical to the chapter's `the_csv_file_format/sitka_highs.py`. Reads a CSV of Sitka weather, parses the dates with `datetime.strptime`, and plots daily high temperatures.

For a detailed walkthrough see the main `sitka_highs.md`.

### Methods / Concepts used

- Same as `sitka_highs.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `sitka_highs` — идентичен `the_csv_file_format/sitka_highs.py` главы. Читает CSV с погодой Ситки, парсит даты через `datetime.strptime` и строит график максимальных дневных температур.

Подробное объяснение — см. основной `sitka_highs.md`.

### Использованные методы / концепции

- То же, что в `sitka_highs.md`.
