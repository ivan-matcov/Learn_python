# mpl_squares_3_style_seaborn.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(input_values, squares, linewidth=3)

ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

ax.tick_params(labelsize=14)

plt.show()
```

### Explanation

Final step of the book's `mpl_squares` series — identical to the chapter's `mpl_squares.py`. Demonstrates a basic line plot with the `'seaborn-v0_8'` stylesheet, the figure/axes object-oriented API, title, axis labels, and tick label sizing.

For a detailed walkthrough see the main `mpl_squares.md`.

### Methods / Concepts used

- Same as `mpl_squares.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `mpl_squares` — идентичен `mpl_squares.py` главы. Демонстрирует базовый линейный график со стилем `'seaborn-v0_8'`, ОО-API figure/axes, заголовок, подписи осей и размер тиков.

Подробное объяснение — см. основной `mpl_squares.md`.

### Использованные методы / концепции

- То же, что в `mpl_squares.md`.
