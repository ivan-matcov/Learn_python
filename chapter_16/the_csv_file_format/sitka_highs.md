# sitka_highs.py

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

# Extract dates and high temperatures.
dates, highs = [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[4])
    dates.append(current_date)
    highs.append(high)

# Plot the high temperatures.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red')

# Format plot.
ax.set_title("Daily High Temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
```

### Explanation

This is the **first real-world data project** in the book: read a CSV (Comma-Separated Values) file of daily Sitka, Alaska weather and plot the daily high temperatures for 2021.

#### What is CSV?

CSV is a simple plain-text format: one row per line, columns separated by commas. The first row is usually a header naming the columns. It's the lingua franca of data exchange — every spreadsheet, database, and analytics tool can read and write it.

#### `import csv` — Python's built-in CSV module

```python
import csv
...
reader = csv.reader(lines)
header_row = next(reader)
```

`csv.reader(iterable)` accepts any iterable of strings (here, lines of the file) and returns a reader that yields **lists** — one per row, with each comma-separated cell as an element.

`next(reader)` pulls **one** row out — the header. After this call, the next `for row in reader:` loop starts at row 2 (the actual data). This is the idiomatic "skip the header" technique.

#### `from datetime import datetime` and `strptime`

```python
current_date = datetime.strptime(row[2], '%Y-%m-%d')
```

CSV cells are always **strings** — even dates and numbers. To plot dates, we must parse them into Python's `datetime` objects.

**`datetime.strptime(string, format)`** parses a string using a format spec ("string parse time"):

| Code | Meaning |
|---|---|
| `%Y` | 4-digit year (`2021`) |
| `%m` | 2-digit month (`01`–`12`) |
| `%d` | 2-digit day (`01`–`31`) |
| `%H`, `%M`, `%S` | hours, minutes, seconds |

So `'%Y-%m-%d'` matches strings like `'2021-07-01'`.

#### Two parallel lists

```python
dates, highs = [], []
for row in reader:
    ...
    dates.append(current_date)
    highs.append(high)
```

A common pattern: build two parallel lists where index `i` of one corresponds to index `i` of the other. Matplotlib needs them this way for plotting.

`int(row[4])` parses the high-temperature cell — column index `4` in this CSV.

#### `fig.autofmt_xdate()`

When the x-axis is dates, labels can overlap if the figure is narrow. **`fig.autofmt_xdate()`** rotates the date labels diagonally so they fit. A small but very useful one-liner.

#### Plot styling

- `color='red'` — high temperatures look right in red.
- `set_title`, `set_ylabel`, `tick_params(labelsize=16)` — the same plot-decoration vocabulary from chapter 15.
- `set_xlabel('')` — suppress the x-axis label since the dates are self-explanatory.

### Methods / Concepts used

- **`csv.reader`** + **`next(reader)`** to skip the header.
- **`datetime.strptime(s, format)`** for date parsing.
- **Parallel lists** for plot data.
- **`fig.autofmt_xdate()`** for diagonal date labels.

---

## Раздел 2: Русский перевод

### Код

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

### Объяснение

Это **первый проект с реальными данными** в книге: читаем CSV-файл (Comma-Separated Values) с погодой Ситки (Аляска) и строим график максимальных дневных температур за 2021 год.

#### Что такое CSV

CSV — простой текстовый формат: одна строка на запись, ячейки разделены запятыми. Первая строка обычно — заголовок с именами колонок. Это «лингва франка» обмена данными — все таблицы, БД и инструменты аналитики его понимают.

#### `import csv` — встроенный модуль CSV

```python
import csv
...
reader = csv.reader(lines)
header_row = next(reader)
```

`csv.reader(iterable)` принимает любой итерируемый объект строк (здесь — строки файла) и возвращает reader, выдающий **списки** — по одному на строку, с каждой ячейкой в виде элемента.

`next(reader)` забирает **одну** строку — заголовок. После этого цикл `for row in reader:` начинается со 2-й строки (фактических данных). Идиоматичный приём «пропустить заголовок».

#### `from datetime import datetime` и `strptime`

```python
current_date = datetime.strptime(row[2], '%Y-%m-%d')
```

В CSV-ячейках всегда **строки** — даже даты и числа. Чтобы строить графики по датам, надо распарсить их в объекты `datetime` Python.

**`datetime.strptime(строка, формат)`** парсит строку по формату ("string parse time"):

| Код | Значение |
|---|---|
| `%Y` | 4-значный год (`2021`) |
| `%m` | 2-значный месяц (`01`–`12`) |
| `%d` | 2-значный день (`01`–`31`) |
| `%H`, `%M`, `%S` | часы, минуты, секунды |

Так что `'%Y-%m-%d'` подходит к строкам вроде `'2021-07-01'`.

#### Два параллельных списка

```python
dates, highs = [], []
for row in reader:
    ...
    dates.append(current_date)
    highs.append(high)
```

Распространённый паттерн: строим два параллельных списка, где индекс `i` одного соответствует индексу `i` другого. Matplotlib хочет данные именно так.

`int(row[4])` парсит ячейку с максимальной температурой — индекс колонки `4` в этом CSV.

#### `fig.autofmt_xdate()`

Когда по оси X идут даты, подписи могут наезжать друг на друга при узкой фигуре. **`fig.autofmt_xdate()`** разворачивает подписи дат по диагонали, чтобы они помещались. Маленькая, но очень полезная строка.

#### Оформление графика

- `color='red'` — высокие температуры выглядят естественно в красном.
- `set_title`, `set_ylabel`, `tick_params(labelsize=16)` — тот же словарь оформления, что в главе 15.
- `set_xlabel('')` — убираем подпись оси X, поскольку даты говорят сами за себя.

### Использованные методы / концепции

- **`csv.reader`** + **`next(reader)`** — пропустить заголовок.
- **`datetime.strptime(s, формат)`** — парсинг дат.
- **Параллельные списки** для данных графика.
- **`fig.autofmt_xdate()`** — диагональные подписи дат.
