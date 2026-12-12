# test_name_function.py

## Section 1: English explanation

### Code

```python
from name_function import get_formatted_name


def test_first_last_name():
    """Do names like 'Janis Joplin' work?"""
    formatted_name = get_formatted_name('janis', 'joplin')
    assert formatted_name == 'Janis Joplin'

def test_first_last_middle_name():
    """Do names like 'Wolfgang Amadeus Mozart' work?"""
    formatted_name = get_formatted_name(
        'wolfgang', 'mozart', 'amadeus')
    assert formatted_name == 'Wolfgang Amadeus Mozart'
```

### Explanation

This file introduces **automated testing** with **pytest** — the de facto standard testing tool in the Python world.

#### How pytest discovers tests

- Files named `test_*.py` or `*_test.py`.
- Functions inside those files whose names start with `test_`.
- That's it — there's no class, no inheritance, no `main`. Just plain Python functions and `assert`.

#### The `assert` statement

`assert <expression>` does nothing if the expression is truthy and raises `AssertionError` if it's falsy. Pytest catches that error, marks the test as failed, and **prints both sides** of the comparison so you can see what went wrong.

#### The two test functions

| Test | What it checks |
|---|---|
| `test_first_last_name` | The simple two-argument case: `'janis'`, `'joplin'` → `'Janis Joplin'`. |
| `test_first_last_middle_name` | The three-argument case (with middle name): `'wolfgang'`, `'mozart'`, `'amadeus'` → `'Wolfgang Amadeus Mozart'`. |

The docstrings are valuable — pytest displays them in verbose mode (`pytest -v`) so the test report reads like a checklist.

#### Running the tests

In a terminal, from inside `chapter_11/`:

```
pytest
```

Sample successful output:

```
============== test session starts ==============
collected 2 items

test_name_function.py ..                   [100%]

=============== 2 passed in 0.01s ===============
```

Each `.` is one passing test. A failure would show `F` and a detailed traceback with the actual vs expected values.

#### Why automated tests matter

- **Fast** — milliseconds, not minutes.
- **Repeatable** — run the same tests after every change.
- **Self-documenting** — the test names describe the contract of the function.
- **Refactor-friendly** — change the implementation and run tests to confirm nothing broke.

### Methods / Concepts used

- **pytest** test discovery (`test_*.py`, `test_*` functions).
- **`assert <expr>`** for verification.
- Importing the function under test.

---

## Раздел 2: Русский перевод

### Код

```python
from name_function import get_formatted_name


def test_first_last_name():
    """Do names like 'Janis Joplin' work?"""
    formatted_name = get_formatted_name('janis', 'joplin')
    assert formatted_name == 'Janis Joplin'

def test_first_last_middle_name():
    """Do names like 'Wolfgang Amadeus Mozart' work?"""
    formatted_name = get_formatted_name(
        'wolfgang', 'mozart', 'amadeus')
    assert formatted_name == 'Wolfgang Amadeus Mozart'
```

### Объяснение

Этот файл вводит **автоматическое тестирование** с помощью **pytest** — стандарта де-факто в мире Python.

#### Как pytest находит тесты

- Файлы с именами `test_*.py` или `*_test.py`.
- Функции внутри таких файлов с именами, начинающимися на `test_`.
- Это всё — никаких классов, наследования, `main`. Просто обычные функции Python и `assert`.

#### Инструкция `assert`

`assert <выражение>` ничего не делает, если выражение истинно, и выбрасывает `AssertionError`, если ложно. Pytest ловит ошибку, отмечает тест как проваленный и **печатает обе стороны** сравнения, чтобы было видно, что пошло не так.

#### Две тестовые функции

| Тест | Что проверяет |
|---|---|
| `test_first_last_name` | Простой случай с двумя аргументами: `'janis'`, `'joplin'` → `'Janis Joplin'`. |
| `test_first_last_middle_name` | Случай с тремя аргументами (с отчеством): `'wolfgang'`, `'mozart'`, `'amadeus'` → `'Wolfgang Amadeus Mozart'`. |

Docstring-и важны — pytest показывает их в подробном режиме (`pytest -v`), и отчёт читается как чек-лист.

#### Запуск тестов

В терминале, находясь в `chapter_11/`:

```
pytest
```

Пример успешного вывода:

```
============== test session starts ==============
collected 2 items

test_name_function.py ..                   [100%]

=============== 2 passed in 0.01s ===============
```

Каждая `.` — один пройденный тест. Провал покажет `F` и подробный трейсбек с фактическими и ожидаемыми значениями.

#### Зачем автоматические тесты

- **Быстро** — миллисекунды, а не минуты.
- **Повторяемо** — запускайте те же тесты после каждого изменения.
- **Самодокументируется** — имена тестов описывают контракт функции.
- **Дружат с рефакторингом** — меняйте реализацию и запускайте тесты, чтобы убедиться, что ничего не сломалось.

### Использованные методы / концепции

- Обнаружение тестов **pytest** (`test_*.py`, функции `test_*`).
- **`assert <выражение>`** для проверки.
- Импорт тестируемой функции.
