# Accessibility Testing Playbook for Student Programs

## Purpose

Test a program as a complete task. This playbook focuses on keyboard operation, screen-reader access (speech and/or braille), and screen magnification/low vision. Automated checks can help find some problems, but they do not replace manual testing with the intended access methods.

## Test the whole task

Choose one user task, such as adding and reviewing an assignment. Start before the user opens the program and continue until the task is complete. Record expected and actual behavior.

For each test, record the device, operating system, browser or editor, program version, screen reader or magnifier, and relevant settings. Use the student's established configuration. Do not assume different screen readers, browsers, braille displays, or magnifiers behave identically.

## Keyboard-only test

1. Start at the program's normal entry point.
2. Use the keyboard to reach every field, button, menu, link, dialog, and action needed.
3. Use Tab and Shift+Tab where standard focus navigation applies; use Enter, Space, arrow keys, and Escape where appropriate.
4. Confirm that focus order follows the task and current focus is visible.
5. Open and close menus and dialogs. Confirm focus does not become trapped.
6. Submit valid and invalid data. Confirm the user can recover from an error.
7. Complete the task without a mouse, touch gesture, or drag-only action.

Record controls that cannot be reached or activated, unexpected focus jumps, keyboard traps, missing focus indicators, and actions with no keyboard equivalent.

## Screen-reader test

1. Identify the page/application title and main heading.
2. Navigate by headings, landmarks, links, form controls, and buttons where available.
3. Confirm that each field and action has a meaningful accessible name, role, and state.
4. Enter information and submit. Confirm validation errors and success/status messages can be found.
5. Locate and review the result. Check reading order, headings, lists, tables, code, and links.
6. Repeat with an error case and a longer result.
7. With a refreshable braille display, check panning, cursor routing, punctuation, line breaks, and unexpected cursor movement.

Test the student's usual screen reader/browser combination, such as JAWS, NVDA, or VoiceOver where available. Commands differ by product and platform; do not require unfamiliar commands solely for a lesson.

Record unlabeled controls, misleading announcements, missing headings, confusing reading order, unannounced updates, inaccessible errors, unreadable code punctuation, and braille-specific issues.

## Magnification and low-vision test

1. Use the student's usual magnification, browser zoom, text size, contrast, and pointer/focus settings.
2. Enlarge text to at least 200% where the environment allows.
3. Reduce viewport width and check whether ordinary content reflows without loss of information or functionality.
4. Check clipped text, overlapping controls, fixed-height panels, truncated labels, and unnecessary horizontal scrolling.
5. Navigate with the keyboard and verify focus remains visible and is not hidden behind sticky content.
6. Check contrast and ensure errors, selection, and status are not communicated by color alone.
7. Verify that the student can keep their place while moving around the magnified viewport.

Record hidden/clipped content, lost focus, contrast issues, difficult-to-track focus, controls outside the viewport, and scrolling that blocks an ordinary task.

## Test report template

- **Program and version:**
- **Task being tested:**
- **Device and operating system:**
- **Browser/editor/runtime:**
- **Access technology and version/settings:**
- **Starting point:**
- **Steps to reproduce:**
- **Expected result:**
- **Actual result:**
- **Impact on task completion or independence:**
- **Workaround:**
- **Status:** pass / issue / blocked / not tested
- **Suggested next change:**

Do not include names, student records, credentials, private conversations, or identifiable recordings in a public issue report.

## Interpreting results

- **Pass:** the tester completed the task independently with the tested configuration.
- **Issue:** the task was possible but had a barrier or substantial workaround.
- **Blocked:** an essential part of the task could not be completed.
- **Not tested:** the configuration or task was not evaluated.

A successful build, a clean automated scan, or a code review is not proof that a student can complete the task. Record the configurations actually tested and known limitations.
