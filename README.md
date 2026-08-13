# quote-machine

Коллекция цитат и инструменты для работы с ней: случайный выбор,
цитата дня, поиск, статистика, загрузка и сохранение из файла.

## Использование

```python
from quote_machine import core, storage

quotes = storage.load()
print(core.random_quote(quotes))
print(core.quote_of_the_day(quotes))
print(core.search(quotes, "жизнь"))
print(core.stats(quotes))
```

Формат файла `data/quotes.txt`: `текст | автор` (автор необязателен,
строки, начинающиеся с `#`, игнорируются).

## Структура

```
quote_machine/
├── core.py       # выбор, поиск, статистика
├── storage.py    # чтение/запись файла цитат
└── search.py     # поиск с подсветкой
data/quotes.txt   # коллекция цитат
tests/            # юнит-тесты
```

## Тесты

```bash
python -m unittest discover -s tests -t .
```