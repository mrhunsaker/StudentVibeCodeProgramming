# Assignment Tracker: Functional and Accessibility Test Plan

## Test data

Use fictional examples only.

> [!NOTE]
> Run the functional cases and the access-technology cases separately. Passing the Python unit tests does not mean the interactive terminal workflow has passed with a keyboard, screen reader, braille display, or magnifier.

| Test ID | Action or input | Expected result |
|---|---|---|
| F-01 | Start the program when no data file exists | Program opens with an empty assignment list |
| F-02 | Add title `Math practice`, date `2026-12-15` | Assignment is saved with a new ID and status Not complete |
| F-03 | List assignments | Every item is shown as a labelled text block |
| F-04 | Add a title containing only spaces | Program reports that the title cannot be empty |
| F-05 | Enter a title longer than 80 characters | Program explains the title length limit |
| F-06 | Enter date `2026-02-30` | Program rejects the invalid date and explains the expected format |
| F-07 | Enter date `12/15/2026` | Program rejects the non-ISO date format |
| F-08 | Mark an existing assignment complete | Status changes to Complete and is saved |
| F-09 | Mark the same assignment complete again | Program says it is already complete |
| F-10 | Enter an assignment number that does not exist | Program explains that the ID was not found |
| F-11 | Exit and reopen after saving an assignment | Previously saved assignment is still present |
| F-12 | Replace the saved JSON with malformed text, then start the program | Program reports a load problem and does not overwrite the saved file |
| F-13 | Choose menu option `9` | Program explains the valid choices and shows the menu again |

## Automated tests

From the project folder, run:

```sh
python -m unittest discover -s tests -v
```

Or use `python3` if that is the command configured on the computer.

The automated tests cover title validation, date validation, record creation, completion behavior, sorting, and data-file round trips. They do not test the interactive menu with a screen reader, braille display, magnifier, or keyboard. Complete the manual checks below as well.

## Keyboard-only acceptance tests

1. Launch the program using the approved workflow.
2. Enter each menu choice using the keyboard.
3. Add an assignment without using a mouse.
4. List the assignments.
5. Mark an assignment complete.
6. Recover from an invalid menu choice and invalid input.
7. Exit and rerun the program.

**Pass condition:** the entire task can be completed without a mouse or pointer-only action. Record any required support or workaround.

## Screen-reader and braille acceptance tests

1. Identify the program title and each menu option.
2. Confirm input prompts are announced before text entry.
3. Add an assignment and review the confirmation message.
4. List assignments and confirm ID, title, due date, and status are understandable in order.
5. Trigger invalid input and locate the error message.
6. Mark an assignment complete and confirm the new status is communicated.
7. Exit and reopen; confirm saved records can be reviewed again.
8. Repeat with the student's normal refreshable braille display if used. Check punctuation, panning, line boundaries, and cursor behavior.

**Pass condition:** students can understand the prompts, actions, errors, and results using their usual speech and/or braille workflow.

## Magnification and low-vision acceptance tests

1. Use the student's normal magnifier, zoom, text size, contrast, and pointer/focus settings.
2. Keep the menu and prompts visible while entering values.
3. Confirm the caret and current input location are easy to find.
4. Read the list output and status messages at the normal magnification settings.
5. Confirm focus and output are not clipped or lost when the terminal window is resized.

**Pass condition:** the complete task can be performed and the output can be read using the student's established display settings.

## Record the result

Use the [Environment Test Record](../../environment-selection-and-setup.md#environment-test-record) and record a separate result for each access configuration. Mark configurations that were unavailable as **not tested**. Do not infer a pass from another student's setup.
