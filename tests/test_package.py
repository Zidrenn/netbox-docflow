
"""Standalone checks for the installed NetBox DocFlow distribution."""

import gettext
import unittest
from importlib.metadata import distribution
from pathlib import Path


SOURCE_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = SOURCE_ROOT / "netbox_docflow"


class PackageTests(unittest.TestCase):
    """Check package metadata and resources without requiring NetBox."""

    def setUp(self):
        self.installed = distribution("netbox-docflow")
        self.installed_files = {
            path.as_posix() for path in self.installed.files or []
        }

    def assert_installed_resource(self, source_path):
        relative_path = source_path.relative_to(SOURCE_ROOT).as_posix()

        self.assertIn(relative_path, self.installed_files)

        installed_path = Path(
            self.installed.locate_file(relative_path)
        )

        self.assertTrue(installed_path.is_file())
        self.assertEqual(
            source_path.read_bytes(),
            installed_path.read_bytes(),
        )

        return installed_path

    def test_distribution_metadata(self):
        metadata = self.installed.metadata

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
        sources = sorted(PACKAGE_ROOT.rglob("*.py"))
        self.assertTrue(sources)

        for source in sources:
            with self.subTest(path=source):
                installed = self.assert_installed_resource(source)
                compile(
                    installed.read_bytes(),
                    str(installed),
                    "exec",
                )

    def test_installed_templates(self):
        templates = sorted(
            (PACKAGE_ROOT / "templates").rglob("*.html")
        )
        self.assertTrue(templates)

        for source in templates:
            with self.subTest(path=source):
                installed = self.assert_installed_resource(source)
                self.assertTrue(
                    installed.read_text(encoding="utf-8").strip()
                )

    def test_installed_translations(self):
        locale_root = PACKAGE_ROOT / "locale"
        catalogs = sorted(locale_root.glob("*/LC_MESSAGES/django.po"))
        compiled = sorted(locale_root.glob("*/LC_MESSAGES/django.mo"))

        self.assertTrue(catalogs)
        self.assertEqual(
            {path.with_suffix(".mo") for path in catalogs},
            set(compiled),
        )

        for source in catalogs:
            with self.subTest(path=source):
                installed = self.assert_installed_resource(source)
                self.assertTrue(
                    installed.read_text(encoding="utf-8").strip()
                )

                compiled_path = self.assert_installed_resource(
                    source.with_suffix(".mo")
                )

                with compiled_path.open("rb") as catalog:
                    gettext.GNUTranslations(catalog)

    def test_installed_static_resources(self):
        static_root = PACKAGE_ROOT / "static"

        for source in sorted(static_root.rglob("*")):
            if source.is_file():
                with self.subTest(path=source):
                    self.assert_installed_resource(source)


if __name__ == "__main__":
    unittest.main()
