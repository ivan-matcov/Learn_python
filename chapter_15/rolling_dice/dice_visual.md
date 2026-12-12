# dice_visual.py

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


# Create two D6 dice.
die_1 = Die()
die_2 = Die()

# Make some rolls, and store results in a list.
results = []
for roll_num in range(1000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

# Analyze the results.
frequencies = []
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2, max_result+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
title = "Results of Rolling Two D6 Dice 1,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)

# Further customize chart.
fig.update_layout(xaxis_dtick=1)
              
fig.show()
```

### Explanation

Builds on `die_visual.py` by rolling **two dice** and summing the results. The interesting story is the **shape of the distribution**.

#### Two dice, one sum

```python
result = die_1.roll() + die_2.roll()
```

The sum of two 6-sided dice ranges from `1+1 = 2` to `6+6 = 12`. So:

```python
max_result = die_1.num_sides + die_2.num_sides   # 12
poss_results = range(2, max_result+1)            # 2..12
```

#### The bell curve

If you ran this, you'd see something close to a triangle peaking at **7** — because `7 = 1+6 = 2+5 = 3+4 = 4+3 = 5+2 = 6+1` (six combinations), while `2 = 1+1` and `12 = 6+6` each have only one combination. The probability mass concentrates in the middle.

This is a **simple introduction to the central limit theorem**: sums of random variables tend toward bell-shaped distributions.

#### `fig.update_layout(xaxis_dtick=1)`

By default, Plotly may show only some x-axis tick labels (every 2 units, say). `xaxis_dtick=1` forces a tick every 1 unit — i.e. every possible sum (2, 3, 4, …, 12) gets its own labeled tick.

This is especially helpful for discrete data where every value matters.

### Methods / Concepts used

- **Two `Die` instances** — composition of objects.
- **Sum of dice** producing a triangular (bell-like) distribution.
- **`fig.update_layout(...)`** for fine-grained Plotly customization.
- **`xaxis_dtick=1`** to force per-unit ticks.

---

## Раздел 2: Русский перевод

### Код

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

### Объяснение

Развитие `die_visual.py`: бросаем **два кубика** и суммируем результаты. Интересная история здесь — **форма распределения**.

#### Два кубика, одна сумма

```python
result = die_1.roll() + die_2.roll()
```

Сумма двух 6-гранников лежит в диапазоне от `1+1 = 2` до `6+6 = 12`. То есть:

```python
max_result = die_1.num_sides + die_2.num_sides   # 12
poss_results = range(2, max_result+1)            # 2..12
```

#### Колоколообразная кривая

Если запустить, увидите фигуру, похожую на треугольник с пиком на **7** — потому что `7 = 1+6 = 2+5 = 3+4 = 4+3 = 5+2 = 6+1` (шесть комбинаций), а `2 = 1+1` и `12 = 6+6` имеют по одной. Вероятностная масса концентрируется посередине.

Это **простое знакомство с центральной предельной теоремой**: суммы случайных величин стремятся к колоколообразным распределениям.

#### `fig.update_layout(xaxis_dtick=1)`

По умолчанию Plotly может показать только часть подписей оси X (например, через 2 единицы). `xaxis_dtick=1` форсирует тик каждую единицу — каждая возможная сумма (2, 3, 4, …, 12) получает свою подпись.

Особенно полезно для дискретных данных, где важно каждое значение.

### Использованные методы / концепции

- **Два экземпляра `Die`** — композиция объектов.
- **Сумма кубиков**, дающая треугольное (колоколо-подобное) распределение.
- **`fig.update_layout(...)`** для тонкой настройки Plotly.
- **`xaxis_dtick=1`** для тиков по каждому значению.
