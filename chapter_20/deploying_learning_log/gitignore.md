# .gitignore — what to keep out of source control

## Section 1: English explanation

### Code

```text
ll_env/
__pycache__/
*.sqlite3

.DS_Store
```

### Explanation

A small but **vital** file. Each line is a glob pattern — files or directories matching it are **silently ignored** by git: never staged, never committed, never pushed.

#### Why a `.gitignore` matters

The repo should contain the **source code** of your project — and *only* that. Generated files, local databases, virtual environments, and OS junk should stay out:

- **Bloat**: `ll_env/` alone can be hundreds of MB.
- **Reproducibility**: a venv depends on the local OS/Python; another developer's venv will be incompatible. Better to recreate it from `requirements.txt`.
- **Privacy / security**: `.sqlite3` databases may contain real user data — never commit production data, even by accident.
- **Conflicts**: every `.pyc` change would otherwise cause git diffs and merge conflicts.

#### Pattern-by-pattern

| Pattern | Meaning |
|---|---|
| `ll_env/` | The Python virtual environment directory. **Always ignored** — it's machine-specific and rebuildable. |
| `__pycache__/` | Auto-generated Python bytecode caches (`.pyc` files inside `__pycache__/` directories). Pure side effects of running Python. |
| `*.sqlite3` | The local development database. Contains test data only, but shouldn't pollute the repo. (`db.sqlite3` is the default.) |
| `.DS_Store` | macOS Finder metadata files. Created automatically when browsing folders in Finder. Useless to everyone else. |

The blank line and grouping is convention: project-specific patterns at top, OS-specific at bottom.

#### `.gitignore` mechanics

- Patterns are matched relative to the file's directory.
- Trailing `/` matches **directories only**.
- `*` is a glob wildcard (no slashes).
- `!pattern` *unignores* a previously ignored pattern.
- Negation order matters: ignore everything (`*`), then explicitly include with `!`.
- Once a file is **already tracked**, adding it to `.gitignore` does **not** untrack it. Use `git rm --cached <path>` first.

#### Common additions for a Django project

The chapter's file is minimal. A more complete version usually adds:

```text
*.pyc
*.log
.env
*.swp
*.swo
node_modules/
staticfiles/        # collectstatic output (regenerated)
media/              # user uploads (depends on policy)
```

`.env` is especially important — it usually holds local secrets (API keys, dev passwords).

#### Different `.gitignore` files at different levels

You can put `.gitignore` files **in any directory** of the repo. Each applies only within its directory tree. A repo-root `.gitignore` is the most common; subdirectory ones override or refine.

### Methods / Concepts used

- **Glob patterns** (`*`, trailing `/`).
- **Tracked vs untracked** files in git; `.gitignore` only affects untracked.
- **Common Django ignores**: virtualenv, `__pycache__`, local DB, OS files.
- **Hierarchical `.gitignore`** at any directory level.

---

## Раздел 2: Русский перевод

### Код

```text
ll_env/
__pycache__/
*.sqlite3

.DS_Store
```

### Объяснение

Маленький, но **жизненно важный** файл. Каждая строка — glob-паттерн; файлы и директории, которые ему соответствуют, **молча игнорируются** git-ом: не индексируются, не коммитятся, не пушатся.

#### Зачем нужен `.gitignore`

В репозитории должен быть **исходный код** проекта — и *только*. Сгенерированные файлы, локальные БД, virtualenv-ы, мусор ОС должны оставаться вне:

- **Раздувание**: один `ll_env/` может занимать сотни МБ.
- **Воспроизводимость**: venv зависит от ОС/версии Python; venv другого разработчика будет несовместим. Лучше пересоздавать из `requirements.txt`.
- **Приватность / безопасность**: `.sqlite3`-базы могут содержать реальные данные пользователей — никогда не коммитьте продакшен-данные, даже случайно.
- **Конфликты**: каждое изменение `.pyc` иначе вызывало бы git-диффы и merge-конфликты.

#### Паттерн за паттерном

| Паттерн | Значение |
|---|---|
| `ll_env/` | Директория Python virtualenv-а. **Всегда игнорируется** — машинно-зависима и пересоздаваема. |
| `__pycache__/` | Автогенерируемые кэши байткода Python (`.pyc` внутри `__pycache__/`). Чистый побочный эффект запуска. |
| `*.sqlite3` | Локальная dev-БД. Содержит только тестовые данные, но не должна засорять репо. (`db.sqlite3` — дефолт.) |
| `.DS_Store` | Метафайлы Finder в macOS. Создаются автоматически при просмотре папок в Finder. Бесполезны всем остальным. |

Пустая строка и группировка — соглашение: проектные паттерны вверху, ОС-зависимые внизу.

#### Механика `.gitignore`

- Паттерны проверяются относительно директории, где лежит файл.
- Завершающий `/` совпадает **только с директориями**.
- `*` — glob-wildcard (не пересекает слэши).
- `!pattern` *отменяет* ранее проигнорированный паттерн.
- Порядок отрицания важен: сначала игнорировать всё (`*`), потом включить через `!`.
- Если файл **уже отслеживается**, добавление в `.gitignore` **не** удалит его из отслеживания. Сначала `git rm --cached <path>`.

#### Типичные дополнения для Django-проекта

Файл главы минимален. Более полная версия обычно добавляет:

```text
*.pyc
*.log
.env
*.swp
*.swo
node_modules/
staticfiles/        # вывод collectstatic (пересоздаётся)
media/              # пользовательские загрузки (зависит от политики)
```

`.env` особенно важен — обычно держит локальные секреты (ключи API, dev-пароли).

#### Разные `.gitignore` на разных уровнях

`.gitignore` можно класть **в любую директорию** репо. Каждый действует только в своём дереве. Корневой `.gitignore` — самый частый; те, что в поддиректориях, переопределяют или уточняют.

### Использованные методы / концепции

- **Glob-паттерны** (`*`, завершающий `/`).
- **Отслеживаемые vs нет** файлы в git; `.gitignore` влияет только на неотслеживаемые.
- **Типичные Django-ignore**: virtualenv, `__pycache__`, локальная БД, файлы ОС.
- **Иерархический `.gitignore`** на любом уровне.
