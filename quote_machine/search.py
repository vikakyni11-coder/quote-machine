"""Поиск по коллекции цитат с подсветкой совпадений."""

from .core import parse_quote


def search(quotes, needle):
    """Ищет цитаты по подстроке (без учёта регистра) в тексте и авторе."""
    needle = needle.lower().strip()
    hits = []
    for text, author in quotes:
        haystack = text.lower()
        if author:
            haystack += " " + author.lower()
        if needle and needle in haystack:
            hits.append((text, author))
    return hits


def highlight(quote, needle):
    """Возвращает текст цитаты с подсвеченным совпадением (ANSI)."""
    text, author = quote
    needle = needle.lower()
    start = text.lower().find(needle)
    if start == -1 or not needle:
        return text
    end = start + len(needle)
    highlighted = f"{text[:start]}[{text[start:end]}]{text[end:]}"
    if author:
        highlighted += f" — {author}"
    return highlighted