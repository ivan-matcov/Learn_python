# hn_article.py (partial_programs)

## Section 1: English explanation

### Code

```python
import requests
import json


url = "https://hacker-news.firebaseio.com/v0/item/31353677.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

response_dict = r.json()
response_string = json.dumps(response_dict, indent=4)
print(response_string)
```

### Explanation

Identical to the chapter's `hn_article.py`. Fetches one Hacker News submission and pretty-prints its JSON via `json.dumps(..., indent=4)` — the explore-first technique for unfamiliar APIs.

For a detailed walkthrough see the main `hn_article.md`.

### Methods / Concepts used

- Same as `hn_article.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Идентичен `hn_article.py` главы. Берёт одну публикацию Hacker News и красиво печатает её JSON через `json.dumps(..., indent=4)` — приём «сначала исследовать» для незнакомых API.

Подробное объяснение — см. основной `hn_article.md`.

### Использованные методы / концепции

- То же, что в `hn_article.md`.
