# python_repos_visual_4_custom_marker_colors.py

## Section 1: English explanation

### Code

```python
import requests
import plotly.express as px


url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")

repo_dicts = response_dict['items']
repo_links, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    repo_name = repo_dict['name']
    repo_url = repo_dict['html_url']
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)

    stars.append(repo_dict['stargazers_count'])

    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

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

Final step of the book's `python_repos_visual` series — identical to the chapter's `python_repos_visual.py`. Builds an interactive Plotly bar chart of the most-starred Python repos with HTML-based clickable links, rich hover tooltips, and a SteelBlue translucent marker color.

For a detailed walkthrough see the main `python_repos_visual.md`.

### Methods / Concepts used

- Same as `python_repos_visual.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `python_repos_visual` — идентичен `python_repos_visual.py` главы. Строит интерактивную диаграмму Plotly самых залайканных Python-репо с HTML-кликабельными ссылками, развёрнутыми подсказками и полупрозрачными столбцами цвета SteelBlue.

Подробное объяснение — см. основной `python_repos_visual.md`.

### Использованные методы / концепции

- То же, что в `python_repos_visual.md`.
