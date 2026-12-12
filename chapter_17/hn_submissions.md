# hn_submissions.py

## Section 1: English explanation

### Code

```python
from operator import itemgetter

import requests


# Make an API call and check the response.
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Process information about each submission.
submission_ids = r.json()

submission_dicts = []
for submission_id in submission_ids[:30]:
    # Make a new API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()
    
    # Build a dictionary for each article.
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

The flagship program of chapter 17: **fetch the top 30 Hacker News stories and rank them by number of comments** — a basic but real-world data pipeline involving multiple API calls.

#### Stage 1: get the IDs of the top stories

```python
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
submission_ids = r.json()  # a plain list of integer IDs
```

The `topstories.json` endpoint returns just an **array of IDs** — about 500 of them. JSON arrays become Python lists when parsed by `r.json()`.

We slice with `submission_ids[:30]` to keep only the top 30.

#### Stage 2: fetch each story (one API call per story)

```python
for submission_id in submission_ids[:30]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    response_dict = r.json()
```

A separate `requests.get` for each story. With 30 stories, that's 30 HTTP calls — a few seconds total. The print statement inside the loop gives feedback as it progresses (`id: 31353677  status: 200`), reassuring you the program is working.

#### Stage 3: build a slim dict for each article

```python
submission_dict = {
    'title': response_dict['title'],
    'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
    'comments': response_dict['descendants'],
}
submission_dicts.append(submission_dict)
```

We don't need most of the API's fields — just three. Building a clean intermediate dict makes the rest of the code simpler. Notice how the discussion link is constructed by hand from the ID; not all useful URLs come pre-formatted from APIs.

#### Stage 4: sort by comment count

```python
from operator import itemgetter

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                            reverse=True)
```

This is the chapter's clever bit. **`sorted(iterable, key=keyfunc)`** sorts using a function that pulls a sort key from each element.

`operator.itemgetter('comments')` is a **function factory**: `itemgetter('comments')` returns a function that, given a dict, returns its `'comments'` value. So `sorted(..., key=itemgetter('comments'))` sorts the dicts by their comment count.

`reverse=True` flips the order so the **most-commented** story comes first.

You could write `key=lambda d: d['comments']` instead — it does exactly the same thing. Many people find `itemgetter` more readable, especially with multiple keys: `itemgetter('comments', 'score')` returns a tuple sorter.

#### Output

The final loop prints each story's title, its HN discussion link, and the comment count, in descending order — a quick "what's everyone arguing about right now on HN" summary.

#### Why does this matter?

This is a textbook example of an **ETL pipeline** (Extract → Transform → Load):

1. **Extract** — fetch raw data from an API.
2. **Transform** — pick relevant fields, compute derived values, sort.
3. **Load** — output (here just `print`; in the real world maybe a DB or another API).

Almost every data-engineering job is some flavor of ETL. Once you understand this script, you understand the shape of countless professional programs.

### Methods / Concepts used

- **Multi-stage API calls** (list endpoint + per-item endpoint).
- **`r.json()`** for both array and object responses.
- **`sorted(iterable, key=..., reverse=True)`**.
- **`operator.itemgetter('key')`** for clean key functions.
- **List slicing** to limit work (`submission_ids[:30]`).
- **Building intermediate dicts** instead of carrying around full API responses.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Главная программа главы 17: **получить топ-30 новостей Hacker News и отсортировать их по числу комментариев** — базовый, но реальный пайплайн данных с несколькими API-запросами.

#### Этап 1: получаем ID топ-историй

```python
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
submission_ids = r.json()  # просто список целых ID
```

Эндпоинт `topstories.json` возвращает **массив ID** — около 500. JSON-массивы становятся списками Python после `r.json()`.

Срез `submission_ids[:30]` оставляет только топ-30.

#### Этап 2: запрашиваем каждую историю (один API-запрос на историю)

```python
for submission_id in submission_ids[:30]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    response_dict = r.json()
```

Отдельный `requests.get` для каждой истории. На 30 историй — 30 HTTP-запросов, в сумме несколько секунд. `print` внутри цикла даёт прогресс-фидбек (`id: 31353677  status: 200`).

#### Этап 3: компактный dict для каждой статьи

```python
submission_dict = {
    'title': response_dict['title'],
    'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
    'comments': response_dict['descendants'],
}
submission_dicts.append(submission_dict)
```

Большинство полей API нам не нужны — берём три. Чистый промежуточный dict упрощает остальную логику. Обратите внимание: ссылка на обсуждение собирается вручную из ID; не все полезные URL приходят готовыми от API.

#### Этап 4: сортировка по числу комментариев

```python
from operator import itemgetter

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                            reverse=True)
```

Главный трюк главы. **`sorted(iterable, key=keyfunc)`** сортирует, используя функцию, которая достаёт ключ сортировки из каждого элемента.

`operator.itemgetter('comments')` — **фабрика функций**: возвращает функцию, которая, получив dict, отдаёт значение по ключу `'comments'`. Так что `sorted(..., key=itemgetter('comments'))` сортирует словари по числу комментариев.

`reverse=True` переворачивает порядок, чтобы **самая обсуждаемая** история была первой.

Можно написать `key=lambda d: d['comments']` — работает так же. Многим `itemgetter` кажется читаемее, особенно с несколькими ключами: `itemgetter('comments', 'score')` сортирует по кортежу.

#### Вывод

Финальный цикл печатает заголовок каждой истории, ссылку на обсуждение HN и число комментариев в убывающем порядке — быстрый обзор «о чём сейчас спорят на HN».

#### Почему это важно

Это учебный пример **ETL-пайплайна** (Extract → Transform → Load):

1. **Extract** — запрос сырых данных из API.
2. **Transform** — выбор релевантных полей, вычисления, сортировка.
3. **Load** — вывод (здесь `print`; в реальности — БД или другой API).

Почти любая работа дата-инженера — это разновидность ETL. Поняв этот скрипт, вы понимаете форму бесчисленных профессиональных программ.

### Использованные методы / концепции

- **Многоэтапные API-запросы** (список + по элементу).
- **`r.json()`** для массивов и объектов.
- **`sorted(iterable, key=..., reverse=True)`**.
- **`operator.itemgetter('key')`** — чистые ключевые функции.
- **Срез списка** для ограничения работы (`submission_ids[:30]`).
- **Промежуточные dict-ы** вместо переноса полных ответов API.
