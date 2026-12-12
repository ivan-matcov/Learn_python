# eq_explore_data_3_extract_location_data.py

## Section 1: English explanation

### Code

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

### Explanation

Final step of the book's `eq_explore_data` series — identical to the chapter's `mapping_global_datasets/eq_explore_data.py`. Loads a GeoJSON file of one day of earthquakes, extracts magnitude/longitude/latitude into three parallel lists, and prints samples for sanity checking.

For a detailed walkthrough see the main `eq_explore_data.md`.

### Methods / Concepts used

- Same as `eq_explore_data.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `eq_explore_data` — идентичен `mapping_global_datasets/eq_explore_data.py` главы. Загружает GeoJSON одного дня землетрясений, извлекает магнитуду/долготу/широту в три параллельных списка и печатает выборки для проверки.

Подробное объяснение — см. основной `eq_explore_data.md`.

### Использованные методы / концепции

- То же, что в `eq_explore_data.md`.
