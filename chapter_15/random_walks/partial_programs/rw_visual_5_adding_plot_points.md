# rw_visual_5_adding_plot_points.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

from random_walk import RandomWalk

while True:
    rw = RandomWalk(50_000)
    rw.fill_walk()

    plt.style.use('classic')
    fig, ax = plt.subplots()
    point_numbers = range(rw.num_points)
    ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues,
       edgecolors='none', s=1)
    ax.set_aspect('equal')

    ax.scatter(0, 0, c='green', edgecolors='none', s=100)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none',
        s=100)

    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    
    plt.show()

    keep_running = input("Make another walk? (y/n): ")
    if keep_running == 'n':
        break
```

### Explanation

Final step of the book's `rw_visual` series — identical to the chapter's `random_walks/rw_visual.py`. A `while True:` loop creates 50,000-point random walks and plots them with a temporal color gradient, equal aspect ratio, highlighted start/end points, and hidden axes.

For a detailed walkthrough see the main `rw_visual.md`.

### Methods / Concepts used

- Same as `rw_visual.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `rw_visual` — идентичен `random_walks/rw_visual.py` главы. Цикл `while True:` создаёт блуждания по 50 000 точек и рисует их с временным цветовым градиентом, равными пропорциями, выделенными старт/финиш и скрытыми осями.

Подробное объяснение — см. основной `rw_visual.md`.

### Использованные методы / концепции

- То же, что в `rw_visual.md`.
