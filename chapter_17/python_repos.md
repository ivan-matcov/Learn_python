# python_repos.py

## Section 1: English explanation

### Code

```python
import requests


# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

# Convert the response object to a dictionary.
response_dict = r.json()

print(f"Total repositories: {response_dict['total_count']}")
print(f"Complete results: {not response_dict['incomplete_results']}")

# Explore information about the repositories.
repo_dicts = response_dict['items']
print(f"Repositories returned: {len(repo_dicts)}")

print("\nSelected information about each repository:")
for repo_dict in repo_dicts:
    print(f"Name: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created: {repo_dict['created_at']}")
    print(f"Updated: {repo_dict['updated_at']}")
    print(f"Description: {repo_dict['description']}")
```

### Explanation

This is the **first program in the book that calls a real-world web API**. It queries GitHub's public REST API for the most-starred Python repositories.

#### What is a web API?

An **API** (Application Programming Interface) is a contract for how programs talk to each other. A **web API** is one served over HTTP — you make a request to a URL, and the server responds with structured data (almost always JSON these days).

GitHub's API lives at `api.github.com`. Many services have similar APIs: Twitter (X), OpenWeather, NASA, Stripe, and tens of thousands more. Once you know the pattern, you can pull data from any of them.

#### `import requests`

`requests` is the de facto Python library for HTTP. **Not** part of the standard library; install with `pip install requests`. It's so universally used that even Python's own docs recommend it over the built-in `urllib`.

#### Building the URL

```python
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"
```

GitHub's "search repositories" endpoint accepts a `q=` (query) parameter. The query above means "language is Python, sort by stars, only repos with > 10,000 stars". The `+` between terms is GitHub's way of combining filters in URLs.

You could also use the `params=` keyword in `requests.get` for cleaner URL building, but string concatenation works too.

#### Headers

```python
headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
```

The `Accept` header tells GitHub which API **version** the client expects. `vnd.github.v3+json` pins the response format to v3 JSON, so the program won't break if GitHub later releases v4 with different field names.

This is a good general practice when consuming any API: pin the version you tested against.

#### `r.status_code`

Every HTTP response has a numeric status code. Familiar values:

| Code | Meaning |
|---|---|
| `200` | OK — got the data successfully. |
| `301`, `302` | Redirect. |
| `401` | Unauthorized — needs auth. |
| `403` | Forbidden — auth OK but rate-limited or no access. |
| `404` | Not found. |
| `500`+ | Server error. |

Always check the status code in production code; we just `print` it here for visibility.

#### `r.json()`

`requests` provides a convenience method `r.json()` which parses the JSON response body into a Python dict (or list). It's equivalent to `json.loads(r.text)` but shorter.

#### The response structure

GitHub returns:

```python
{
    "total_count": 12345,
    "incomplete_results": False,
    "items": [ {repo_dict_1}, {repo_dict_2}, ... ]
}
```

- `total_count` — how many matching repos exist on GitHub.
- `incomplete_results` — `True` if the search was truncated (rare).
- `items` — a list of repository dicts (up to 30 by default).

#### `not response_dict['incomplete_results']`

```python
print(f"Complete results: {not response_dict['incomplete_results']}")
```

A small but neat trick: by negating the field, the printed message reads naturally — `Complete results: True` when nothing was truncated.

#### Drilling into each repo dict

```python
print(f"Name: {repo_dict['name']}")
print(f"Owner: {repo_dict['owner']['login']}")
print(f"Stars: {repo_dict['stargazers_count']}")
```

Each repo dict has dozens of keys. Notice `repo_dict['owner']['login']` — the owner is itself a dict, so we double-index.

