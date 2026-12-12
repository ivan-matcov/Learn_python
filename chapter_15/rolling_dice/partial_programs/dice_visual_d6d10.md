# dice_visual_d6d10.py (partial_programs)

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


die_1 = Die()
die_2 = Die(10)

results = []
for roll_num in range(50_000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

frequencies = []
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2, max_result+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

title = "Results of Rolling a D6 and a D10 50,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)

fig.update_layout(xaxis_dtick=1)
              
fig.show()
```

### Explanation

Identical to the chapter's `rolling_dice/dice_visual_d6d10.py`. Rolls a D6 + D10 50,000 times and shows the resulting trapezoidal distribution.

For a detailed walkthrough see the main `dice_visual_d6d10.md`.

### Methods / Concepts used

- Same as `dice_visual_d6d10.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Идентичен `rolling_dice/dice_visual_d6d10.py` главы. Бросает D6 + D10 50 000 раз и показывает получающееся трапециевидное распределение.

Подробное объяснение — см. основной `dice_visual_d6d10.md`.

### Использованные методы / концепции

- То же, что в `dice_visual_d6d10.md`.
