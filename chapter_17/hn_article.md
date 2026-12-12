# hn_article.py

## Section 1: English explanation

### Code

```python
import requests
import json


# Make an API call, and store the response.
url = "https://hacker-news.firebaseio.com/v0/item/31353677.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Explore the structure of the data.
response_dict = r.json()
response_string = json.dumps(response_dict, indent=4)
print(response_string)
```

### Explanation

A short but important program: **explore the data structure** of a single Hacker News submission before building anything fancy. This is the **explore-first** workflow applied to APIs.

#### Hacker News API

Hacker News (`news.ycombinator.com`) exposes a free, **no-auth-required** API hosted on Firebase:

- `https://hacker-news.firebaseio.com/v0/topstories.json` → list of top story IDs.
- `https://hacker-news.firebaseio.com/v0/item/<id>.json` → details for one story or comment.
- `https://hacker-news.firebaseio.com/v0/user/<id>.json` → user info.

This program fetches one specific story (`31353677`) — change the number to look at any other story.

#### `requests.get(url)` (no headers)

Unlike GitHub, the HN API doesn't require any headers, version pinning, or authentication. That's why the call is just `requests.get(url)`.

#### `json.dumps(response_dict, indent=4)`

The chapter 17 trick:

```python
response_string = json.dumps(response_dict, indent=4)
print(response_string)
```

`json.dumps(obj, indent=N)` converts a Python object back to a JSON string, but **pretty-printed** with the given indentation. So instead of seeing:

```
{'by': 'norvig', 'descendants': 87, 'id': 31353677, ...}
```

(one giant line), you see:

```json
{
    "by": "norvig",
    "descendants": 87,
    "id": 31353677,
    "kids": [31354234, ...],
    "score": 451,
    "time": 1652033111,
    "title": "How to Write a Spelling Corrector",
    "type": "story",
    "url": "https://norvig.com/spell-correct.html"
}
```

…which makes it instantly readable. **`indent=4`** says "4-space indent per level" (you can also use `indent=2` for tighter output).

This pretty-print pattern is essential when exploring an unfamiliar API. Once you've seen the keys (`by`, `descendants`, `kids`, `score`, …) you can pick the ones you need for the real program.

#### Note on the field names

A couple of HN-specific names are non-obvious:

- **`descendants`** = total number of comments (HN counts comments and sub-comments together as descendants).
- **`kids`** = list of direct child comment IDs.
- **`by`** = author username.
- **`score`** = upvotes.

The next file (`hn_submissions.py`) uses `descendants` to rank stories by comment count.

### Methods / Concepts used

- **`requests.get(url)`** with no headers (open API).
- **`json.dumps(obj, indent=4)`** for pretty-printing JSON.
- **Explore-first** workflow when meeting a new API.

---

## Раздел 2: Русский перевод

### Код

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

### Объяснение

Короткая, но важная программа: **исследовать структуру данных** одной публикации Hacker News до построения чего-либо сложного. Это **«сначала исследовать»** в применении к API.

#### API Hacker News

Hacker News (`news.ycombinator.com`) предоставляет бесплатный, **без авторизации**, API на Firebase:

- `https://hacker-news.firebaseio.com/v0/topstories.json` → список ID топ-историй.
- `https://hacker-news.firebaseio.com/v0/item/<id>.json` → детали одной истории или комментария.
- `https://hacker-news.firebaseio.com/v0/user/<id>.json` → данные пользователя.

Программа берёт одну конкретную историю (`31353677`) — поменяйте номер, чтобы посмотреть любую другую.

#### `requests.get(url)` (без заголовков)

В отличие от GitHub, API HN не требует заголовков, версии, авторизации. Поэтому вызов — просто `requests.get(url)`.

#### `json.dumps(response_dict, indent=4)`

Трюк главы 17:

```python
response_string = json.dumps(response_dict, indent=4)
print(response_string)
```

`json.dumps(obj, indent=N)` превращает объект Python обратно в JSON-строку, но **с красивым форматированием** и заданным отступом. Вместо одной длинной строки:

```
{'by': 'norvig', 'descendants': 87, 'id': 31353677, ...}
```

вы увидите:

```json
{
    "by": "norvig",
    "descendants": 87,
    "id": 31353677,
    "kids": [31354234, ...],
    "score": 451,
    "time": 1652033111,
    "title": "How to Write a Spelling Corrector",
    "type": "story",
    "url": "https://norvig.com/spell-correct.html"
}
```

…что мгновенно делает структуру читаемой. **`indent=4`** означает «4 пробела на уровень» (можно `indent=2` для более компактного).

Этот паттерн «pretty-print» незаменим при исследовании незнакомого API. Увидев ключи (`by`, `descendants`, `kids`, `score`, …), можно выбрать нужные для основной программы.

#### Замечание про имена полей

Несколько специфичных для HN имён не очевидны:

- **`descendants`** = общее число комментариев (HN считает комментарии и подкомментарии вместе как «потомков»).
- **`kids`** = список ID прямых дочерних комментариев.
- **`by`** = ник автора.
- **`score`** = количество апвотов.

Следующий файл (`hn_submissions.py`) использует `descendants` для ранжирования историй по числу комментариев.

### Использованные методы / концепции

- **`requests.get(url)`** без заголовков (открытое API).
- **`json.dumps(obj, indent=4)`** — красивая печать JSON.
- Workflow **«сначала исследовать»** при знакомстве с новым API.
