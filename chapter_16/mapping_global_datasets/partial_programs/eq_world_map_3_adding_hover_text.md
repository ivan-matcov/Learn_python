# eq_world_map_3_adding_hover_text.py

## Section 1: English explanation

### Code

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

### Explanation

Final step of the book's `eq_world_map` series — identical to the chapter's `mapping_global_datasets/eq_world_map.py`. Plots 30 days of global earthquakes on an interactive `scatter_geo` map with marker size and color encoding magnitude, the `'natural earth'` projection, and pre-formatted hover labels.

For a detailed walkthrough see the main `eq_world_map.md`.

### Methods / Concepts used

- Same as `eq_world_map.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `eq_world_map` — идентичен `mapping_global_datasets/eq_world_map.py` главы. Рисует 30 дней мировых землетрясений на интерактивной карте `scatter_geo`: размер и цвет — магнитуда, проекция `'natural earth'`, заранее сформированные подсказки.

Подробное объяснение — см. основной `eq_world_map.md`.

### Использованные методы / концепции

- То же, что в `eq_world_map.md`.
