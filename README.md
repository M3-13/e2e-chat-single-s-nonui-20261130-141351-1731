# textutils

`textutils` ist eine kleine, eigenständige Python-Bibliothek mit fünf voneinander unabhängigen String-Hilfsfunktionen: `slugify`, `truncate`, `word_count`, `is_palindrome` und `reverse_words`. Sie hat keine Laufzeitabhängigkeiten (nur die Standardbibliothek), keine Oberfläche, keinen Dienst und keine Datenhaltung.

## Tech-Stack

- Python 3.11 oder neuer
- Packaging: `pyproject.toml` (src-Layout, setuptools)
- Tests: pytest
- Lint: ruff
- Laufzeitabhängigkeiten: keine

## Installation

```bash
pip install -e .
```

Für die Entwicklung (pytest und ruff):

```bash
pip install -e ".[dev]"
```

## Tests und Lint

```bash
pytest
ruff check
```

## Verwendung

```python
from textutils import slugify, truncate, word_count, is_palindrome, reverse_words
```

Alle fünf Funktionen lösen einen `TypeError` aus, sobald `text` kein `str` ist – noch vor jeder weiteren Verarbeitung.

### `slugify(text: str) -> str`

Wandelt Text in einen Slug um, der nur aus den Zeichen `[a-z0-9-]` besteht und ohne weitere Maskierung in URLs und Dateinamen verwendbar ist. Der Text wird in Kleinbuchstaben umgewandelt, `ä`/`ö`/`ü`/`ß` werden zu `ae`/`oe`/`ue`/`ss`, übrige Akzente werden entfernt (NFKD, ASCII). Jede Folge von Zeichen außerhalb von `[a-z0-9]` wird zu einem einzelnen Bindestrich; führende und abschließende Bindestriche entfallen. Leere Eingaben oder reine Sonderzeichen ergeben `''`.

```python
slugify("  Grüße aus Köln  ")  # 'gruesse-aus-koeln'
```

### `truncate(text: str, max_len: int, suffix: str = '...') -> str`

Kürzt `text` auf höchstens `max_len` Zeichen. Ist der Text kürzer oder gleich lang, bleibt er unverändert. Andernfalls wird er so gekürzt, dass Text samt `suffix` genau `max_len` Zeichen lang ist; ist `max_len` kleiner als das Suffix, wird das Ergebnis auf `max_len` Zeichen begrenzt. Ein Nicht-`int`-`max_len` (auch `bool`) löst `TypeError` aus, ein negatives `max_len` `ValueError`.

```python
truncate("Hello World", 8)  # 'Hello...'
```

### `word_count(text: str) -> int`

Zählt die durch Whitespace (Leerzeichen, Tabulatoren, Zeilenumbrüche) getrennten Wörter. Leere oder nur aus Whitespace bestehende Texte ergeben `0`.

```python
word_count("one two  three")  # 3
```

### `is_palindrome(text: str) -> bool`

Prüft, ob der Text vorwärts und rückwärts gleich gelesen wird. Groß-/Kleinschreibung sowie Leer- und Satzzeichen werden ignoriert; der leere Text ist ein Palindrom.

```python
is_palindrome("A man, a plan, a canal: Panama")  # True
```

### `reverse_words(text: str) -> str`

Kehrt die Reihenfolge der Wörter um. Mehrfacher Whitespace sowie führender und abschließender Whitespace entfallen; die Wörter werden mit einem einzelnen Leerzeichen verbunden.

```python
reverse_words("  a   b ")  # 'b a'
```

## Funktionen

- `slugify` – URL- und dateinamensichere Slugs
- `truncate` – Text auf eine Maximallänge kürzen
- `word_count` – Wörter zählen
- `is_palindrome` – Palindrom-Prüfung
- `reverse_words` – Wortreihenfolge umkehren
