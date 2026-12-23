
from persian_name_matcher import PersianNameMatcher

matcher = PersianNameMatcher()

# Compare two individual names.
result = matcher.compare(
    "صفري سجاد",
    "دکتر سجاد صفری فرشچی"
)

print("Status:", result.status)
print("Score:", result.score)
print("Reason:", result.reason)

print("-" * 40)

# Search for the best candidate in a list.
doctor_names = [
    "کیانا صادقی",
    "محمد حسن آزما",
    "دکتر سجاد صفری فرشچی",
    "عبدالوهاب برادران",
]

best = matcher.find_best_match(
    "صفری سجاد",
    doctor_names
)

if best:
    print("Best candidate:", best.name_b)
    print("Score:", best.score)
    print("Status:", best.status)
