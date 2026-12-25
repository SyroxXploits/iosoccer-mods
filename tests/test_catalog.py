import json
import os
import unittest
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODS_DIR = os.path.join(ROOT, "official-mods")
INDEX_PATH = os.path.join(ROOT, "modrepo", "mods_index.json")
VERSION_PATH = os.path.join(ROOT, "modrepo", "app_version.json")
REQUIRED_FIELDS = ("name", "version", "description", "download_url")


class CatalogTests(unittest.TestCase):
    def test_app_version_file(self):
        with open(VERSION_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        self.assertTrue(data.get("version"))
        self.assertTrue(str(data.get("download_url", "")).startswith("https://"))

    def test_index_matches_official_mods(self):
        with open(INDEX_PATH, encoding="utf-8") as handle:
            index = json.load(handle)
        self.assertIsInstance(index, list)
        indexed = [url.rstrip("/").split("/")[-1] for url in index]
        files = sorted(name for name in os.listdir(MODS_DIR) if name.endswith(".json"))
        self.assertEqual(sorted(indexed), files)
        self.assertEqual(len(indexed), len(set(indexed)))

    def test_mod_metadata(self):
        names = []
        for filename in sorted(os.listdir(MODS_DIR)):
            if not filename.endswith(".json"):
                continue
            path = os.path.join(MODS_DIR, filename)
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
            for field in REQUIRED_FIELDS:
                self.assertTrue(data.get(field), f"{filename} missing {field}")
            parsed = urlparse(data["download_url"])
            self.assertEqual(parsed.scheme, "https", filename)
            if data.get("image_url"):
                self.assertEqual(urlparse(data["image_url"]).scheme, "https", filename)
            names.append(data["name"])
        self.assertEqual(len(names), len(set(names)))


if __name__ == "__main__":
    unittest.main()
