# dice_visual_d6d10.py

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


# Create a D6 and a D10.
die_1 = Die()
die_2 = Die(10)

# Make some rolls, and store results in a list.
results = []
for roll_num in range(50_000):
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
title = "Results of Rolling a D6 and a D10 50,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)

fig.update_layout(xaxis_dtick=1)
              
fig.show()
```

### Explanation

A variant of `dice_visual.py` showing what happens with **two different-sized dice**: one D6 and one D10. Rolled **50,000** times for a smoother histogram.

#### A D6 and a D10

```python
die_1 = Die()       # D6 (default)
die_2 = Die(10)     # D10
```

`Die(10)` uses the optional `num_sides` parameter to make a 10-sided die (faces 1–10). The same class works for both — that's why we made `Die` parameterized.

#### Sum range: 2 to 16

`die_1.num_sides + die_2.num_sides == 6 + 10 == 16`. The minimum sum is `1+1 = 2`, the maximum `6+10 = 16`. So `poss_results = range(2, 17)`.

#### A flat top

The shape of this distribution is interesting. From `2` to `7` it rises (more combinations as the sum grows), then it **plateaus from 7 to 11** (the D6 has only 6 faces, so the number of combinations stops growing past sum 7), then it falls from 11 to 16.

Try running the program — you'll see the trapezoid shape clearly.

This contrasts with the perfect triangle from two equal dice (the previous program). Mixing dice of different sizes creates qualitatively different distributions.

#### Why 50,000 rolls?

More data → smoother histogram. With 1,000 rolls, the random noise can hide the trapezoid shape; 50,000 rolls makes the structure obvious.

The code is fast — `randint` and `list.append` are both O(1), so 50,000 iterations finish in well under a second on modern hardware.

### Methods / Concepts used

- **`Die(10)`** — using the parameterized class for variety.
- **Mixed-die distribution** — trapezoid instead of triangle.
- **Larger sample size** for smoother histograms.

---

## Раздел 2: Русский перевод

### Код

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

### Объяснение

Вариант `dice_visual.py`, показывающий, что выходит при **двух разных кубиках**: D6 и D10. Бросаем **50 000** раз ради более гладкой гистограммы.

#### D6 и D10

```python
die_1 = Die()       # D6 (по умолчанию)
die_2 = Die(10)     # D10
```

`Die(10)` использует необязательный параметр `num_sides`, чтобы сделать 10-гранник (грани 1–10). Один и тот же класс подходит для обоих — ради этого `Die` и параметризован.

#### Диапазон суммы: 2..16

`die_1.num_sides + die_2.num_sides == 6 + 10 == 16`. Минимум `1+1 = 2`, максимум `6+10 = 16`. То есть `poss_results = range(2, 17)`.

#### Плоская «крыша»

Форма распределения интересна. От `2` до `7` — рост (больше комбинаций при росте суммы), затем **плато с 7 до 11** (у D6 всего 6 граней — число комбинаций перестаёт расти после суммы 7), потом падение от 11 до 16.

Запустите программу — увидите трапециевидную форму.

Это контраст с идеальным треугольником двух одинаковых кубиков (предыдущая программа). Смешение кубиков разного размера даёт качественно иные распределения.

#### Почему 50 000 бросков?

Больше данных → более гладкая гистограмма. На 1000 бросков шум скрывает форму трапеции; на 50 000 структура очевидна.

Код быстрый — `randint` и `list.append` оба O(1), так что 50 000 итераций отрабатывают сильно меньше чем за секунду на современном железе.

### Использованные методы / концепции

- **`Die(10)`** — параметризованный класс для разнообразия.
- **Распределение смешанных кубиков** — трапеция вместо треугольника.
- **Больший размер выборки** для гладких гистограмм.
