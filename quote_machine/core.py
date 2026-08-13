"""Основная логика: парсинг, случайный выбор, цитата дня, статистика."""

import random
import time


def parse_quote(line):
    """Разбирает строку 'текст | автор' в кортеж (text, author).

    Пустые строки и комментарии (#) возвращают None.
    """
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    if "|" in line:
        text, author = line.rsplit("|", 1)
        return text.strip(), author.strip()
    return line, None


def random_quote(quotes, seed=None):
    """Случайная цитата из коллекции."""
    if not quotes:
        raise ValueError("список цитат пуст")
    return random.Random(seed).choice(quotes)


def quote_of_the_day(quotes, day_key=None):
    """Цитата дня: одинаковая для всех в течение суток."""
    if day_key is None:
        day_key = time.strftime("%Y-%m-%d")
    return random_quote(quotes, seed=day_key)


def stats(quotes):
    """Статистика по коллекции: всего, с автором, самая длинная."""
    total = len(quotes)
    with_author = sum(1 for _, author in quotes if author)
    longest = max((len(text) for text, _ in quotes), default=0)
    return {"total": total, "with_author": with_author, "longest": longest}