"""Non-writing token tests; run via NetBox manage.py shell."""

import unittest
from unittest.mock import patch

from netbox_docflow.review import (
    REVIEW_MAX_AGE,
    issue_review_token,
    review_digest,
    verified_review_token,
)


class RuntimeReviewTests(unittest.TestCase):
    def setUp(self):
        self.digest = review_digest({"prefix": "192.0.2.0/24"})

    def test_identity_and_original_expiration(self):
        with patch("django.core.signing.time.time", return_value=10000):
            token = issue_review_token(self.digest)
            other = issue_review_token(self.digest)
            original = verified_review_token(token, self.digest)
            self.assertIsNotNone(original)
            self.assertNotEqual(original["id"], verified_review_token(other, self.digest)["id"])
        with patch("django.core.signing.time.time", return_value=10000 + REVIEW_MAX_AGE - 1):
            self.assertEqual(verified_review_token(token, self.digest), original)
        with patch("django.core.signing.time.time", return_value=10000 + REVIEW_MAX_AGE + 1):
            self.assertIsNone(verified_review_token(token, self.digest))

    def test_invalid_or_changed_review(self):
        token = issue_review_token(self.digest)
        self.assertIsNone(verified_review_token(token + "x", self.digest))
        self.assertIsNone(verified_review_token("", self.digest))
        self.assertIsNone(verified_review_token(token, review_digest({"prefix": "192.0.2.0/25"})))


if __name__ == "__main__":
    unittest.main()
