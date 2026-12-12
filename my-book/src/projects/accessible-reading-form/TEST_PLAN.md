# Reading Session Log — Test Plan

## Test record

Use the editable [Accessibility Test Record (XLSX)](../../downloads/accessibility-test-record.xlsx) to record the browser, operating system, screen reader/braille display, magnification settings, task, expected result, actual result, and any barrier or workaround. Add one row for each tested task and configuration.

Use **Pass**, **Issue**, **Blocked**, or **Not tested** as plain text. Do not mark a test as passed because source code appears correct.

Mark each case **Pass**, **Fail**, **Blocked**, or **Not tested**. Do not mark an assistive-technology test as passed because the source code appears correct.

> [!IMPORTANT]
> Source-level automated checks can confirm that selected patterns exist in the files. They cannot confirm actual focus behavior, browser validation, live-region announcements, speech output, braille behavior, or magnification usability. Perform and record the manual tests below.

## Functional tests

| ID | Action | Expected result |
|---|---|---|
| F-01 | Open index.html | Page title and main heading identify the Reading Session Log |
| F-02 | Submit with all fields empty | Title error appears in text, title field is marked invalid, focus moves to title |
| F-03 | Enter a title and leave minutes empty | Helpful minutes error appears and focus moves to minutes |
| F-04 | Enter a title and 0 minutes | Validation message appears; no list item is added |
| F-05 | Enter a title and 1 minute | One session appears in the list and status announces success |
| F-06 | Enter 600 minutes | Session is accepted |
| F-07 | Enter 601 minutes | Validation message appears; no session is added |
| F-08 | Enter a decimal such as 2.5 | Validation message appears; no session is added |
| F-09 | Enter a note containing angle brackets and ampersands | Characters appear as text; no markup or script is executed |
| F-10 | Add two valid sessions | Both appear in insertion order and count is correct |
| F-11 | Submit a title with outer spaces | Displayed title is trimmed |
| F-12 | Refresh the page | In-memory sessions are cleared, as documented |

## Keyboard-only tests

1. Reload the page.
2. Use Tab and Shift+Tab to reach each field and the submit button.
3. Confirm focus is visible at every step.
4. Enter a valid session and submit with the keyboard.
5. Submit invalid data and confirm focus moves to the field requiring correction.
6. Confirm no keyboard trap and no mouse-only action is required.

Record browser, steps, result, and any unexpected focus movement.

## Screen-reader and braille tests

1. Navigate by headings and confirm one level-one heading followed by the sessions heading.
2. Navigate by form controls and confirm every field has its visible label as its accessible name.
3. Submit an empty form and confirm the title error is discoverable and associated with the title field.
4. Submit a valid form and confirm the success status is announced and understandable.
5. Confirm each new session is available in the reading order.
6. Repeat with the student's normal braille display if used; check panning, labels, punctuation, and status updates.

Speech output alone does not establish braille usability. Record the actual combination tested.

## Magnification and reflow tests

1. Enlarge text and interface using the student's normal settings.
2. Test a narrow viewport and browser zoom.
3. Confirm fields and labels remain visible and do not overlap.
4. Confirm the page can be used without two-dimensional scrolling for ordinary content at the tested viewport.
5. Confirm keyboard focus remains visible while magnified.
6. Confirm text can be read without clipping or loss of content.

## Security and privacy checks

- Confirm user-entered text is inserted with textContent, not interpreted as HTML.
- Confirm the project makes no network requests.
- Confirm no local storage, cookies, account, or analytics are used.
- Use only fictional data during classroom testing.

## Limits

These tests are a practical classroom checklist, not a formal WCAG conformance audit. Browser and assistive-technology combinations vary. Document the exact setup and do not generalize a passing result to untested combinations.
