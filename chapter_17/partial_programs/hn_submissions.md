# hn_submissions.py (partial_programs)

## Section 1: English explanation

### Code

```python
from operator import itemgetter

import requests


url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code: {r.status_code}")

submission_ids = r.json()

submission_dicts = []
for submission_id in submission_ids[:5]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()
    
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict['descendants'],
    }
    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                            reverse=True)

for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Discussion link: {submission_dict['hn_link']}")
    print(f"Comments: {submission_dict['comments']}")
```

### Explanation

Nearly identical to the chapter's `hn_submissions.py`. Same logic — fetch top story IDs, fetch each story, sort by comment count using `operator.itemgetter`. The only difference is the slice: this version processes the **top 5** stories (`submission_ids[:5]`) while the main file does **top 30**. Useful for quick iteration during development without making 30 API calls every run.

For a detailed walkthrough see the main `hn_submissions.md`.

### Methods / Concepts used

- Same as `hn_submissions.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Почти идентичен `hn_submissions.py` главы. Та же логика — получить ID топ-историй, запросить каждую, отсортировать по числу комментариев через `operator.itemgetter`. Отличие — срез: этот вариант обрабатывает **топ-5** (`submission_ids[:5]`), а основной файл — **топ-30**. Удобно для быстрых итераций при разработке, чтобы не делать 30 API-запросов каждый запуск.

Подробное объяснение — см. основной `hn_submissions.md`.

### Использованные методы / концепции

- То же, что в `hn_submissions.md`.
