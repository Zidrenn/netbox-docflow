"""Regression tests for review identity and snapshot matching."""

import unittest

from netbox_docflow.review import matches_review, new_review_id, review_digest


class ReviewTests(unittest.TestCase):
    def test_digest_stable(self):
        self.assertEqual(review_digest({"a": 1, "b": 2}), review_digest({"b": 2, "a": 1}))

    def test_changed_snapshot(self):
        self.assertNotEqual(review_digest({"prefix": "192.0.2.0/24"}), review_digest({"prefix": "192.0.2.0/25"}))

    def test_independent_reviews(self):
        self.assertNotEqual(new_review_id(), new_review_id())

    def test_matching_review(self):
        digest = review_digest({"user": 1})
        review = {"id": new_review_id(), "digest": digest}
        self.assertTrue(matches_review(review, digest))
        self.assertFalse(matches_review(review, review_digest({"user": 2})))

    def test_malformed_review(self):
        digest = review_digest({})
        for value in (None, "bad", {}, {"id": "bad", "digest": digest}, {"id": new_review_id(), "digest": None}):
            with self.subTest(value=value):
                self.assertFalse(matches_review(value, digest))


if __name__ == "__main__":
    unittest.main()
