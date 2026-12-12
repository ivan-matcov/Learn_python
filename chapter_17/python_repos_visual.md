# python_repos_visual.py

## Section 1: English explanation

### Code

```python
import requests
import plotly.express as px


# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

# Process overall results.
response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")

# Process repository information.
repo_dicts = response_dict['items']
repo_links, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    # Turn repo names into active links.
    repo_name = repo_dict['name']
    repo_url = repo_dict['html_url']
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)

    stars.append(repo_dict['stargazers_count'])

    # Build hover texts.
    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

# Make visualization.
title = "Most-Starred Python Projects on GitHub"
labels = {'x': 'Repository', 'y': 'Stars'}
fig = px.bar(x=repo_links, y=stars, title=title, labels=labels,
        hover_name=hover_texts)

fig.update_layout(title_font_size=28, xaxis_title_font_size=20,
        yaxis_title_font_size=20)

fig.update_traces(marker_color='SteelBlue', marker_opacity=0.6)

fig.show()
```

### Explanation

The visualization companion to `python_repos.py`. Same API call, but instead of printing the data, it produces an **interactive Plotly bar chart** of the most-starred Python projects.

#### HTML inside chart text — clickable links

```python
repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
```

Plotly **renders HTML** in axis labels and hover text. So embedding `<a href='...'>` makes the repo names on the x-axis become **clickable links** that open the GitHub page in a new tab. Try clicking one when the chart shows.

```python
hover_text = f"{owner}<br />{description}"
```

`<br />` is HTML for a line break. The hover text shows the owner on one line and the description on the next.

This is a powerful pattern: leverage Plotly's HTML rendering to embed any styling, links, or formatting you want.

#### Three parallel lists

```python
repo_links, stars, hover_texts = [], [], []
```

- `repo_links` — HTML-wrapped names (x-axis).
- `stars` — y values.
- `hover_texts` — what shows on mouseover (`hover_name=` argument).

#### `px.bar(x=, y=, hover_name=)`

`px.bar` builds a bar chart. With `hover_name=`, each bar gets a custom rich tooltip — exactly what we want for repository details.

#### `update_layout` and `update_traces`

```python
fig.update_layout(title_font_size=28, xaxis_title_font_size=20, yaxis_title_font_size=20)
fig.update_traces(marker_color='SteelBlue', marker_opacity=0.6)
```

Two complementary methods:

- **`update_layout(...)`** customizes things outside the bars: title, axis labels, legend, margins.
- **`update_traces(...)`** customizes the bars themselves: color, opacity, border, etc.

`marker_opacity=0.6` makes the bars slightly translucent — a clean, modern look. CSS-style color names (`'SteelBlue'`, `'Tomato'`, etc.) work alongside hex codes.

#### From data to interactive HTML

The flow is:

1. **API call** → JSON.
2. **Extract** → three parallel lists.
3. **Plot** → `px.bar` with HTML-rich labels and tooltips.

About 40 lines of Python and you have a beautiful, shareable interactive chart of live GitHub data — refresh the page tomorrow and you'll see updated numbers.

### Methods / Concepts used

- **`requests.get`** + **`r.json()`** for the API call.
- **HTML inside chart strings** for clickable links and rich tooltips.
- **`px.bar(...)`** with `hover_name=`.
- **`fig.update_layout`** vs **`fig.update_traces`** for layout vs marker tuning.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Визуализация к `python_repos.py`. Тот же API-запрос, но вместо печати данных создаётся **интерактивная столбчатая диаграмма Plotly** самых залайканных Python-проектов.

#### HTML внутри текста графика — кликабельные ссылки

```python
repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
```

Plotly **рендерит HTML** в подписях осей и hover-тексте. Встраивание `<a href='...'>` превращает имена репо на оси X в **кликабельные ссылки**, открывающие страницу GitHub в новой вкладке. Попробуйте кликнуть, когда график появится.

```python
hover_text = f"{owner}<br />{description}"
```

`<br />` — HTML-перенос строки. Подсказка показывает владельца на одной строке и описание на другой.

Мощный паттерн: использовать рендеринг HTML Plotly для произвольного стиля, ссылок, форматирования.

#### Три параллельных списка

```python
repo_links, stars, hover_texts = [], [], []
```

- `repo_links` — имена с HTML-обёрткой (ось X).
- `stars` — значения Y.
- `hover_texts` — текст при наведении (аргумент `hover_name=`).

#### `px.bar(x=, y=, hover_name=)`

`px.bar` строит столбчатую диаграмму. С `hover_name=` каждый столбец получает кастомную развёрнутую подсказку — именно то, что нужно для деталей репозитория.

#### `update_layout` и `update_traces`

```python
fig.update_layout(title_font_size=28, xaxis_title_font_size=20, yaxis_title_font_size=20)
fig.update_traces(marker_color='SteelBlue', marker_opacity=0.6)
```

Два дополняющих метода:

- **`update_layout(...)`** настраивает «внешнее»: заголовок, подписи осей, легенду, поля.
- **`update_traces(...)`** настраивает сами столбцы: цвет, прозрачность, бордюр и т.д.

`marker_opacity=0.6` делает столбцы полупрозрачными — современный чистый вид. CSS-имена цветов (`'SteelBlue'`, `'Tomato'`) работают наравне с hex-кодами.

#### От данных к интерактивному HTML

Поток:

1. **API-запрос** → JSON.
2. **Извлечение** → три параллельных списка.
3. **Отрисовка** → `px.bar` с HTML-богатыми подписями и подсказками.

Около 40 строк Python — и у вас красивая, шаринговая, интерактивная диаграмма живых данных GitHub'а; обновите страницу завтра — увидите свежие цифры.

### Использованные методы / концепции

- **`requests.get`** + **`r.json()`** для API-запроса.
- **HTML внутри строк графика** для ссылок и подсказок.
- **`px.bar(...)`** с `hover_name=`.
- **`fig.update_layout`** vs **`fig.update_traces`** для настройки макета и маркеров.
