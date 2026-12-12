# dice_visual_1_further_customizations.py

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


die_1 = Die()
die_2 = Die()

results = []
for roll_num in range(1000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

frequencies = []
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2, max_result+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

title = "Results of Rolling Two D6 Dice 1,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)

fig.update_layout(xaxis_dtick=1)
              
fig.show()
```

### Explanation

Final step of the book's `dice_visual` series — identical to the chapter's `rolling_dice/dice_visual.py`. Rolls two D6 dice 1,000 times, sums the rolls, and shows the resulting (triangular) distribution with `xaxis_dtick=1` to label every sum.

For a detailed walkthrough see the main `dice_visual.md`.

### Methods / Concepts used

- Same as `dice_visual.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `dice_visual` — идентичен `rolling_dice/dice_visual.py` главы. Бросает два D6 1000 раз, суммирует результаты и показывает (треугольное) распределение с `xaxis_dtick=1` для подписи каждой суммы.

Подробное объяснение — см. основной `dice_visual.md`.

### Использованные методы / концепции

- То же, что в `dice_visual.md`.
