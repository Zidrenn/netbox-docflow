"""Standalone checks for the installed NetBox DocFlow distribution."""

import importlib
import unittest
from importlib.metadata import distribution
from pathlib import Path


class PackageTests(unittest.TestCase):
    """Check the installed package without requiring Django or NetBox."""

    def test_distribution_metadata(self):
        metadata = distribution("netbox-docflow").metadata
        self.assertEqual(metadata["Name"], "netbox-docflow")
        self.assertRegex(metadata["Version"], r"^\d+\.\d+\.\d+(?:[a-zA-Z0-9.+-]*)$")
        self.assertEqual(
            {constraint.strip() for constraint in metadata["Requires-Python"].split(",")},
            {">=3.12", "<3.13"},
        )
        self.assertEqual(metadata["License-Expression"], "MIT")
        self.assertFalse(metadata.get_all("Requires-Dist", []))

    def test_import_uses_installed_distribution(self):
        installed = distribution("netbox-docflow")
        package = importlib.import_module("netbox_docflow")
        expected = installed.locate_file("netbox_docflow/__init__.py")
        self.assertEqual(Path(package.__file__).resolve(), Path(expected).resolve())
        self.assertTrue(
            any(str(path) == "netbox_docflow/__init__.py" for path in installed.files or [])
        )


if __name__ == "__main__":
    unittest.main()
