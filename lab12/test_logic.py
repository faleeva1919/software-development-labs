"""Автоматические тесты логики проекта."""

import unittest

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records,
)


def sample_records():
    return [
        {"id": 1, "title": "Python для начинающих", "category": "программирование",
         "amount": 4, "completed": False},
        {"id": 2, "title": "Алгоритмы", "category": "учёба",
         "amount": 2, "completed": True},
        {"id": 3, "title": "Ещё Python", "category": "программирование",
         "amount": 100, "completed": True},
    ]


class LogicTests(unittest.TestCase):
    def test_validate_empty_and_valid(self):
        self.assertTrue(validate_records([]))
        self.assertTrue(validate_records(sample_records()))

    def test_validate_strict_types_and_structure(self):
        invalid_records = [
            {},
            [{"id": True, "title": "A", "category": "B", "amount": 1, "completed": False}],
            [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}],
            [{"id": 1, "title": "A", "category": "B", "amount": 1, "completed": 1}],
            [{"id": 1, "title": " ", "category": "B", "amount": 1, "completed": False}],
            [{"id": 1, "title": "A", "category": "B", "amount": -1, "completed": False}],
            [{"id": 1, "title": "A", "category": "B", "amount": 1, "completed": False},
             {"id": 1, "title": "C", "category": "D", "amount": 2, "completed": True}],
        ]
        for records in invalid_records:
            with self.subTest(records=records):
                with self.assertRaises(ValueError):
                    validate_records(records)

    def test_add_trims_and_uses_max_id(self):
        records = sample_records()
        delete_record(records, 2)
        created = add_record(records, "  Python  ", "  классика  ", 0)
        self.assertEqual(created, {
            "id": 4, "title": "Python", "category": "классика",
            "amount": 0, "completed": False
        })
        self.assertEqual(records[-1]["id"], 4)

    def test_add_to_empty(self):
        records = []
        self.assertEqual(add_record(records, "Книга", "Жанр", 10)["id"], 1)

    def test_add_rejects_bad_values(self):
        for title, category, amount in [
            (" ", "Жанр", 1), ("Книга", " ", 1),
            ("Книга", "Жанр", -1), ("Книга", "Жанр", True),
        ]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    add_record([], title, category, amount)

    def test_find_case_insensitive_and_no_mutation(self):
        records = sample_records()
        before = [record.copy() for record in records]
        found = find_records(records, "PY")
        self.assertEqual([record["id"] for record in found], [1, 3])
        self.assertEqual(records, before)

    def test_find_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            find_records(sample_records(), "  ")

    def test_status_success_and_unknown_id(self):
        records = sample_records()
        self.assertTrue(set_completed(records, 1, True))
        self.assertTrue(records[0]["completed"])
        before = [record.copy() for record in records]
        self.assertFalse(set_completed(records, 999, False))
        self.assertEqual(records, before)

    def test_delete_success_unknown_and_ids_not_renumbered(self):
        records = sample_records()
        self.assertTrue(delete_record(records, 1))
        self.assertEqual([record["id"] for record in records], [2, 3])
        self.assertFalse(delete_record(records, 1))
        self.assertEqual(add_record(records, "Новая", "жанр", 5)["id"], 4)

    def test_statistics_and_categories(self):
        records = sample_records()
        before = [record.copy() for record in records]
        result = statistics(records)
        self.assertEqual(result, {
            "total": 3, "completed": 2, "not_completed": 1,
            "amount": 106,
            "by_category": {"программирование": 104, "учёба": 2},
        })
        self.assertEqual(records, before)

    def test_empty_statistics(self):
        self.assertEqual(statistics([]), {
            "total": 0, "completed": 0, "not_completed": 0,
            "amount": 0, "by_category": {},
        })


if __name__ == "__main__":
    unittest.main()
