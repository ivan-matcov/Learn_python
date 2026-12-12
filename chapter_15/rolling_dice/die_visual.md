# die_visual.py

## Section 1: English explanation

### Code

```python
import plotly.express as px

from die import Die


# Create a D6.
die = Die()

# Make some rolls, and store results in a list.
results = []
for roll_num in range(1000):
    result = die.roll()
    results.append(result)

# Analyze the results.
frequencies = []
poss_results = range(1, die.num_sides+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
title = "Results of Rolling One D6 1,000 Times"
labels = {'x': 'Result', 'y': 'Frequency of Result'}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)
fig.show()
```

### Explanation

Roll a 6-sided die 1,000 times and visualize the frequency distribution as a **bar chart**, this time using **Plotly Express** (a different plotting library than matplotlib).

#### `import plotly.express as px`

**Plotly** is another popular plotting library. Unlike matplotlib (static images by default), Plotly produces **interactive HTML charts** — you can hover over a bar to see the exact value, zoom, pan, etc. The result opens in your web browser.

Install with `pip install plotly`. The `plotly.express` submodule (`px`) is the high-level interface — one function per chart type.

#### Three phases

This is a classic data-analysis structure: **collect → analyze → visualize**.

**1. Collect:**

```python
results = []
for roll_num in range(1000):
    result = die.roll()
    results.append(result)
```

A simple loop produces a list of 1,000 numbers between 1 and 6.

**2. Analyze:**

```python
frequencies = []
poss_results = range(1, die.num_sides+1)   # 1..6
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)
```

For each possible face (1 through 6), count how many times it appeared. **`list.count(value)`** returns the count of a value in the list — handy here.

After this, `frequencies` looks like `[167, 168, 173, 159, 162, 171]` (numbers vary; over 1,000 rolls of a fair die you'd expect each face around 167 times).

**3. Visualize:**

```python
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)
fig.show()
```

`px.bar(x=..., y=..., title=..., labels=...)` builds a bar chart object. The `labels=` dict renames the default axis labels (`x`, `y`) to something readable.

`fig.show()` opens the chart in a browser tab.

#### Why count after the loop?

You could keep a running counter dictionary inside the loop. The book's two-pass approach — collect first, analyze separately — has two virtues:
- The list `results` is reusable for further analyses (mean, std dev, …).
- The two phases read more clearly.

For 1,000 rolls performance is irrelevant. For 1,000,000 a single-pass dictionary would be faster.

### Methods / Concepts used

- **Plotly Express** (`px.bar`) for interactive charts.
- **Three-phase data flow**: collect → analyze → visualize.
- **`list.count(value)`** for frequency tallying.
- **`labels` dict** to override default axis names.

---

## Раздел 2: Русский перевод

### Код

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

### Объяснение

Бросаем 6-гранник 1000 раз и визуализируем частотное распределение **столбчатой диаграммой**, на этот раз через **Plotly Express** (другая библиотека построения графиков, не matplotlib).

#### `import plotly.express as px`

**Plotly** — ещё одна популярная библиотека графиков. В отличие от matplotlib (статические картинки по умолчанию), Plotly строит **интерактивные HTML-графики** — можно наводиться на столбец и видеть точное значение, зуммить, двигать. Результат открывается в браузере.

Установка: `pip install plotly`. Подмодуль `plotly.express` (`px`) — высокоуровневый интерфейс — одна функция на тип графика.

#### Три фазы

Классическая структура анализа данных: **сбор → анализ → визуализация**.

**1. Сбор:**

```python
results = []
for roll_num in range(1000):
    result = die.roll()
    results.append(result)
```

Простой цикл создаёт список из 1000 чисел от 1 до 6.

**2. Анализ:**

```python
frequencies = []
poss_results = range(1, die.num_sides+1)   # 1..6
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)
```

Для каждой возможной грани (1–6) считаем, сколько раз она выпала. **`list.count(value)`** возвращает число вхождений — здесь удобно.

После этого `frequencies` выглядит как `[167, 168, 173, 159, 162, 171]` (цифры варьируются; на 1000 бросков честного кубика ожидаемо ~167 на грань).

**3. Визуализация:**

```python
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)
fig.show()
```

`px.bar(x=..., y=..., title=..., labels=...)` строит объект-диаграмму. Словарь `labels=` переименовывает дефолтные подписи (`x`, `y`) в читаемые.

`fig.show()` открывает график во вкладке браузера.

#### Почему считать после цикла?

Можно было бы держать счётчики в словаре прямо в цикле. У двухпроходного подхода книги (сбор отдельно, анализ отдельно) два достоинства:
- Список `results` пригодится для дальнейших анализов (среднее, отклонение, …).
- Две фазы читаются понятнее.

При 1000 бросков производительность не важна. При 1 000 000 однопроходной словарь был бы быстрее.

### Использованные методы / концепции

- **Plotly Express** (`px.bar`) — интерактивные графики.
- **Три фазы данных**: сбор → анализ → визуализация.
- **`list.count(value)`** — подсчёт частоты.
- **Словарь `labels`** для переопределения подписей осей.
