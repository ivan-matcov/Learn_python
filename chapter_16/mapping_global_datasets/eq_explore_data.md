# eq_explore_data.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json


# Read data as a string and convert to a Python object.
path = Path('eq_data/eq_data_1_day_m1.geojson')
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)

# Examine all earthquakes in the dataset.
all_eq_dicts = all_eq_data['features']

mags, lons, lats = [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)

print(mags[:10])
print(lons[:5])
print(lats[:5])
```

### Explanation

This program **explores** a real-world JSON dataset before plotting it. The data comes from the USGS — it's one day of worldwide earthquake activity in **GeoJSON** format.

#### What is GeoJSON?

GeoJSON is a JSON variant for geographic data. The standard structure:

```json
{
  "type": "FeatureCollection",
  "metadata": { ... },
  "features": [
    {
      "type": "Feature",
      "properties": { "mag": 1.2, "place": "...", "time": ..., ... },
      "geometry": { "type": "Point", "coordinates": [longitude, latitude, depth] },
      "id": "..."
    },
    ...
  ]
}
```

A `FeatureCollection` is the top-level dict. The interesting data is in **`features`**, a list of `Feature` dicts. Each feature has:
- `properties` — metadata (in our case, magnitude, location string, time, etc.).
- `geometry.coordinates` — `[longitude, latitude, depth]` (in that order — note longitude first!).

#### Loading the file

```python
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)
```

Same JSON loading as chapter 10 — read the whole file to a string, then parse with `json.loads`. Specifying `encoding='utf-8'` is best practice for portability.

#### Drilling into nested data

```python
all_eq_dicts = all_eq_data['features']
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
```

This is **dictionary chain access** — diving into nested keys until you reach the value you want. Long chains are normal when working with API/JSON data.

Note the convention here: **longitude first, latitude second**. GIS systems and GeoJSON follow this order (matching the math convention of `(x, y)`), even though humans usually say "latitude, longitude" in conversation. Get this backwards and your earthquakes appear in the wrong hemisphere.

#### Why "explore" first?

Before building a fancy plot, this script just `print`s the first few values:

```python
print(mags[:10])
print(lons[:5])
print(lats[:5])
```

This is the **explore-first principle**: when you start with unfamiliar data, just print bits of it. Confirm the structure, the value ranges, the format. Only after you understand the data do you build the visualization. The companion file `eq_world_map.py` then takes the same extraction logic and adds plotting.

### Methods / Concepts used

- **GeoJSON** structure: `features → properties` and `features → geometry.coordinates`.
- **Nested dict access** with chained `[...]`.
- **`json.loads`** to parse a JSON string.
- **Explore-first** workflow with `print(list[:N])` for sanity checks.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json


path = Path('eq_data/eq_data_1_day_m1.geojson')
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)

all_eq_dicts = all_eq_data['features']

mags, lons, lats = [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)

print(mags[:10])
print(lons[:5])
print(lats[:5])
```

### Объяснение

Эта программа **исследует** реальный JSON-датасет перед его отрисовкой. Данные — от USGS, это один день мировой сейсмической активности в формате **GeoJSON**.

#### Что такое GeoJSON

GeoJSON — это JSON-разновидность для гео-данных. Стандартная структура:

```json
{
  "type": "FeatureCollection",
  "metadata": { ... },
  "features": [
    {
      "type": "Feature",
      "properties": { "mag": 1.2, "place": "...", "time": ..., ... },
      "geometry": { "type": "Point", "coordinates": [longitude, latitude, depth] },
      "id": "..."
    },
    ...
  ]
}
```

`FeatureCollection` — словарь верхнего уровня. Интересное в **`features`** — списке словарей `Feature`. У каждого:
- `properties` — метаданные (у нас магнитуда, место, время и т.д.).
- `geometry.coordinates` — `[долгота, широта, глубина]` (именно в таком порядке — долгота первая!).

#### Загрузка файла

```python
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)
```

Та же загрузка JSON, что в главе 10 — читаем весь файл в строку, парсим `json.loads`. Указание `encoding='utf-8'` — хорошая практика переносимости.

#### Погружение во вложенные данные

```python
all_eq_dicts = all_eq_data['features']
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
```

Это **цепочечный доступ к словарю** — спуск по вложенным ключам до нужного значения. Длинные цепочки нормальны при работе с данными API/JSON.

Заметьте конвенцию: **долгота первая, широта вторая**. ГИС-системы и GeoJSON соблюдают этот порядок (соответствует математической паре `(x, y)`), хотя в речи мы обычно говорим «широта, долгота». Перепутаете — и землетрясения окажутся в другом полушарии.

#### Зачем «исследовать» сначала

До того как строить красивый график, скрипт просто `print`-ит первые значения:

```python
print(mags[:10])
print(lons[:5])
print(lats[:5])
```

Это **принцип «сначала исследуй»**: когда работаете с незнакомыми данными — печатайте куски. Подтвердите структуру, диапазоны значений, форматы. Только разобравшись — стройте визуализацию. Спутник-файл `eq_world_map.py` берёт ту же логику извлечения и добавляет график.

### Использованные методы / концепции

- Структура **GeoJSON**: `features → properties` и `features → geometry.coordinates`.
- **Вложенный доступ к словарю** через цепочку `[...]`.
- **`json.loads`** для парсинга строки JSON.
- Workflow **«сначала исследовать»** с `print(list[:N])`.
