# Continuous Project: Accessible Assignment Tracker

> [!NOTE]
> Student fill-in sheets are editable DOCX/XLSX files. Open the [Student Download Center](../../student-downloads.md) to download the workbook and test record; use those files for written responses rather than this Markdown page.
## Project purpose

In this project, you build a small program that helps a student keep track of assignments. The project grows with the course: you start by explaining the problem, then create a small Python program, add input and data, organize the code, test it, debug it, and review its accessibility.

The first version is a text-based program that runs in a terminal. It does not require a mouse, images, color, an online account, a database, or third-party Python packages.

> [!IMPORTANT]
> The first version is deliberately small. Students should be able to explain the code and test the result. Do not add accounts, cloud sync, grades, real student names, or private educational information.

## What the finished version does

The reference implementation can:

1. Add an assignment title and due date.
2. List saved assignments, showing each item in a predictable text sequence.
3. Mark an assignment complete.
4. Save the information in a local JSON file so it remains available the next time the program runs.
5. Reject blank titles, titles longer than 80 characters, and invalid dates.
6. Report invalid saved data instead of silently replacing it.

The reference implementation uses Python's standard library only.

## Files in this project

- `starter/assignment_tracker_starter.py` — a scaffold with TODO steps for students to complete.
- `assignment_tracker.py` — the completed reference implementation.
- `tests/test_assignment_tracker.py` — automated tests using Python's built-in `unittest` framework.
- [Project test plan](TEST_PLAN.md) — sample inputs, expected behavior, and manual access checks.

## How the project connects to the lessons

| Course lessons | Project work |
|---|---|
| 1–3 | Describe the assignment-tracking problem, clarify features, review an LLM design, and identify assumptions. |
| 4 | Create a first Python program and run it in the approved environment. |
| 5 | Ask for an assignment title and due date; understand strings, input, and validation. |
| 6 | Use functions, conditions, and loops to organize the menu and assignment list. |
| 7 | Create, save, reopen, run, and debug the project in the validated editor. |
| 8 | Plan expected results and run functional tests. |
| 9 | Introduce a deliberate error, interpret the message, fix it, and rerun the same test. |
| 10–13 | Define keyboard, screen-reader/braille, and magnification requirements for the user task. |
| 14–15 | Record and fix barriers; turn accessibility requirements into acceptance tests. |
| 16–17 | Use precise technical prompts and the pair-programming loop for small changes. |
| 18 | Demonstrate and explain the completed program and its test evidence. |

## Milestones

### Milestone 1 — Define the task

Write one sentence describing the user and problem. A sample is:

> A student wants a simple way to record assignment titles and due dates, review the list, and mark work complete.

Then write the essential features and three accessibility requirements.

### Milestone 2 — Design before coding

Write a short algorithm in numbered steps:

1. Show a menu.
2. Ask the user what they want to do.
3. If the user chooses Add, ask for a title and due date.
4. If the user chooses List, show the saved assignments.
5. If the user chooses Complete, ask for an assignment number and update its status.
6. If the user chooses Exit, end the program.

Ask the LLM to find missing cases. Decide which suggestions belong in the first version.

### Milestone 3 — Create the first working Python file

Start with a message or simple menu. Save it as `assignment_tracker.py` in your own project copy. Run it and read the output.

### Milestone 4 — Add data and actions

Use a list to store assignment records while the program is running. Each record needs an ID, title, due date, and completion status. Add functions for creating and listing records.

### Milestone 5 — Validate input and handle errors

Reject empty titles and dates that do not represent a real date in `YYYY-MM-DD` format. Decide what message the user should receive when an entry is invalid.

### Milestone 6 — Save and reopen data

The reference implementation stores data in `assignments.json` beside the Python file. Use fictional data in class. Explain how the program behaves when no data file exists and what it should do if the file contains invalid content.

### Milestone 7 — Test and debug

Use [TEST_PLAN.md](TEST_PLAN.md). Record expected and actual results. Add or change tests only when you can explain what the test is checking.

### Milestone 8 — Complete accessibility tests

Test the same task with keyboard only, a screen reader and/or braille display, and the student's magnification settings. These are real user tests, not things the LLM can certify.

### Milestone 9 — Explain and improve

Use the pair-programming process to make one small improvement. Explain the change, run tests, and record any remaining limitations.

## Run the reference implementation

Use the course's [Programming Environment: Selection, Setup, and Accessibility Validation](../../environment-selection-and-setup.md) guide to prepare a tested environment.

From the project folder, run the script using the Python command appropriate for the installed environment:

```sh
python assignment_tracker.py
```

On macOS and many Linux installations, the command may be:

```sh
python3 assignment_tracker.py
```

The command name depends on how Python was installed. Confirm the available command with the teacher or school technology staff. In VS Code, the Python extension also provides the **Python: Run Python File in Terminal** command.

## Run the automated tests

From this project folder:

```sh
python -m unittest discover -s tests -v
```

On an installation where the Python command is `python3`:

```sh
python3 -m unittest discover -s tests -v
```

The tests check input validation, date handling, ID creation, completion behavior, sorting, and saving/loading data. They do **not** test keyboard, screen-reader, braille, or magnification access. Those checks must be performed manually.

## Expected first-run interaction

A typical first run displays:

```text
Assignment tracker
1. Add an assignment
2. List assignments
3. Mark an assignment complete
4. Exit
Choose 1, 2, 3, or 4:
```

The exact interaction depends on the program state. The application uses text labels and a numbered menu; it does not require a mouse or color to understand the choices.

## Privacy and data handling

The reference program stores information locally in a JSON file. Local storage is not automatically private or secure. Students should use fictional assignment titles and dates in class. Do not store real student names, grades, school account details, disability information, passwords, or other sensitive data.

Do not commit `assignments.json` if it contains real personal information. For classroom work, use only fictional test data.
