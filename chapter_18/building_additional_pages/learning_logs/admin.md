# admin.py

## Section 1: English explanation

### Code

```python
from django.contrib import admin

from .models import Topic, Entry


admin.site.register(Topic)
admin.site.register(Entry)
```

### Explanation

A tiny but essential file. **Two `register` calls — and you get a complete database admin website for free.**

#### What is the Django admin?

Django ships with a powerful, automatic admin interface at `/admin/`. After running `python manage.py createsuperuser` and creating an account, you can log in and:

- View all rows of every registered table.
- Add, edit, and delete entries through forms.
- Search and filter records.
- Manage user accounts and permissions.

For a project this size, you'd otherwise need hundreds of lines of CRUD code. Django writes them for you — you just need to **opt-in** by registering each model.

#### `from .models import Topic, Entry`

The `.` is **relative import notation** — "from the same package as this file." Inside the `learning_logs/` directory:
- `learning_logs/models.py` defines `Topic` and `Entry`.
- `learning_logs/admin.py` imports them with `from .models import ...`.

You'd use absolute imports (`from learning_logs.models import ...`) outside this app.

#### `admin.site.register(Model)`

Each `register()` call tells Django: "add this model to the admin interface." Two lines = two new sections (Topics, Entries) at `/admin/`.

#### Customizing the admin (optional, advanced)

This file is the simplest possible. In bigger projects, you'd often write:

```python
class TopicAdmin(admin.ModelAdmin):
    list_display = ('text', 'date_added')
    search_fields = ('text',)
    ordering = ('-date_added',)

admin.site.register(Topic, TopicAdmin)
```

…to control which columns show in the list view, what's searchable, default ordering, etc. But for *Learning Log* the auto-generated defaults are perfect.

### Methods / Concepts used

- **`django.contrib.admin`** — Django's auto-admin app.
- **Relative import** with `.` for sibling modules.
- **`admin.site.register(Model)`** — opt-in to the admin.

---

## Раздел 2: Русский перевод

### Код

```python
from django.contrib import admin

from .models import Topic, Entry


admin.site.register(Topic)
admin.site.register(Entry)
```

### Объяснение

Маленький, но важный файл. **Два вызова `register` — и вы бесплатно получаете полноценный админ-сайт для БД.**

#### Что такое админка Django

Django поставляется с мощным автоматическим интерфейсом администратора на `/admin/`. После `python manage.py createsuperuser` и создания учётной записи вы можете залогиниться и:

- Видеть все строки каждой зарегистрированной таблицы.
- Добавлять, редактировать, удалять записи через формы.
- Искать и фильтровать записи.
- Управлять учётными записями пользователей и правами.

Для проекта такого размера обычно требуется сотни строк CRUD-кода. Django пишет их за вас — нужно лишь **включить** каждую модель регистрацией.

#### `from .models import Topic, Entry`

Точка `.` — **запись относительного импорта**: «из того же пакета, что и этот файл». Внутри директории `learning_logs/`:
- `learning_logs/models.py` определяет `Topic` и `Entry`.
- `learning_logs/admin.py` импортирует их через `from .models import ...`.

Вне этого приложения использовался бы абсолютный импорт (`from learning_logs.models import ...`).

#### `admin.site.register(Model)`

Каждый вызов `register()` говорит Django: «добавь эту модель в админку». Две строки = два новых раздела (Topics, Entries) на `/admin/`.

#### Кастомизация админки (опционально, продвинутый уровень)

Этот файл — простейший. В больших проектах часто пишут:

```python
class TopicAdmin(admin.ModelAdmin):
    list_display = ('text', 'date_added')
    search_fields = ('text',)
    ordering = ('-date_added',)

admin.site.register(Topic, TopicAdmin)
```

…чтобы управлять колонками в списке, поиском, сортировкой и т.д. Но для *Learning Log* автодефолтов достаточно.

### Использованные методы / концепции

- **`django.contrib.admin`** — авто-админка Django.
- **Относительный импорт** через `.` для соседних модулей.
- **`admin.site.register(Model)`** — включение модели в админку.
