"""A small, text-first assignment tracker for learning Python.

The program uses only Python's standard library. It stores a local JSON file
beside this script. Use fictional information in classroom demonstrations.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).with_name("assignments.json")
MAX_TITLE_LENGTH = 80


def validate_title(value: str) -> str:
    """Return a trimmed title or raise ValueError for an invalid title."""
    if not isinstance(value, str):
        raise ValueError("Enter a title using text.")

    title = value.strip()
    if not title:
        raise ValueError("Assignment title cannot be empty.")
    if len(title) > MAX_TITLE_LENGTH:
        raise ValueError(f"Keep the title to {MAX_TITLE_LENGTH} characters or fewer.")
    return title


def parse_due_date(value: str) -> str:
    """Validate an ISO date and return it in YYYY-MM-DD format."""
    if not isinstance(value, str):
        raise ValueError("Enter a date as YYYY-MM-DD.")

    try:
        parsed = date.fromisoformat(value.strip())
    except ValueError as error:
        raise ValueError(
            "Enter a real date in YYYY-MM-DD format, such as 2026-12-15."
        ) from error
    return parsed.isoformat()


def create_assignment(
    assignments: list[dict[str, Any]], title: str, due_date: str
) -> dict[str, Any]:
    """Add and return a new assignment record."""
    clean_title = validate_title(title)
    clean_due_date = parse_due_date(due_date)
    next_id = max((item["id"] for item in assignments), default=0) + 1

    record = {
        "id": next_id,
        "title": clean_title,
        "due_date": clean_due_date,
        "completed": False,
    }
    assignments.append(record)
    return record


def mark_completed(assignments: list[dict[str, Any]], assignment_id: int) -> bool:
    """Mark an assignment complete. Return False if it was already complete."""
    if type(assignment_id) is not int or assignment_id < 1:
        raise ValueError("Enter a positive assignment number.")

    for item in assignments:
        if item["id"] == assignment_id:
            if item["completed"]:
                return False
            item["completed"] = True
            return True

    raise ValueError(f"There is no assignment numbered {assignment_id}.")


def sorted_assignments(
    assignments: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Return open assignments first, then by due date and ID."""
    return sorted(
        assignments,
        key=lambda item: (item["completed"], item["due_date"], item["id"]),
    )


def load_assignments(path: Path = DATA_FILE) -> list[dict[str, Any]]:
    """Load and validate saved assignments. Missing files mean an empty list."""
    if not path.exists():
        return []

    try:
        raw_data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(
            "The saved assignment file is not valid JSON text. It has not been changed."
        ) from error

    if not isinstance(raw_data, list):
        raise ValueError("The saved assignment file must contain a list of assignments.")

    cleaned: list[dict[str, Any]] = []
    seen_ids: set[int] = set()

    for position, item in enumerate(raw_data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Saved assignment {position} is not a valid record.")

        assignment_id = item.get("id")
        if type(assignment_id) is not int or assignment_id < 1:
            raise ValueError(f"Saved assignment {position} has an invalid ID.")
        if assignment_id in seen_ids:
            raise ValueError(f"Saved assignment {position} has a duplicate ID.")
        seen_ids.add(assignment_id)

        title = validate_title(item.get("title"))
        due_date = parse_due_date(item.get("due_date"))
        completed = item.get("completed")
        if not isinstance(completed, bool):
            raise ValueError(
                f"Saved assignment {position} has an invalid completion status."
            )

        cleaned.append(
            {
                "id": assignment_id,
                "title": title,
                "due_date": due_date,
                "completed": completed,
            }
        )

    return cleaned


def save_assignments(
    assignments: list[dict[str, Any]], path: Path = DATA_FILE
) -> None:
    """Write assignments using a temporary file before replacing the old file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_name(path.name + ".tmp")
    serialized = json.dumps(assignments, ensure_ascii=False, indent=2) + "\n"

    try:
        temporary_path.write_text(serialized, encoding="utf-8")
        temporary_path.replace(path)
    except OSError:
        try:
            temporary_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise


def display_assignments(assignments: list[dict[str, Any]]) -> None:
    """Print each assignment as a short, linear text block."""
    ordered = sorted_assignments(assignments)
    if not ordered:
        print("No assignments have been added yet.")
        return

    print("Assignments:")
    for item in ordered:
        status = "Complete" if item["completed"] else "Not complete"
        print(f"Assignment {item['id']}.")
        print(f"Title: {item['title']}")
        print(f"Due date: {item['due_date']}")
        print(f"Status: {status}")


def print_menu() -> None:
    """Print a predictable menu without color or visual-only instructions."""
    print("\nAssignment tracker")
    print("1. Add an assignment")
    print("2. List assignments")
    print("3. Mark an assignment complete")
    print("4. Exit")


def run_app(data_file: Path = DATA_FILE) -> None:
    """Run the interactive application using a local data file."""
    try:
        assignments = load_assignments(data_file)
    except (OSError, ValueError) as error:
        print(f"Could not load saved assignments: {error}")
        print("The saved file was not overwritten. Ask your teacher for help.")
        return

    try:
        while True:
            print_menu()
            choice = input("Choose 1, 2, 3, or 4: ").strip()

            if choice == "1":
                title = input("Assignment title (80 characters or fewer): ")
                due_date = input("Due date (YYYY-MM-DD): ")
                updated = [dict(item) for item in assignments]
                try:
                    record = create_assignment(updated, title, due_date)
                    save_assignments(updated, data_file)
                except (OSError, ValueError) as error:
                    print(f"Assignment was not saved: {error}")
                else:
                    assignments = updated
                    print(f"Saved assignment {record['id']}: {record['title']}.")

            elif choice == "2":
                display_assignments(assignments)

            elif choice == "3":
                raw_id = input("Enter the assignment number to mark complete: ").strip()
                try:
                    assignment_id = int(raw_id)
                    updated = [dict(item) for item in assignments]
                    changed = mark_completed(updated, assignment_id)
                    if changed:
                        save_assignments(updated, data_file)
                        assignments = updated
                        print(f"Assignment {assignment_id} marked complete.")
                    else:
                        print(f"Assignment {assignment_id} is already complete.")
                except (OSError, ValueError) as error:
                    print(f"Could not mark the assignment complete: {error}")

            elif choice == "4":
                print("Your saved assignments are ready for next time. Goodbye.")
                return

            else:
                print("That choice is not available. Enter 1, 2, 3, or 4.")

    except (EOFError, KeyboardInterrupt):
        print("\nSession ended. Previously saved assignments are still stored.")


if __name__ == "__main__":
    run_app()
