import unittest

from persian_name_matcher import (
    PersianNameMatcher,
    normalize_name,
)


class TestPersianNameMatcher(unittest.TestCase):

    def setUp(self):
        self.matcher = PersianNameMatcher()

    def test_arabic_persian_character_normalization(self):
        result = normalize_name("كيانا صادقي")

        self.assertEqual(result, "کیانا صادقی")

    def test_internal_spacing(self):
        result = self.matcher.compare(
            "امیرحسین رادمنش",
            "امیر حسین رادمنش"
        )

        self.assertEqual(result.status, "MATCH")

    def test_doctor_prefix(self):
        result = self.matcher.compare(
            "کاوه دادخواه",
            "دکتر کاوه دادخواه"
        )

        self.assertEqual(result.status, "MATCH")

    def test_additional_surname(self):
        result = self.matcher.compare(
            "سجاد مهرآیین",
            "دکتر سجاد مهرآیین‌فر"
        )

        self.assertEqual(result.status, "MATCH")

    def test_reversed_name(self):
        result = self.matcher.compare(
            "آوین شریفی",
            "شریفی آوین"
        )

        self.assertEqual(result.status, "MATCH")

    def test_parenthetical_description(self):
        result = self.matcher.compare(
            "سامان نیک‌روش (متخصص قلب و عروق)",
            "دکتر سامان نیک‌روش"
        )

        self.assertEqual(result.status, "MATCH")

    def test_reordered_four_components(self):
        result = self.matcher.compare(
            "فرهمند رادمنش سیده نازنین",
            "سیده نازنین فرهمند رادمنش"
        )

        self.assertEqual(result.status, "MATCH")

    def test_empty_names(self):
        result = self.matcher.compare("", "امیرحسین رادمنش")

        self.assertEqual(result.status, "NO MATCH")

    def test_unrelated_names(self):
        result = self.matcher.compare(
            "امیرحسین رادمنش",
            "آوین شریفی"
        )

        self.assertEqual(result.status, "NO MATCH")

    def test_single_shared_word_is_not_automatic_match(self):
        result = self.matcher.compare(
            "مریم",
            "مریم نیک‌پی"
        )

        self.assertNotEqual(result.status, "MATCH")


if __name__ == "__main__":
    unittest.main(verbosity=2)