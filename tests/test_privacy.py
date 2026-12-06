
import unittest
from app.privacy import mask_pii


class TestPrivacy(unittest.TestCase):

    def test_email(self):
        self.assertEqual(
            mask_pii("Email: john@example.com"),
            "Email: [EMAIL]"
        )

    def test_phone(self):
        self.assertEqual(
            mask_pii("Phone: +77011234567"),
            "Phone: [PHONE]"
        )

    def test_both(self):
        self.assertEqual(
            mask_pii("john@example.com +77011234567"),
            "[EMAIL] [PHONE]"
        )

    def test_normal_text(self):
        self.assertEqual(mask_pii("Hello"), "Hello")


if __name__ == "__main__":
    unittest.main()
