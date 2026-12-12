# models.py

## Section 1: English explanation

### Code

```python
from django.db import models

class Topic(models.Model):
    """A topic the user is learning about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of the model."""
        return self.text


class Entry(models.Model):
    """Something specific learned about a topic."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a simple string representing the entry."""
        return f"{self.text[:50]}..."
```

### Explanation

This is the **data layer** of the *Learning Log* web app. The two model classes — `Topic` and `Entry` — define the database tables, the relationships between them, and the high-level domain language of the app.

#### What is a Django model?

A class that **inherits from `django.db.models.Model`** is a Django model. Each instance of the class corresponds to one row in a database table. Each class attribute set to `models.<FieldType>(...)` becomes a column.

By writing Python classes, you describe the database schema; Django then **generates the SQL** to create or modify tables for you (via "migrations"). This is the **ORM** — Object-Relational Mapping — the cornerstone of Django.

#### `Topic` — the parent

```python
class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
```

| Field | Type | Purpose |
|---|---|---|
| `text` | `CharField(max_length=200)` | A short string, max 200 chars. Becomes a `VARCHAR(200)` in SQL. |
| `date_added` | `DateTimeField(auto_now_add=True)` | A timestamp; **automatically** set to `now()` the first time a row is saved. |

Django adds an automatic primary-key field `id` (an integer), so we don't define one explicitly.

#### `Entry` — the child, linked via `ForeignKey`

```python
class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
```

The interesting line: **`models.ForeignKey(Topic, on_delete=models.CASCADE)`**.

- A `ForeignKey` declares a **many-to-one** relationship. Each Entry belongs to exactly one Topic; one Topic can have many Entries.
- **`on_delete=models.CASCADE`** says: when the parent Topic is deleted, **delete its Entries too**. Other options include `PROTECT` (prevent deletion), `SET_NULL` (orphan the children), and `SET_DEFAULT`.

Once you have this relationship, Django gives you **two convenient accessors** automatically:

- From the Entry side: `entry.topic` — the parent Topic object.
- From the Topic side: `topic.entry_set.all()` — all Entries for that topic.

The `entry_set` name uses the lowercased class name + `_set`. The `views.py` file later uses `topic.entry_set.order_by('-date_added')` to fetch a topic's entries newest-first.

#### `TextField` vs `CharField`

| Field | When to use |
|---|---|
| `CharField(max_length=N)` | Short, fixed-max strings (titles, names, codes). |
| `TextField()` | Long-form text with no length limit (descriptions, posts, articles). |

`text = models.TextField()` is appropriate for entries — a learning log entry can be paragraphs long.

#### `class Meta: verbose_name_plural = 'entries'`

Django auto-pluralizes class names by adding `s`. `Entry` → `Entrys` is wrong English. The `Meta` inner class lets you customize model metadata; setting `verbose_name_plural = 'entries'` ensures the admin and other auto-generated text says "Entries" not "Entrys".

`Meta` can also set ordering, table names, abstract bases, and more.

#### `__str__` — the human face

```python
def __str__(self):
    return self.text
```

Whenever Django needs to display a model instance — in the admin, in error messages, in `print()` — it calls `__str__()`. Without this, you'd see useless reprs like `<Topic: Topic object (1)>`. With it, you see the actual topic text.

For `Entry`, the version `f"{self.text[:50]}..."` truncates long entries to a 50-character preview.

### Methods / Concepts used

- **Django ORM** with `models.Model` subclasses.
- **Field types**: `CharField`, `TextField`, `DateTimeField`.
- **`auto_now_add=True`** for auto-set timestamps.
- **`ForeignKey`** for many-to-one relationships, with `on_delete=models.CASCADE`.
- **Reverse accessor `<lowercase_class>_set`** auto-generated.
- **`class Meta`** for model metadata (e.g. `verbose_name_plural`).
- **`__str__`** for human-readable representation.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Это **слой данных** веб-приложения *Learning Log*. Два класса модели — `Topic` и `Entry` — определяют таблицы базы данных, связи между ними и язык предметной области приложения.

#### Что такое модель Django

Класс, **унаследованный от `django.db.models.Model`**, — модель Django. Каждый экземпляр класса соответствует одной строке таблицы БД. Каждый атрибут класса вида `models.<FieldType>(...)` становится колонкой.

Описав классы Python, вы задаёте схему БД; Django **генерирует SQL** для создания и изменения таблиц («миграции»). Это **ORM** — Object-Relational Mapping — основа Django.

#### `Topic` — родитель

```python
class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
```

| Поле | Тип | Назначение |
|---|---|---|
| `text` | `CharField(max_length=200)` | Короткая строка, максимум 200 символов. В SQL — `VARCHAR(200)`. |
| `date_added` | `DateTimeField(auto_now_add=True)` | Метка времени; **автоматически** ставится в `now()` при первом сохранении. |

Django сам добавляет первичный ключ `id` (целое), так что явно мы его не определяем.

#### `Entry` — дочерний, связан через `ForeignKey`

```python
class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
```

Интересная строка: **`models.ForeignKey(Topic, on_delete=models.CASCADE)`**.

- `ForeignKey` объявляет **отношение многие-к-одному**. Каждая запись принадлежит ровно одной теме; у одной темы может быть много записей.
- **`on_delete=models.CASCADE`** означает: при удалении родительской темы **удалить и её записи**. Другие варианты: `PROTECT` (запретить удаление), `SET_NULL` (отвязать), `SET_DEFAULT`.

После определения связи Django даёт **два удобных аксессора** автоматически:

- Со стороны записи: `entry.topic` — родительская тема.
- Со стороны темы: `topic.entry_set.all()` — все записи этой темы.

Имя `entry_set` строится из имени класса в нижнем регистре + `_set`. Файл `views.py` позже использует `topic.entry_set.order_by('-date_added')`, чтобы получить записи темы от новых к старым.

#### `TextField` vs `CharField`

| Поле | Когда использовать |
|---|---|
| `CharField(max_length=N)` | Короткие строки с фиксированным максимумом (заголовки, имена, коды). |
| `TextField()` | Длинный текст без ограничения длины (описания, посты, статьи). |

`text = models.TextField()` подходит для записей — запись лога может занимать абзацы.

#### `class Meta: verbose_name_plural = 'entries'`

Django автоматически образует множественное число добавлением `s`. `Entry` → `Entrys` — неправильно по-английски. Внутренний класс `Meta` позволяет настроить метаданные модели; `verbose_name_plural = 'entries'` гарантирует, что в админке и автогенерируемых текстах будет «Entries», а не «Entrys».

`Meta` также задаёт сортировку, имена таблиц, абстрактность и прочее.

#### `__str__` — человеческое лицо

```python
def __str__(self):
    return self.text
```

Когда Django нужно показать экземпляр модели — в админке, в сообщениях об ошибках, в `print()` — он вызывает `__str__()`. Без него вы увидите бесполезное `<Topic: Topic object (1)>`. С ним — фактический текст темы.

Для `Entry` вариант `f"{self.text[:50]}..."` обрезает длинные записи до 50 символов превью.

### Использованные методы / концепции

- **ORM Django** через подклассы `models.Model`.
- **Типы полей**: `CharField`, `TextField`, `DateTimeField`.
- **`auto_now_add=True`** для авто-меток времени.
- **`ForeignKey`** для отношений многие-к-одному, с `on_delete=models.CASCADE`.
- **Обратный аксессор `<lowercase_class>_set`**, автогенерируемый.
- **`class Meta`** для метаданных модели (например, `verbose_name_plural`).
- **`__str__`** для человекочитаемого представления.
