
import re
import unicodedata


# Arabic and Persian character equivalents.
CHARACTER_MAP = str.maketrans({
    "ي": "ی",
    "ى": "ی",
    "ك": "ک",
    "ة": "ه",
    "ۀ": "ه",
    "ؤ": "و",
    "ئ": "ی",
    "إ": "ا",
    "أ": "ا",
    "ٱ": "ا",
})


# Characters that should not affect name comparison.
DIACRITICS = re.compile(r"[\u064B-\u065F\u0670]")
TATWEEL = "\u0640"

# Invisible directional and formatting characters.
INVISIBLE = re.compile(
    r"[\u200B-\u200F\u202A-\u202E\u2060\uFEFF]"
)

# Parenthetical descriptions, such as medical specialties.
PARENTHESES = re.compile(r"[\(\（].*?[\)\）]")

# Punctuation and separators.
PUNCTUATION = re.compile(r"[^\w\s]", re.UNICODE)

# Common professional titles.
DEFAULT_TITLES = {
    "دکتر",
    "دكتر",
    "پزشک",
    "مهندس",
    "استاد",
    "حاج",
    "سید",
    "سیده",
}


def normalize_name(name: str, titles=None) -> str:
    """
    Standardize a Persian/Arabic-script personal name.

    This function does not perform fuzzy matching.
    It only cleans the input so that comparison becomes reliable.
    """

    if name is None:
        return ""

    name = str(name).strip().lower()

    if not name:
        return ""

    # Unicode normalization.
    name = unicodedata.normalize("NFKC", name)

    # Standardize Arabic/Persian characters.
    name = name.translate(CHARACTER_MAP)

    # Remove pronunciation marks and decorative elongation.
    name = DIACRITICS.sub("", name)
    name = name.replace(TATWEEL, "")

    # Remove invisible Unicode formatting characters.
    name = INVISIBLE.sub("", name)

    # Remove descriptions inside parentheses.
    name = PARENTHESES.sub(" ", name)

    # Treat ZWNJ and other whitespace as normal spaces.
    name = re.sub(r"\s+", " ", name.replace("\u200c", " "))

    # Remove punctuation.
    name = PUNCTUATION.sub(" ", name)

    # Normalize spacing again.
    name = " ".join(name.split())

    # Remove configured titles from the beginning.
    configured_titles = DEFAULT_TITLES if titles is None else set(titles)

    tokens = name.split()

    while tokens and tokens[0] in configured_titles:
        tokens.pop(0)

    return " ".join(tokens)


def tokenize_name(name: str, titles=None) -> list[str]:
    """Return normalized name components."""

    normalized = normalize_name(name, titles=titles)

    if not normalized:
        return []

    return normalized.split()
