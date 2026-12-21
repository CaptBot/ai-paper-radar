"""utils 工具函数单元测试。"""
import datetime as dt
import unittest

from app.utils import mask_secret, week_start


class MaskSecretTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(mask_secret(None), "")
        self.assertEqual(mask_secret(""), "")
        self.assertEqual(mask_secret("   "), "")

    def test_short_secret_fully_masked(self):
        self.assertEqual(mask_secret("a"), "***")
        self.assertEqual(mask_secret("ab"), "***")
        self.assertEqual(mask_secret("abc1234"), "***")

    def test_long_secret_keeps_head_and_tail(self):
        self.assertEqual(mask_secret("sk-abcdefghij"), "sk-***ghij")
        self.assertEqual(mask_secret("  sk-abcdefghij  "), "sk-***ghij")


class WeekStartTest(unittest.TestCase):
    def test_monday(self):
        self.assertEqual(week_start(dt.date(2026, 12, 21)), dt.date(2026, 12, 21))

    def test_sunday_belongs_to_previous_monday(self):
        self.assertEqual(week_start(dt.date(2026, 12, 20)), dt.date(2026, 12, 14))


if __name__ == "__main__":
    unittest.main()