When working with an unfamiliar API, run the program once with just `print(json.dumps(response_dict, indent=4))` to see the full structure, then pick the keys you care about. (That's exactly what `hn_article.py` does for Hacker News.)

#### Rate limits

GitHub's anonymous API allows about **60 requests per hour**. Authenticated requests (with a token) get **5,000 per hour**. If your program suddenly stops working, you've probably hit the limit; wait an hour or add a token.

### Methods / Concepts used

- **`requests.get(url, headers=...)`** — issue an HTTP GET.
- **`r.status_code`** — HTTP response code.
- **`r.json()`** — parse JSON response body.
- **GitHub Search API** — query syntax with `q=`.
- **Versioned API headers** (`Accept: application/vnd.github.v3+json`).

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Это **первая программа в книге, которая обращается к реальному веб-API**. Она запрашивает у GitHub'а самые залайканные Python-репозитории.

#### Что такое веб-API?

**API** (Application Programming Interface) — контракт о том, как программы общаются друг с другом. **Веб-API** — это API, работающий поверх HTTP: вы делаете запрос на URL, сервер отвечает структурированными данными (почти всегда JSON).

API GitHub живёт на `api.github.com`. Похожие API есть у тысяч сервисов: Twitter (X), OpenWeather, NASA, Stripe и т.д. Поняв паттерн, вы сможете тянуть данные из любого.

#### `import requests`

`requests` — стандарт де-факто для HTTP в Python. **Не** входит в стандартную библиотеку; установка `pip install requests`. Используется так универсально, что даже официальная документация Python рекомендует его вместо встроенного `urllib`.

#### Построение URL

```python
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"
```

Эндпоинт «search repositories» принимает параметр `q=` (query). Запрос выше значит «язык — Python, сортировка по звёздам, только репозитории с >10 000 звёзд». `+` между фильтрами — способ GitHub'а комбинировать условия в URL.

Можно использовать ключ `params=` в `requests.get` для более чистого построения URL, но конкатенация строк тоже работает.

#### Заголовки

```python
headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
```

Заголовок `Accept` сообщает GitHub'у, какую **версию** API ожидает клиент. `vnd.github.v3+json` фиксирует формат ответа на v3 JSON, чтобы программа не сломалась, если GitHub выпустит v4 с другими полями.

Это хорошая практика при работе с любым API — фиксируйте версию, под которую тестировали.

#### `r.status_code`

У каждого HTTP-ответа есть числовой код состояния. Знакомые значения:

| Код | Значение |
|---|---|
| `200` | OK — данные получены. |
| `301`, `302` | Редирект. |
| `401` | Unauthorized — нужна авторизация. |
| `403` | Forbidden — авторизация ок, но ограничена скорость или нет доступа. |
| `404` | Не найдено. |
| `500`+ | Ошибка сервера. |

В продакшене всегда проверяйте код; здесь мы просто `print`-им его для информации.

#### `r.json()`

`requests` предоставляет удобный метод `r.json()`, разбирающий тело JSON-ответа в словарь (или список) Python. Эквивалентно `json.loads(r.text)`, но короче.

#### Структура ответа

GitHub возвращает:

```python
{
    "total_count": 12345,
    "incomplete_results": False,
    "items": [ {repo_dict_1}, {repo_dict_2}, ... ]
}
```

- `total_count` — сколько подходящих репозиториев есть на GitHub.
- `incomplete_results` — `True`, если поиск был обрезан (редко).
- `items` — список словарей репозиториев (по умолчанию до 30).

#### `not response_dict['incomplete_results']`

```python
print(f"Complete results: {not response_dict['incomplete_results']}")
```

Маленький, но изящный трюк: отрицание поля делает вывод естественным — `Complete results: True`, когда ничего не было обрезано.

#### Извлечение полей репо

```python
print(f"Name: {repo_dict['name']}")
print(f"Owner: {repo_dict['owner']['login']}")
print(f"Stars: {repo_dict['stargazers_count']}")
```

У каждого репозитория десятки ключей. Заметьте `repo_dict['owner']['login']` — владелец сам является словарём, поэтому двойная индексация.

При работе с незнакомым API запустите программу один раз с `print(json.dumps(response_dict, indent=4))`, чтобы увидеть полную структуру, и потом выберите нужные ключи. (Именно так и делает `hn_article.py` для Hacker News.)

#### Ограничения скорости

Анонимный API GitHub позволяет ~**60 запросов в час**. С авторизацией (по токену) — **5000 в час**. Если программа внезапно перестаёт работать, вы скорее всего упёрлись в лимит; подождите час или добавьте токен.

### Использованные методы / концепции

- **`requests.get(url, headers=...)`** — HTTP GET.
- **`r.status_code`** — код состояния.
- **`r.json()`** — парсинг JSON-ответа.
- **GitHub Search API** — синтаксис `q=`.
- **Версионирование API через заголовок** (`Accept: application/vnd.github.v3+json`).
