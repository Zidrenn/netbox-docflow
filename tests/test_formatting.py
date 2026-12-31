"""Standalone tests for VLAN ID range presentation."""

import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace

spec = importlib.util.spec_from_file_location(
    "docflow_formatting",
    Path(__file__).resolve().parents[1] / "netbox_docflow" / "formatting.py",
)
formatting = importlib.util.module_from_spec(spec)
spec.loader.exec_module(formatting)


def interval(lower, upper, lower_inc=True, upper_inc=False):
    return SimpleNamespace(
        lower=lower,
        upper=upper,
        lower_inc=lower_inc,
        upper_inc=upper_inc,
    )


class VLANIDRangeFormattingTests(unittest.TestCase):
    def test_single_vlan(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges([interval(100, 101)]),
            "100",
        )

    def test_single_range(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges([interval(100, 201)]),
            "100-200",
        )

    def test_multiple_ranges(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges(
                [
                    interval(100, 201),
                    interval(300, 401),
                ]
            ),
            "100-200, 300-400",
        )

    def test_mixed_ranges(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges(
                [
                    interval(100, 201),
                    interval(250, 251),
                    interval(300, 401),
                ]
            ),
            "100-200, 250, 300-400",
        )

    def test_full_vlan_range(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges([interval(1, 4095)]),
            "1-4094",
        )

    def test_inclusive_upper_bound(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges(
                [
                    interval(100, 200, upper_inc=True),
                ]
            ),
            "100-200",
        )

    def test_exclusive_lower_bound(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges(
                [
                    interval(99, 201, lower_inc=False),
                ]
            ),
            "100-200",
        )

    def test_empty_ranges(self):
        self.assertEqual(
            formatting.format_vlan_id_ranges([]),
            "",
        )

    def test_missing_ranges(self):
        self.assertIsNone(
            formatting.format_vlan_id_ranges(None),
        )
