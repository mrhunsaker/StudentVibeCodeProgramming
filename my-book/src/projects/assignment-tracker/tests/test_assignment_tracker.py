import json
import tempfile
import unittest
from pathlib import Path

from assignment_tracker import (
    create_assignment,
    load_assignments,
    mark_completed,
    parse_due_date,
    save_assignments,
    sorted_assignments,
    validate_title,
)


class ValidationTests(unittest.TestCase):
    def test_title_is_trimmed(self):
        self.assertEqual(validate_title("  Biology reading  "), "Biology reading")

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_title("   ")

    def test_long_title_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_title("x" * 81)

    def test_iso_date_is_accepted(self):
        self.assertEqual(parse_due_date("2026-12-15"), "2026-12-15")

    def test_invalid_date_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_due_date("2026-02-30")

    def test_non_iso_date_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_due_date("12/15/2026")


class AssignmentTests(unittest.TestCase):
    def test_create_assigns_incrementing_id(self):
        assignments = []
        first = create_assignment(assignments, "Math practice", "2026-12-15")
        second = create_assignment(assignments, "Read chapter", "2026-12-16")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertFalse(first["completed"])

    def test_mark_completed(self):
        assignments = []
        create_assignment(assignments, "Science notes", "2026-12-18")
        self.assertTrue(mark_completed(assignments, 1))
        self.assertTrue(assignments[0]["completed"])

    def test_mark_completed_twice_is_no_change(self):
        assignments = []
        create_assignment(assignments, "Science notes", "2026-12-18")
        mark_completed(assignments, 1)
        self.assertFalse(mark_completed(assignments, 1))

    def test_unknown_id_is_rejected(self):
        with self.assertRaises(ValueError):
            mark_completed([], 99)

    def test_completed_items_sort_after_open_items(self):
        assignments = []
        create_assignment(assignments, "Later open", "2026-12-20")
        create_assignment(assignments, "Earlier complete", "2026-12-10")
        mark_completed(assignments, 2)
        ordered = sorted_assignments(assignments)
        self.assertEqual(
            [item["title"] for item in ordered],
            ["Later open", "Earlier complete"],
        )


class StorageTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data" / "assignments.json"
            assignments = []
            create_assignment(assignments, "Read chapter", "2026-12-15")
            save_assignments(assignments, path)
            self.assertEqual(load_assignments(path), assignments)

    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "missing.json"
            self.assertEqual(load_assignments(path), [])

    def test_malformed_file_is_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "assignments.json"
            path.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_assignments(path)

    def test_invalid_record_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "assignments.json"
            raw = [{
                "id": 1,
                "title": "Task",
                "due_date": "not-a-date",
                "completed": False,
            }]
            path.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_assignments(path)


if __name__ == "__main__":
    unittest.main()
