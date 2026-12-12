# survey.py

## Section 1: English explanation

### Code

```python
class AnonymousSurvey:
    """Collect anonymous answers to a survey question."""

    def __init__(self, question):
        """Store a question, and prepare to store responses."""
        self.question = question
        self.responses = []

    def show_question(self):
        """Show the survey question."""
        print(self.question)

    def store_response(self, new_response):
        """Store a single response to the survey."""
        self.responses.append(new_response)
        
    def show_results(self):
        """Show all the responses that have been given."""
        print("Survey results:")
        for response in self.responses:
            print(f"- {response}")
```

### Explanation

This is a small **class** that demonstrates how to test object-oriented code. It models a one-question anonymous survey.

#### State (attributes)

- `self.question` — the question text.
- `self.responses` — a list, **initialized empty** in `__init__`. This is the right place: every new `AnonymousSurvey` instance gets its **own** list.

#### Behavior (methods)

| Method | What it does |
|---|---|
| `show_question()` | Print the question. |
| `store_response(new_response)` | Append the response to the list. |
| `show_results()` | Print every stored response, one per line, prefixed with `- `. |

#### Why a class instead of a function?

A class lets the survey **carry state between calls** — every response gets remembered without the caller having to manage a list. The `language_survey.py` driver uses one instance to collect many answers.

This file is also designed to be **easily testable**: the methods all have small, obvious contracts (store something, then check it's there). The next file, `test_survey.py`, exercises that.

### Methods / Concepts used

- **Class** with `__init__`, instance attributes, instance methods.
- **List as state** populated by a setter-like method (`store_response`).
- Docstrings on the class and on every method.

---

## Раздел 2: Русский перевод

### Код

```python
class AnonymousSurvey:
    """Collect anonymous answers to a survey question."""

    def __init__(self, question):
        """Store a question, and prepare to store responses."""
        self.question = question
        self.responses = []

    def show_question(self):
        """Show the survey question."""
        print(self.question)

    def store_response(self, new_response):
        """Store a single response to the survey."""
        self.responses.append(new_response)
        
    def show_results(self):
        """Show all the responses that have been given."""
        print("Survey results:")
        for response in self.responses:
            print(f"- {response}")
```

### Объяснение

Это небольшой **класс**, демонстрирующий, как тестировать объектно-ориентированный код. Моделирует анонимный опрос с одним вопросом.

#### Состояние (атрибуты)

- `self.question` — текст вопроса.
- `self.responses` — список, **инициализируется пустым** в `__init__`. Это правильное место: каждый новый экземпляр `AnonymousSurvey` получает **свой** список.

#### Поведение (методы)

| Метод | Что делает |
|---|---|
| `show_question()` | Печатает вопрос. |
| `store_response(new_response)` | Добавляет ответ в список. |
| `show_results()` | Печатает все сохранённые ответы, по одному на строку, с префиксом `- `. |

#### Почему класс, а не функция?

Класс позволяет опросу **сохранять состояние между вызовами** — каждый ответ запоминается без того, чтобы вызывающий код управлял списком сам. Драйвер `language_survey.py` использует один экземпляр для сбора многих ответов.

Этот файл также **легко тестируется**: все методы имеют простые контракты (сохрани что-то, потом проверь, что оно там). Следующий файл, `test_survey.py`, как раз это и делает.

### Использованные методы / концепции

- **Класс** с `__init__`, атрибутами экземпляра, методами экземпляра.
- **Список как состояние**, заполняемое сеттер-подобным методом (`store_response`).
- Docstring-и на классе и на каждом методе.
