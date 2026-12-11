"""Student starter file for the Accessible Assignment Tracker.

Complete the TODOs in order. Use the project README for milestones and tests.
The starter is intentionally incomplete; compare it with the reference file
only after trying the relevant milestone yourself.
"""

from datetime import date

MAX_TITLE_LENGTH = 80


def validate_title(value):
    """TODO 1: trim the title; reject empty values and values over 80 characters."""
    raise NotImplementedError("Complete TODO 1: validate the assignment title.")


def validate_due_date(value):
    """TODO 2: accept only a real date in YYYY-MM-DD format."""
    raise NotImplementedError("Complete TODO 2: validate the due date.")


def create_assignment(assignments, title, due_date):
    """TODO 3: create a record with ID, title, due_date, and completed=False."""
    raise NotImplementedError("Complete TODO 3: create an assignment record.")


def mark_completed(assignments, assignment_id):
    """TODO 4: find the record by ID and set completed=True."""
    raise NotImplementedError("Complete TODO 4: mark an assignment complete.")


def display_assignments(assignments):
    """TODO 5: print a useful message or each assignment as labelled text."""
    raise NotImplementedError("Complete TODO 5: list assignments.")


def main():
    """TODO 6: build a numbered text menu that calls the functions above."""
    assignments = []
    print("Assignment tracker starter")
    print("Complete the TODO functions before building the full menu.")
    print(f"Today's date is available to the program: {date.today().isoformat()}")


if __name__ == "__main__":
    main()
