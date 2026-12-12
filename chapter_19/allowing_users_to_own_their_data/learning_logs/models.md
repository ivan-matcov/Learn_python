# models.py — Chapter 19 (with ownership)

## Section 1: English explanation

### Code

```python
from django.db import models
from django.contrib.auth.models import User


class Topic(models.Model):
    """A topic the user is learning about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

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

This is the **same `models.py` from Chapter 18 with one crucial new line**:

```python
from django.contrib.auth.models import User
...
owner = models.ForeignKey(User, on_delete=models.CASCADE)
```

#### `User` — Django's built-in user model

`django.contrib.auth.models.User` ships with Django out of the box. It already has fields like `username`, `password` (hashed), `email`, `first_name`, `last_name`, `is_staff`, `date_joined`, etc. By referencing this model, you reuse Django's battle-tested authentication system instead of reinventing user management.

#### `owner = models.ForeignKey(User, on_delete=models.CASCADE)`

This line connects each `Topic` to the `User` who created it — exactly the same pattern as `Entry → Topic` in Chapter 18, but with `User` as the parent.

**Effects of this line:**

1. **Database**: a new column `owner_id` is added to the topic table, holding an integer user ID.
2. **Python**: `topic.owner` returns the `User` object; `request.user.topic_set.all()` returns that user's topics (the auto-generated reverse accessor).
3. **`on_delete=models.CASCADE`**: deleting a user **also deletes all their topics** (and via Topic → Entry CASCADE, all their entries too). This keeps the database clean — no orphaned data.

#### Why only `Topic` has an owner, not `Entry`?

Because each `Entry` already has a `topic` link, and each `Topic` has an `owner`. So `entry.topic.owner` gives you the entry's owner indirectly. There's no need to duplicate the relationship.

This is **good schema design**: store each piece of information in exactly one place. (See `views.py` — the `edit_entry` view uses `entry.topic.owner` to enforce permissions.)

#### Migration

Adding a non-nullable foreign key to an existing table requires a **one-time migration step** the chapter walks you through:

1. Run `python manage.py makemigrations learning_logs`. Django detects the new field.
2. Django asks "you're adding a field without a default — what should existing rows get?" → choose option 1 (provide a default once).
3. Type `1` (the user ID of an existing superuser).
4. Apply with `python manage.py migrate`. All pre-existing topics now belong to user 1.

This same migration is captured in `migrations/0003_topic_owner.py` (auto-generated).

### Methods / Concepts used

- **`from django.contrib.auth.models import User`** — Django's built-in auth user model.
- **`ForeignKey(User, on_delete=models.CASCADE)`** — many-to-one relationship to users; cascade-delete.
- **Schema design**: indirect relationships (`entry.topic.owner`) avoid duplication.
- **One-time data migration** via `makemigrations`/`migrate` to backfill a default owner.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Это **тот же `models.py` из главы 18 с одной критически важной новой строкой**:

```python
from django.contrib.auth.models import User
...
owner = models.ForeignKey(User, on_delete=models.CASCADE)
```

#### `User` — встроенная модель пользователя Django

`django.contrib.auth.models.User` поставляется с Django из коробки. У неё уже есть поля `username`, `password` (хэшированный), `email`, `first_name`, `last_name`, `is_staff`, `date_joined` и другие. Ссылаясь на эту модель, вы переиспользуете проверенную временем систему аутентификации Django вместо изобретения собственной.

#### `owner = models.ForeignKey(User, on_delete=models.CASCADE)`

Эта строка связывает каждый `Topic` с `User`-ом, который его создал, — тот же паттерн, что `Entry → Topic` в главе 18, но с `User` в роли родителя.

**Эффекты строки:**

1. **БД**: в таблицу тем добавляется новая колонка `owner_id`, хранящая целочисленный ID пользователя.
2. **Python**: `topic.owner` возвращает объект `User`; `request.user.topic_set.all()` возвращает темы этого пользователя (автогенерируемый обратный аксессор).
3. **`on_delete=models.CASCADE`**: удаление пользователя **также удаляет все его темы** (а через CASCADE Topic → Entry — и все его записи). БД остаётся чистой, без «висящих» данных.

#### Почему `owner` есть только у `Topic`, а не у `Entry`?

Потому что у каждого `Entry` уже есть ссылка на `topic`, а у каждого `Topic` есть `owner`. Значит, `entry.topic.owner` даёт владельца записи косвенно. Дублировать связь не нужно.

Это **хороший дизайн схемы**: каждый факт хранится ровно в одном месте. (Смотри `views.py` — вью `edit_entry` проверяет права через `entry.topic.owner`.)

#### Миграция

Добавление NOT NULL внешнего ключа в существующую таблицу требует **одноразовой миграции**, которую глава проводит:

1. `python manage.py makemigrations learning_logs`. Django видит новое поле.
2. Django спрашивает: «Вы добавляете поле без дефолта — что подставить существующим строкам?» → выберите вариант 1 (задать дефолт один раз).
3. Введите `1` (ID существующего суперпользователя).
4. Примените `python manage.py migrate`. Все ранее существующие темы теперь принадлежат пользователю 1.

Эта миграция запечатлена в `migrations/0003_topic_owner.py` (автогенерируется).

### Использованные методы / концепции

- **`from django.contrib.auth.models import User`** — встроенная модель пользователя Django.
- **`ForeignKey(User, on_delete=models.CASCADE)`** — многие-к-одному с каскадным удалением.
- **Дизайн схемы**: косвенные связи (`entry.topic.owner`) убирают дубли.
- **Одноразовая миграция данных** через `makemigrations`/`migrate` для backfill владельца.
