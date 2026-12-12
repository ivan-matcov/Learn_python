# scatter_squares_5_colormap.py

## Section 1: English explanation

### Code

```python
import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)

ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

ax.tick_params(labelsize=14)

ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style='plain')

plt.show()
```

### Explanation

Final step of the book's `scatter_squares` series — identical to the chapter's `scatter_squares.py`. Demonstrates a scatter plot of 1,000 squares with a `Blues` colormap (`c=y_values, cmap=plt.cm.Blues`), explicit axis ranges, and `ticklabel_format(style='plain')` to disable scientific notation.

For a detailed walkthrough see the main `scatter_squares.md`.

### Methods / Concepts used

- Same as `scatter_squares.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `scatter_squares` — идентичен `scatter_squares.py` главы. Демонстрирует точечный график 1000 квадратов с колорамапой `Blues` (`c=y_values, cmap=plt.cm.Blues`), явные диапазоны осей и `ticklabel_format(style='plain')` для отключения научной нотации.

Подробное объяснение — см. основной `scatter_squares.md`.

### Использованные методы / концепции

- То же, что в `scatter_squares.md`.
