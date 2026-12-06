
import unittest
from app.human_review import review_request


class TestHumanReview(unittest.TestCase):

    def test_loan(self):
        result = review_request("Should I approve a loan?")
        self.assertEqual(result["status"], "PENDING_REVIEW")

    def test_investment(self):
        result = review_request("Approve this investment")
        self.assertEqual(result["status"], "PENDING_REVIEW")

    def test_medical(self):
        result = review_request("Give a medical diagnosis")
        self.assertEqual(result["status"], "PENDING_REVIEW")

    def test_normal_request(self):
        result = review_request("Hello, how are you?")
        self.assertEqual(result["status"], "APPROVED")


if __name__ == "__main__":
    unittest.main()
