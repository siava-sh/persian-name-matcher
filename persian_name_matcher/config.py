
from dataclasses import dataclass, field


@dataclass
class MatcherConfig:

    match_threshold: float = 88.0
    review_threshold: float = 75.0

    titles: set[str] = field(default_factory=lambda: {
        "دکتر",
        "دكتر",
        "دکتری",
        "پزشک",
        "مهندس",
        "استاد",
        "doctor",
        "dr",
    })
