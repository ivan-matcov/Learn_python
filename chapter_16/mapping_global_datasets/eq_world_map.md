# eq_world_map.py

## Section 1: English explanation

### Code

```python
from pathlib import Path
import json

import plotly.express as px


# Read data as a string and convert to a Python object.
path = Path('eq_data/eq_data_30_day_m1.geojson')
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)

# Examine all earthquakes in the dataset.
all_eq_dicts = all_eq_data['features']

mags, lons, lats, eq_titles = [], [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    eq_title = eq_dict['properties']['title']
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)
    eq_titles.append(eq_title)

title = 'Global Earthquakes'
fig = px.scatter_geo(lat=lats, lon=lons, size=mags, title=title,
        color=mags,
        color_continuous_scale='Viridis',
        labels={'color':'Magnitude'},
        projection='natural earth',
        hover_name=eq_titles,
    )
fig.show()
```

### Explanation

The grand finale of chapter 16: a **interactive world map** showing 30 days of magnitude-1+ earthquakes, courtesy of Plotly Express's geographic plotting.

#### Bigger dataset, one extra field

```python
path = Path('eq_data/eq_data_30_day_m1.geojson')
```

This time the dataset is **30 days** of earthquakes (vs. 1 day in `eq_explore_data.py`). The four parallel lists now also include **`eq_titles`** — pre-formatted human-readable strings like `"M 4.5 - 12km W of Eureka, CA"` from `properties.title`. We'll show these on hover.

#### `px.scatter_geo` — geographic scatter plot

This is the magic call. Plotly Express has a whole family of `scatter_*` functions; `scatter_geo` plots points on a world map.

| Argument | Meaning |
|---|---|
| `lat=lats, lon=lons` | The coordinates of each point. |
| `size=mags` | Marker **size** scales with magnitude — bigger quakes look bigger on the map. |
| `color=mags` | Marker **color** also scales with magnitude. |
| `color_continuous_scale='Viridis'` | The colormap. `'Viridis'` is a perceptually uniform gradient (yellow → green → blue → purple), excellent for scientific data. |
| `labels={'color': 'Magnitude'}` | Renames the colorbar legend from `color` to `Magnitude`. |
| `projection='natural earth'` | Map projection. `'natural earth'` looks balanced for global views. Other options: `'orthographic'` (3D globe), `'equirectangular'`, `'mercator'`, etc. |
| `hover_name=eq_titles` | The pre-formatted title is shown when the user hovers over a marker. |
| `title=title` | Chart title. |

#### Why this is impressive

With about 25 lines of Python and a freely available USGS dataset, you have an interactive globe with:
- One marker per earthquake.
- Size and color encoding magnitude (two variables on one mark).
- Hoverable details for every event.
- Pannable, zoomable, and exportable as HTML.

That's a workflow that, ten years ago, took specialized GIS software and weeks of work. The combination of Python's data libraries + JSON open data feeds + interactive plotting libraries has democratized this kind of analysis.

#### Try modifying

A few things you could tweak immediately:
- Change `'Viridis'` to `'Plasma'`, `'Inferno'`, `'Blues'`.
- Change `projection='natural earth'` to `'orthographic'` for a globe.
- Filter the data to only show magnitude ≥ 4 quakes by adding an `if mag >= 4:` guard.

### Methods / Concepts used

- **`px.scatter_geo`** for geographic scatter plots.
- **Encoding multiple variables** via `size=` and `color=`.
- **`color_continuous_scale`** with named colormaps.
- **Map projections** — `'natural earth'`, `'orthographic'`, etc.
- **`hover_name=`** for interactive details.

---

## Раздел 2: Русский перевод

### Код

```python
from pathlib import Path
import json

import plotly.express as px


path = Path('eq_data/eq_data_30_day_m1.geojson')
contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)

all_eq_dicts = all_eq_data['features']

mags, lons, lats, eq_titles = [], [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    eq_title = eq_dict['properties']['title']
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)
    eq_titles.append(eq_title)

title = 'Global Earthquakes'
fig = px.scatter_geo(lat=lats, lon=lons, size=mags, title=title,
        color=mags,
        color_continuous_scale='Viridis',
        labels={'color':'Magnitude'},
        projection='natural earth',
        hover_name=eq_titles,
    )
fig.show()
```

### Объяснение

Кульминация главы 16: **интерактивная карта мира** с 30 днями землетрясений магнитудой ≥1 от Plotly Express.

#### Больше данных, ещё одно поле

```python
path = Path('eq_data/eq_data_30_day_m1.geojson')
```

Теперь датасет — **30 дней** землетрясений (против 1 дня в `eq_explore_data.py`). К четырём параллельным спискам добавился **`eq_titles`** — заранее отформатированные читаемые строки вроде `"M 4.5 - 12km W of Eureka, CA"` из `properties.title`. Покажем их во всплывающей подсказке.

#### `px.scatter_geo` — географический scatter

Это волшебный вызов. У Plotly Express есть целое семейство `scatter_*`-функций; `scatter_geo` рисует точки на карте мира.

| Аргумент | Значение |
|---|---|
| `lat=lats, lon=lons` | Координаты каждой точки. |
| `size=mags` | **Размер** маркера зависит от магнитуды — большие землетрясения выглядят крупнее. |
| `color=mags` | **Цвет** маркера тоже зависит от магнитуды. |
| `color_continuous_scale='Viridis'` | Колорамапа. `'Viridis'` — перцептивно равномерный градиент (жёлтый → зелёный → синий → фиолетовый), отличный выбор для научных данных. |
| `labels={'color': 'Magnitude'}` | Переименовывает легенду colorbar с `color` на `Magnitude`. |
| `projection='natural earth'` | Картографическая проекция. `'natural earth'` сбалансирована для глобальных видов. Другие: `'orthographic'` (3D-глобус), `'equirectangular'`, `'mercator'` и т.д. |
| `hover_name=eq_titles` | Заранее сформированный заголовок показывается при наведении. |
| `title=title` | Заголовок графика. |

#### Почему это впечатляет

Примерно 25 строк Python + свободно доступный датасет USGS — и у вас интерактивный глобус с:
- Одним маркером на каждое землетрясение.
- Кодированием размера и цвета по магнитуде (две переменные на одну точку).
- Подсказками для каждого события.
- Панорамированием, масштабированием и экспортом в HTML.

Десять лет назад такой workflow требовал специализированного ГИС-софта и недель работы. Связка Python + открытые JSON-фиды + интерактивные библиотеки графиков демократизировала этот вид анализа.

#### Попробуйте поменять

Что можно подправить:
- Поменять `'Viridis'` на `'Plasma'`, `'Inferno'`, `'Blues'`.
- Поменять `projection='natural earth'` на `'orthographic'` ради 3D-глобуса.
- Отфильтровать только толчки с магнитудой ≥ 4 через `if mag >= 4:`.

### Использованные методы / концепции

- **`px.scatter_geo`** для географических scatter-графиков.
- **Кодирование нескольких переменных** через `size=` и `color=`.
- **`color_continuous_scale`** с именованными колорамапами.
- **Картографические проекции** — `'natural earth'`, `'orthographic'` и др.
- **`hover_name=`** для интерактивных подсказок.
