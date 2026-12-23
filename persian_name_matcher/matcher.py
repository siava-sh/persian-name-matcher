
from dataclasses import dataclass
from rapidfuzz import fuzz

from .config import MatcherConfig
from .normalizer import normalize_name, tokenize_name


@dataclass
class MatchResult:
    name_a: str
    name_b: str
    normalized_a: str
    normalized_b: str
    score: float
    status: str
    matched: bool
    reason: str


class PersianNameMatcher:

    def __init__(self, config=None):
        self.config = config or MatcherConfig()

    def compare(self, name_a, name_b) -> MatchResult:

        a = normalize_name(name_a, self.config.titles)
        b = normalize_name(name_b, self.config.titles)

        if not a or not b:
            return self._result(
                name_a, name_b, a, b, 0,
                "NO MATCH", False, "One or both names are empty."
            )

        if a == b:
            return self._result(
                name_a, name_b, a, b, 100,
                "MATCH", True, "Exact normalized match."
            )
                # Catch spacing differences inside individual name components.
        compact_a = a.replace(" ", "")
        compact_b = b.replace(" ", "")

        if compact_a == compact_b:
            return self._result(
                name_a, name_b, a, b, 100,
                "MATCH", True,
                "Exact match after removing internal spacing differences."
            )

        tokens_a = tokenize_name(name_a, self.config.titles)
        tokens_b = tokenize_name(name_b, self.config.titles)

        # Compare names without depending on word order.
        ratio = fuzz.ratio(a, b)
        token_sort = fuzz.token_sort_ratio(a, b)
        token_set = fuzz.token_set_ratio(a, b)
        partial = fuzz.partial_ratio(a, b)

        score = max(ratio, token_sort, token_set, partial)

        # Determine whether all tokens of the shorter name
        # are present in the longer name.
        shorter = set(tokens_a) if len(tokens_a) <= len(tokens_b) else set(tokens_b)
        longer = set(tokens_b) if len(tokens_a) <= len(tokens_b) else set(tokens_a)

        exact_token_subset = (
            len(shorter) >= 2 and shorter.issubset(longer)
        )

        # A complete two-word-or-longer name appearing in a
        # longer name is strong evidence, but not absolute proof.
        if exact_token_subset:
            score = max(score, 96.0)

        # A single shared word is not enough for automatic matching.
        elif len(shorter) == 1 and shorter.issubset(longer):
            score = min(score, 84.0)

        # Avoid treating short partial strings as reliable matches.
        if min(len(a), len(b)) < 5 and not exact_token_subset:
            score = min(score, 74.0)

        score = round(score, 2)

        if score >= self.config.match_threshold:
            status = "MATCH"
            matched = True
            reason = "High name similarity."

            if exact_token_subset:
                reason = "All components of the shorter name appear in the longer name."

        elif score >= self.config.review_threshold:
            status = "REVIEW"
            matched = False
            reason = "Possible match; manual confirmation recommended."

        else:
            status = "NO MATCH"
            matched = False
            reason = "Insufficient name similarity."

        return self._result(
            name_a, name_b, a, b,
            score, status, matched, reason
        )

    def find_best_match(self, query, candidates):

        results = [
            self.compare(query, candidate)
            for candidate in candidates
        ]

        results.sort(key=lambda result: result.score, reverse=True)

        return results[0] if results else None

    def _result(
        self, name_a, name_b, a, b,
        score, status, matched, reason
    ):
        return MatchResult(
            name_a=name_a,
            name_b=name_b,
            normalized_a=a,
            normalized_b=b,
            score=score,
            status=status,
            matched=matched,
            reason=reason,
        )
