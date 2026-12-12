# python_repos_3_summarizing_top_repos.py

## Section 1: English explanation

### Code

```python
import requests


url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

response_dict = r.json()

print(f"Total repositories: {response_dict['total_count']}")
print(f"Complete results: {not response_dict['incomplete_results']}")

repo_dicts = response_dict['items']
print(f"Repositories returned: {len(repo_dicts)}")

print("\nSelected information about each repository:")
for repo_dict in repo_dicts:
    print("\nSelected information about first repository:")
    print(f"Name: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created: {repo_dict['created_at']}")
    print(f"Updated: {repo_dict['updated_at']}")
    print(f"Description: {repo_dict['description']}")
```

### Explanation

Final step of the book's `python_repos` series — nearly identical to the chapter's `python_repos.py`. Calls GitHub's search API for the most-starred Python repositories and prints details for each.

(One small quirk: the line `print("\nSelected information about first repository:")` lives **inside** the loop, so it prints once per repo — slightly inconsistent wording but functionally fine. The main `python_repos.py` removed this stray line.)

For a detailed walkthrough see the main `python_repos.md`.

### Methods / Concepts used

- Same as `python_repos.md`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Финальный шаг книжной серии `python_repos` — почти идентичен `python_repos.py` главы. Вызывает поисковый API GitHub для самых залайканных Python-репозиториев и печатает детали по каждому.

(Маленькая особенность: строка `print("\nSelected information about first repository:")` находится **внутри** цикла, поэтому печатается на каждый репо — формулировка немного несогласованная, но функционально не мешает. В основном `python_repos.py` эту лишнюю строку убрали.)

Подробное объяснение — см. основной `python_repos.md`.

### Использованные методы / концепции

- То же, что в `python_repos.md`.
