import unittest


class CIFailureProbe(unittest.TestCase):
    def test_intentional_failure(self):
        self.fail("Intentional CI failure validation")
