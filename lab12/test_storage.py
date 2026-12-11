"""Автоматические тесты чтения и записи JSON."""

import json
import tempfile
import unittest
from pathlib import Path

from storage import load_records, save_records


class StorageTests(unittest.TestCase):
    def test_save_and_reload(self):
        records = [
            {"id": 1, "title": "Мастер и Маргарита", "category": "классика",
             "amount": 480, "completed": True, "note": "дополнительное поле"}
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.json"
            save_records(path, records)
            loaded = load_records(path)
            self.assertEqual(loaded, records)
            self.assertIn("Мастер", path.read_text(encoding="utf-8"))

    def test_empty_list_roundtrip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.json"
            save_records(path, [])
            self.assertEqual(load_records(path), [])

    def test_invalid_data_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text('[{"id": 1}]', encoding="utf-8")
            with self.assertRaises(ValueError):
                load_records(path)

    def test_broken_json_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.json"
            path.write_text("{broken", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                load_records(path)

    def test_invalid_encoding_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad_encoding.json"
            path.write_bytes(b"\xff\xfe\xff")
            with self.assertRaises(UnicodeError):
                load_records(path)

    def test_save_validation_does_not_replace_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.json"
            path.write_text('[{"old": true}]', encoding="utf-8")
            with self.assertRaises(ValueError):
                save_records(path, [{"id": 0}])
            self.assertEqual(path.read_text(encoding="utf-8"), '[{"old": true}]')


if __name__ == "__main__":
    unittest.main()
