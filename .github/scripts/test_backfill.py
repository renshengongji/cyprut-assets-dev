import tempfile
import unittest
from pathlib import Path

import backfill


class VersionDirForTests(unittest.TestCase):
    def test_plugin_tag(self):
        self.assertEqual(
            backfill.version_dir_for("plugin/Cyprut", "v1.7.0.zip"),
            backfill.ROOT / "launcher" / "plugins" / "Cyprut" / "versions" / "1.7.0",
        )

    def test_package_tag(self):
        self.assertEqual(
            backfill.version_dir_for("plugin/Cyprut/package/sample-modify", "v1.0.0.zip"),
            backfill.ROOT / "launcher" / "plugins" / "Cyprut" / "packages" / "sample-modify" / "versions" / "1.0.0",
        )

    def test_launcher_tag(self):
        self.assertEqual(
            backfill.version_dir_for("launcher", "v1.2.1.zip"),
            backfill.ROOT / "launcher" / "update",
        )

    def test_invalid_tag(self):
        self.assertIsNone(backfill.version_dir_for("plugin/Cyprut/extra", "v1.0.0.zip"))
        self.assertIsNone(backfill.version_dir_for("plugin/Cyprut/package/", "v1.0.0.zip"))
        self.assertIsNone(backfill.version_dir_for("other/Cyprut", "v1.0.0.zip"))


if __name__ == "__main__":
    unittest.main()
