"""Standalone tests for strict CIDR input; no NetBox database required."""

import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "docflow_validation", Path(__file__).resolve().parents[1] / "netbox_docflow" / "validation.py"
)
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)


class StrictCIDRTests(unittest.TestCase):
    def test_valid(self):
        for value, expected in (
            ("192.0.2.0/24", "192.0.2.0/24"),
            ("192.0.2.1/32", "192.0.2.1/32"),
            ("2001:0db8::/32", "2001:db8::/32"),
            ("2001:db8::1/128", "2001:db8::1/128"),
        ):
            with self.subTest(value=value):
                self.assertEqual(validation.strict_cidr(value), expected)

    def test_invalid(self):
        for value in (
            "192.168.1.1/24", "2001:db8::1/64", "192.0.2.1",
            "192.0.2.0/255.255.255.0", "192.0.2.0/33", "::/129",
            "0.0.0.0/0", "::/0", "fe80::%eth0/64", "invalid",
        ):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validation.strict_cidr(value)
