# die_visual_3_customizing_plot.py

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


die = Die()

results = []
for roll_num in range(1000):
    result = die.roll()
    results.append(result)

frequencies = []
poss_results = range(1, die.num_sides+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

title = "Results of Rolling One D6 1,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)
fig.show()
```

### Explanation

Final step of the book's `die_visual` series — identical to the chapter's `rolling_dice/die_visual.py`. Rolls a D6 1,000 times and visualizes the frequency distribution with a Plotly Express bar chart.

For a detailed walkthrough see the main `die_visual.md`.

### Methods / Concepts used

- Same as `die_visual.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `die_visual` — идентичен `rolling_dice/die_visual.py` главы. Бросает D6 1000 раз и визуализирует частотное распределение через столбчатую диаграмму Plotly Express.

Подробное объяснение — см. основной `die_visual.md`.

### Использованные методы / концепции

- То же, что в `die_visual.md`.
