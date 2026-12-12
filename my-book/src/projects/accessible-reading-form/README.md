# Project: Accessible Reading Log Form

> [!NOTE]
> Student fill-in sheets are editable DOCX/XLSX files. Open the [Student Download Center](../../student-downloads.md) to download the workbook and test record; use those files for written responses rather than this Markdown page.
## Project purpose

Build a small browser-based form for recording a fictional reading session. The project applies Python-course habits—requirements, small changes, validation, and testing—to a web interface.

The form collects a book or text title, reading duration, and an optional note. It displays submitted entries in a simple list on the page. It does not send data to a server, create an account, or store information after the page is closed.

> [!IMPORTANT]
> Use fictional sample data. Do not enter real student names, disability information, grades, school account details, or private reading records. The project intentionally has no network submission or analytics.

## Files

- `index.html` — semantic form and results region.
- `styles.css` — responsive layout and visible focus styling.
- `app.js` — client-side validation and text-only result rendering.
- `TEST_PLAN.md` — functional and manual accessibility test cases.

## Learning outcomes

You will:

1. Identify a user task and write requirements before coding.
2. Use semantic HTML elements and explicitly associated labels.
3. Use native input types and browser validation concepts where appropriate.
4. Provide a clear error message and an announced result status.
5. Operate the form using keyboard only.
6. Test the form with a screen reader or braille display and with magnification.
7. Explain the limits of automated checks and document actual test results.

## Run the project

Open `index.html` in a current browser approved by your teacher. The project uses local files and does not need a build step, package manager, server, extension, or account.

If the browser blocks local-file scripts in your school configuration, ask the teacher or technology staff for an approved local preview method. Do not upload the project or its data to an unapproved hosting service.

## Explore the interaction

The page has one main heading, a form with three labeled fields, a submit button, a status message, and a heading introducing the list of submitted sessions. After a valid submission, the form adds a text entry to the list and clears the fields. Invalid input produces a message and moves focus to the first invalid field.

The project uses native HTML controls rather than custom widgets. The status region uses `role="status"` so assistive technology can be notified of a successful addition. Each validated field has an associated error-message element through `aria-describedby`; the field is marked invalid only while its error is active.

## Milestones

### 1. Requirements

Write the user task in one sentence. Identify required fields, optional fields, validation rules, and what feedback the user needs.

### 2. Inspect the structure

Navigate the page by headings, form controls, and landmarks. Identify each label and the control it names. Explain why the page uses a real `form` and `button`.

### 3. Test the baseline

Run the test plan before changing code. Record expected and actual results. Do not infer screen-reader or magnification success from the HTML source.

### 4. Make one improvement

Choose one small improvement, such as a clearer validation message or an additional input constraint. Ask the LLM to explain the change and suggest tests. Review the diff and change only the relevant files.

### 5. Retest

Run the functional cases and repeat keyboard, screen-reader/braille, and magnification checks. Record the browser and assistive technology versions used.

## LLM collaboration prompt

> Review this small HTML form for semantic structure and usability. Identify the form's labels, controls, validation, status feedback, and keyboard behavior. Propose one small improvement at a time. Do not add ARIA when native HTML already provides the needed semantics. For every proposed change, explain the reason and provide a manual test. Do not claim accessibility or test results without an actual test.

## Access requirements

- All controls have persistent, programmatically associated labels.
- The complete task is operable without a mouse.
- Keyboard focus is visible.
- The document has a meaningful title, one primary heading, and logical heading structure.
- Errors are described in text and associated with the relevant field.
- Successful submission is announced without requiring the user to search the page.
- Results are inserted as text, not as HTML parsed from user input.
- Content reflows at narrow widths and enlarged text settings.
- No instruction depends on color, shape, position, or an image.

## Privacy and limitations

The form keeps entries in page memory only. Refreshing or closing the page clears them. This is intentional for a first project. Do not add cloud storage or real personal data. Browser behavior, screen-reader announcements, and magnification must be checked in the target classroom configuration.
