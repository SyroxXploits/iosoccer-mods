import os
import tempfile
import unittest
import zipfile

from archive_utils import (
    backup_folder_path,
    copy_tree_safely,
    is_within_directory,
    safe_extract_zip,
    validate_archive_member,
)


class ArchiveUtilsTests(unittest.TestCase):
    def test_safe_zip_extracts_normal_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = os.path.join(tmp, "mod.zip")
            dest = os.path.join(tmp, "game")
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("materials/ball.vtf", b"ok")
            safe_extract_zip(archive, dest)
            extracted = os.path.join(dest, "materials", "ball.vtf")
            self.assertTrue(os.path.isfile(extracted))
            with open(extracted, "rb") as handle:
                self.assertEqual(handle.read(), b"ok")

    def test_safe_zip_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = os.path.join(tmp, "evil.zip")
            dest = os.path.join(tmp, "game")
            os.makedirs(dest)
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("../escape.txt", b"nope")
            with self.assertRaises(ValueError):
                safe_extract_zip(archive, dest)
            self.assertFalse(os.path.exists(os.path.join(tmp, "escape.txt")))

    def test_validate_rejects_absolute_member(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                validate_archive_member(tmp, "/tmp/outside.txt")

    def test_backup_folder_rejects_traversal_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                backup_folder_path(tmp, "../outside")
            with self.assertRaises(ValueError):
                backup_folder_path(tmp, "foo/bar")
            path = backup_folder_path(tmp, "Nike")
            self.assertTrue(is_within_directory(tmp, path))
            self.assertTrue(path.endswith("Nike.backup"))

    def test_copy_tree_safely_copies_nested_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "src")
            dest = os.path.join(tmp, "dest")
            nested = os.path.join(src, "cfg")
            os.makedirs(nested)
            with open(os.path.join(nested, "fps.cfg"), "w", encoding="utf-8") as handle:
                handle.write("fps_max 0")
            copy_tree_safely(src, dest)
            copied = os.path.join(dest, "cfg", "fps.cfg")
            self.assertTrue(os.path.isfile(copied))


if __name__ == "__main__":
    unittest.main()
