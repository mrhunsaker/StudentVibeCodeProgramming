# How to Use This Accessible Book

This book is designed to provide essential information in text and to support keyboard, screen-reader, braille, and magnification workflows. No activity should require a student to interpret an image without an equivalent text route.

## Reading and navigation
- Use the table of contents to move between lessons.
- Each lesson begins with a descriptive level-one heading.
- Subheadings follow a logical hierarchy.
- Links use descriptive text rather than "click here."
- Lists use real Markdown list structure.
- Tables are used only when tabular relationships are necessary; keep them simple and provide a list alternative when that is easier to navigate.
- Important information is not communicated by color, position, or image alone.
- Essential instructions do not depend on a particular screen-reader command.

## Student access options

Students may use a screen reader, refreshable braille display, keyboard, magnification, speech input, OCR, or another approved access method. Commands and behavior vary by device, browser, and software version. Students should be able to use their established access workflows and should not be graded on speed or on using a particular device.

If an AI service is inaccessible, students can use the steps in [When an AI Tool Is Not Accessible](accessible-learning-alternatives.md) to request an equivalent route without losing access to the same learning objective.

## Authoring requirements

Before publishing a change:
1. The mdBook builds without missing pages or broken internal links.
2. The table of contents includes every student-facing lesson in the intended order.
3. Headings are descriptive and sequential.
4. Links identify their destination.
5. Instructions can be completed without a mouse.
6. Interactive controls have accessible names, roles, states, and keyboard behavior.
7. Informative images have meaningful text alternatives; decorative images are omitted from the reading flow.
8. Complex charts and diagrams have text equivalents or accessible source data.
9. Tables have clear headers and are simple enough to navigate.
10. Content remains understandable when read linearly in speech or braille.
11. Content reflows at narrow widths and remains usable with magnification.
12. No student is asked to enter private information to complete an activity or test a tool.

## Release testing

Use the [Accessibility Testing Playbook](accessibility-testing-playbook.md) to test the rendered site, not only the Markdown source. The test plan includes keyboard-only operation, screen-reader navigation, braille review, low-vision reflow, content equivalence, and student usability feedback.

Record the browser, operating system, screen reader, braille display (when used), and barriers found. A test that was not run must be recorded as "not tested," not as a pass. Automated checks and a successful build cannot establish that a site is fully accessible.

## Important limitation

Well-structured Markdown does not by itself prove that every browser, theme, plugin, or AI service is accessible. The book and each external AI service are separate experiences and must be evaluated separately. Do not claim WCAG conformance, certification, or universal accessibility without an appropriate evaluation.

## Reporting a barrier

Tell a teacher or maintainer what you tried, what you expected, what happened instead, which access technology and browser you used, and whether a workaround exists. Avoid including passwords, student records, accommodation documents, or other sensitive information in a public report. Request an equivalent way to access the same learning information.
