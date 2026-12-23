
from .matcher import PersianNameMatcher, MatchResult
from .config import MatcherConfig
from .normalizer import normalize_name, tokenize_name

__version__ = "0.1.0"

__all__ = [
    "PersianNameMatcher",
    "MatchResult",
    "MatcherConfig",
    "normalize_name",
    "tokenize_name",
]
