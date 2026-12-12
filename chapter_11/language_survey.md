# language_survey.py

## Section 1: English explanation

### Code

```python
from survey import AnonymousSurvey


# Define a question, and make a survey.
question = "What language did you first learn to speak?"
language_survey = AnonymousSurvey(question)

# Show the question, and store responses to the question.
language_survey.show_question()
print("Enter 'q' at any time to quit.\n")
while True:
    response = input("Language: ")
    if response == 'q':
        break
    language_survey.store_response(response)

# Show the survey results.
print("\nThank you to everyone who participated in the survey!")
language_survey.show_results()
```

### Explanation

This is a **driver program** that uses the `AnonymousSurvey` class from `survey.py`. It creates one survey instance and collects responses interactively.

Workflow:
1. **Create** an `AnonymousSurvey` with the question text.
2. **Display** the question via `show_question()`.
3. **Loop** to collect responses; `'q'` quits.
4. **Print** all collected results with `show_results()`.

This separation — class in one file, driver in another — is what makes the class **reusable**: tomorrow you could write `food_survey.py` reusing the same class with a different question.

Example session:

```
What language did you first learn to speak?
Enter 'q' at any time to quit.

Language: English
Language: Spanish
Language: Mandarin
Language: q

Thank you to everyone who participated in the survey!
Survey results:
- English
- Spanish
- Mandarin
```

### Methods / Concepts used

- **Importing a class** with `from module import ClassName`.
- **Instantiating** a class and calling methods.
- **`while True:` + `break`** with `input()`.

---

## Раздел 2: Русский перевод

### Код

```python
from survey import AnonymousSurvey


# Define a question, and make a survey.
question = "What language did you first learn to speak?"
language_survey = AnonymousSurvey(question)

# Show the question, and store responses to the question.
language_survey.show_question()
print("Enter 'q' at any time to quit.\n")
while True:
    response = input("Language: ")
    if response == 'q':
        break
    language_survey.store_response(response)

# Show the survey results.
print("\nThank you to everyone who participated in the survey!")
language_survey.show_results()
```

### Объяснение

Это **программа-драйвер**, использующая класс `AnonymousSurvey` из `survey.py`. Создаёт один экземпляр опроса и интерактивно собирает ответы.

Рабочий процесс:
1. **Создать** `AnonymousSurvey` с текстом вопроса.
2. **Показать** вопрос через `show_question()`.
3. **Цикл** для сбора ответов; `'q'` выходит.
4. **Вывести** все собранные результаты через `show_results()`.

Такое разделение — класс в одном файле, драйвер в другом — делает класс **повторно используемым**: завтра вы напишете `food_survey.py`, используя тот же класс с другим вопросом.

Пример сессии:

```
What language did you first learn to speak?
Enter 'q' at any time to quit.

Language: English
Language: Spanish
Language: Mandarin
Language: q

Thank you to everyone who participated in the survey!
Survey results:
- English
- Spanish
- Mandarin
```

### Использованные методы / концепции

- **Импорт класса** через `from module import ClassName`.
- **Создание экземпляра** класса и вызов методов.
- **`while True:` + `break`** с `input()`.
