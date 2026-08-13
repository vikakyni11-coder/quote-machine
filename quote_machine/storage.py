"""Загрузка и сохранение коллекции цитат в текстовый файл."""

import os

from .core import parse_quote

DEFAULT_DATA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "quotes.txt",
)


def load(path=DEFAULT_DATA):
    """Читает файл цитат, пропуская пустые строки и комментарии."""
    quotes = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            parsed = parse_quote(line)
            if parsed:
                quotes.append(parsed)
    return quotes


def save(quotes, path=DEFAULT_DATA):
    """Записывает коллекцию в файл."""
    lines = []
    for text, author in quotes:
        lines.append(f"{text} | {author}" if author else text)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def append_quote(text, author=None, path=DEFAULT_DATA):
    """Добавляет одну цитату в конец файла."""
    line = f"{text} | {author}" if author else text
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(line + "\n")