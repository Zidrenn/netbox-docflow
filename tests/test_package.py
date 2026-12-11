
"""Standalone checks for the installed NetBox DocFlow distribution."""

import unittest
from importlib.metadata import distribution
from pathlib import Path


class PackageTests(unittest.TestCase):
    """Check package metadata and source without requiring NetBox."""

    def test_distribution_metadata(self):
        metadata = distribution("netbox-docflow").metadata
        self.assertEqual(metadata["Name"], "netbox-docflow")
        self.assertRegex(
            metadata["Version"],
            r"^\d+\.\d+\.\d+(?:[a-zA-Z0-9.+-]*)$",
        )
        self.assertEqual(
            {
                constraint.strip()
                for constraint in metadata["Requires-Python"].split(",")
            },
            {">=3.12", "<3.13"},
        )
        self.assertEqual(metadata["License-Expression"], "MIT")
        self.assertFalse(metadata.get_all("Requires-Dist", []))

    def test_installed_package_source(self):
        installed = distribution("netbox-docflow")
        package_path = "netbox_docflow/__init__.py"

        self.assertTrue(
            any(
                str(path) == package_path
                for path in installed.files or []
            )
        )

        source_path = Path(installed.locate_file(package_path))
        self.assertTrue(source_path.is_file())

        source = source_path.read_text(encoding="utf-8")
        compile(source, str(source_path), "exec")


if __name__ == "__main__":
    unittest.main()
