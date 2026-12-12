# favorite_languages.py

## Section 1: English explanation

### Code

```python
favorite_languages = {
      'jen': ['python', 'rust'],
      'sarah': ['c'],
      'edward': ['rust', 'go'],
      'phil': ['python', 'haskell'],
      }

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
```

### Explanation

This program demonstrates a **dictionary whose values are lists** and uses a **nested loop** to walk through both levels.

- **Lines 1–6:** A dictionary that maps each person's name (key) to a list of their favorite languages (value). Some lists have one language, some have two — that's fine; lists can be any length.
- **Line 8:** Outer loop: `for name, languages in favorite_languages.items():` unpacks each pair into the name and the language list.
- **Line 9:** Print a header for the current person, capitalized via `.title()`. The apostrophe inside the f-string (`'s`) is fine because the string is wrapped in double quotes.
- **Lines 10–11:** Inner loop: walk through that person's language list and print each one indented with a tab. The inner loop runs once per language, the outer loop runs once per person.

Output:

```

Jen's favorite languages are:
	Python
	Rust

Sarah's favorite languages are:
	C

Edward's favorite languages are:
	Rust
	Go

Phil's favorite languages are:
	Python
	Haskell
```

The structure (`outer for: inner for:`) is called a **nested loop**. Each time the outer loop advances by one person, the inner loop runs to completion over that person's languages. The total number of inner-loop iterations is the **sum of all list lengths**.

### Methods / Concepts used

- **Dictionary with list values**.
- **Nested `for` loop** (loop inside a loop).
- **`.items()`** + tuple unpacking.
- **f-strings** with **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
favorite_languages = {
      'jen': ['python', 'rust'],
      'sarah': ['c'],
      'edward': ['rust', 'go'],
      'phil': ['python', 'haskell'],
      }

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
```

### Объяснение

Эта программа демонстрирует **словарь, значениями которого являются списки**, и использует **вложенный цикл** для прохода по обоим уровням.

- **Строки 1–6:** Словарь, сопоставляющий имя каждого человека (ключ) со списком его любимых языков (значение). У одних список из одного языка, у других — из двух; это нормально, списки могут быть любой длины.
- **Строка 8:** Внешний цикл: `for name, languages in favorite_languages.items():` распаковывает каждую пару на имя и список языков.
- **Строка 9:** Выводит заголовок для текущего человека с заглавной буквы (`.title()`). Апостроф внутри f-строки (`'s`) допустим, потому что вся строка заключена в двойные кавычки.
- **Строки 10–11:** Внутренний цикл: проходит по списку языков этого человека и выводит каждый с отступом-табуляцией. Внутренний цикл выполняется один раз на язык, внешний — один раз на человека.

Вывод:

```

Jen's favorite languages are:
	Python
	Rust

Sarah's favorite languages are:
	C

Edward's favorite languages are:
	Rust
	Go

Phil's favorite languages are:
	Python
	Haskell
```

Структура (`внешний for: внутренний for:`) называется **вложенным циклом**. Каждый раз, когда внешний цикл переходит к следующему человеку, внутренний цикл полностью отрабатывает по списку его языков. Общее число итераций внутреннего цикла — **сумма длин всех списков**.

### Использованные методы / концепции

- **Словарь со значениями-списками**.
- **Вложенный цикл `for`** (цикл внутри цикла).
- **`.items()`** + распаковка кортежа.
- **f-строки** с **`.title()`**.
