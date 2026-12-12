# requirements.txt — pinned dependencies

## Section 1: English explanation

### Code

```text
asgiref==3.5.2
beautifulsoup4==4.11.1
Django==4.1b1
django-bootstrap5==21.3
platformshconfig==2.4.0
soupsieve==2.3.2.post1
sqlparse==0.4.2
```

### Explanation

The classic Python **dependencies manifest**. Each line is one package the project needs, with an exact version after `==`.

#### Why pin versions?

Pinning (`Django==4.1b1` not just `Django`) gives you **reproducibility**:

- Today, both you and your teammate run `pip install -r requirements.txt` and get **identical** package versions.
- Six months from now, when Django 5.0 ships with breaking changes, your project still installs Django 4.1b1 — your code keeps working.
- The CI server, your laptop, the production host — all converge to the same versions.

Without pins, every install is a roll of the dice depending on PyPI's current "latest."

#### Direct vs transitive dependencies

The chapter manually picks the **direct** dependencies (the ones it imports). The file also lists **transitive** dependencies — packages that those direct ones depend on:

| Package | Why it's here |
|---|---|
| `Django` | The framework — direct. |
| `django-bootstrap5` | Bootstrap 5 form rendering — direct (in `INSTALLED_APPS`). |
| `platformshconfig` | Platform.sh helper — direct (imported in `settings.py`). |
| `asgiref` | Async support library — transitive of Django. |
| `sqlparse` | SQL parser — transitive of Django. |
| `beautifulsoup4`, `soupsieve` | HTML parsing — transitive of `django-bootstrap5`. |

You typically generate this file with `pip freeze > requirements.txt` after installing the direct deps. `pip freeze` dumps everything in your venv with exact versions — the simplest way to capture an installable snapshot.

#### How it's used

Locally, you'd run:

```bash
python -m venv ll_env
source ll_env/bin/activate     # or ll_env\Scripts\activate on Windows
pip install -r requirements.txt
```

Or on Platform.sh, the `.platform.app.yaml` `build` hook does it for you:

```yaml
hooks:
    build: |
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
```

#### Modern alternatives

Newer projects sometimes use **`pyproject.toml`** with **Poetry**, **uv**, or **PDM** instead — they offer lockfiles separate from manifest files, and resolve dependency trees more rigorously. The `requirements.txt` format is older but still **universal** and **deployment-target friendly** (every Python host knows it).

### Methods / Concepts used

- **Pinned versions** (`==`) for reproducibility.
- **`pip freeze`** to capture an installed environment.
- **Direct vs transitive** dependencies in one flat file.
- **`pip install -r requirements.txt`** as the install command.

---

## Раздел 2: Русский перевод

### Код

```text
asgiref==3.5.2
beautifulsoup4==4.11.1
Django==4.1b1
django-bootstrap5==21.3
platformshconfig==2.4.0
soupsieve==2.3.2.post1
sqlparse==0.4.2
```

### Объяснение

Классический **манифест зависимостей** Python. Каждая строка — один нужный проекту пакет с точной версией после `==`.

#### Зачем фиксировать версии

Пиннинг (`Django==4.1b1`, а не просто `Django`) даёт **воспроизводимость**:

- Сегодня вы и коллега запускаете `pip install -r requirements.txt` и получаете **идентичные** версии.
- Через полгода, когда выйдет Django 5.0 с ломающими изменениями, проект всё равно поставит Django 4.1b1 — код продолжит работать.
- CI-сервер, ваш ноутбук, продакшен-хост — все сходятся к одним и тем же версиям.

Без пиннинга каждая установка — лотерея текущего «последнего» на PyPI.

#### Прямые vs транзитивные зависимости

Глава вручную выбирает **прямые** зависимости (те, что импортируются). В файле также перечислены **транзитивные** — пакеты, от которых зависят прямые:

| Пакет | Зачем он здесь |
|---|---|
| `Django` | Сам фреймворк — прямая. |
| `django-bootstrap5` | Рендеринг форм Bootstrap 5 — прямая (в `INSTALLED_APPS`). |
| `platformshconfig` | Хелпер Platform.sh — прямая (импорт в `settings.py`). |
| `asgiref` | Async-библиотека — транзитивная от Django. |
| `sqlparse` | Парсер SQL — транзитивный от Django. |
| `beautifulsoup4`, `soupsieve` | Парсинг HTML — транзитивные от `django-bootstrap5`. |

Этот файл обычно генерируют через `pip freeze > requirements.txt` после установки прямых зависимостей. `pip freeze` сбрасывает всё из venv с точными версиями — простейший способ зафиксировать снапшот.

#### Как используется

Локально:

```bash
python -m venv ll_env
source ll_env/bin/activate     # или ll_env\Scripts\activate в Windows
pip install -r requirements.txt
```

На Platform.sh это делает hook `build` из `.platform.app.yaml`:

```yaml
hooks:
    build: |
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
```

#### Современные альтернативы

В новых проектах иногда используют **`pyproject.toml`** с **Poetry**, **uv** или **PDM** — у них отдельные lock-файлы и более строгое разрешение дерева зависимостей. Формат `requirements.txt` старее, но всё ещё **универсален** и **дружелюбен к любым хостингам**.

### Использованные методы / концепции

- **Фиксированные версии** (`==`) для воспроизводимости.
- **`pip freeze`** для захвата установленного окружения.
- **Прямые vs транзитивные** зависимости в одном плоском файле.
- **`pip install -r requirements.txt`** как команда установки.
