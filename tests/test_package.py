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
        package_paths = (
            "netbox_docflow/__init__.py",
            "netbox_docflow/navigation.py",
            "netbox_docflow/urls.py",
            "netbox_docflow/views.py",
        )

        installed_files = {
            str(path) for path in installed.files or []
        }

        for package_path in package_paths:
            with self.subTest(path=package_path):
                self.assertIn(package_path, installed_files)

                source_path = Path(
                    installed.locate_file(package_path)
                )
                self.assertTrue(source_path.is_file())

                source = source_path.read_text(encoding="utf-8")
                compile(source, str(source_path), "exec")

    def test_installed_template(self):
        installed = distribution("netbox-docflow")
        template_path = (
            "netbox_docflow/templates/netbox_docflow/home.html"
        )

        installed_files = {
            str(path) for path in installed.files or []
        }

        self.assertIn(template_path, installed_files)

        source_path = Path(installed.locate_file(template_path))
        self.assertTrue(source_path.is_file())
        self.assertTrue(source_path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    unittest.main()
