# death_valley_highs_lows_2_with_try_catch.py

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

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

title = "Daily High and Low Temperatures, 2021\nDeath Valley, CA"
ax.set_title(title, fontsize=20)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

Final step of the book's `death_valley_highs_lows` series — identical to the chapter's `the_csv_file_format/death_valley_highs_lows.py`. Adds `try`/`except`/`else` around `int()` parsing so missing-data rows are printed and skipped — keeping the parallel `dates`/`highs`/`lows` lists in sync.

For a detailed walkthrough see the main `death_valley_highs_lows.md`.

### Methods / Concepts used

- Same as `death_valley_highs_lows.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `death_valley_highs_lows` — идентичен `the_csv_file_format/death_valley_highs_lows.py` главы. Добавляет `try`/`except`/`else` вокруг `int()`, чтобы строки с пропусками печатались и пропускались — синхронность `dates`/`highs`/`lows` сохраняется.

Подробное объяснение — см. основной `death_valley_highs_lows.md`.

### Использованные методы / концепции

- То же, что в `death_valley_highs_lows.md`.
