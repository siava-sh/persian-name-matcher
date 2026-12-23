
# PersianNameMatcher

A lightweight, offline Python library for fuzzy matching
Persian and Arabic-script personal names.

## Features

- Persian-first normalization
- Arabic character compatibility
- Whitespace and ZWNJ normalization
- Configurable titles
- Reversed name matching
- Partial surname matching
- Fuzzy character comparison
- Confidence-based decisions
- Candidate searching

## Requirements

- Python 3.10+
- RapidFuzz 3.0+

## Installation

```bash
pip install persian-name-matcher
```

## Basic Usage

## Basic Usage

```python
from persian_name_matcher import PersianNameMatcher

matcher = PersianNameMatcher()

result = matcher.compare(
    "سجاد مهرآیین",
    "دکتر سجاد مهرآیین‌فر"
)

print(result.status)
print(result.score)
print(result.reason)

## Project

GitHub: https://github.com/siava-sh/persian-name-matcher

## License

MIT License. See [LICENSE](LICENSE).
