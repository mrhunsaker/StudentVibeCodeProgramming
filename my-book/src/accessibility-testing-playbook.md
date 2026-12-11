# Accessibility Testing Playbook for the Student AI Literacy Book

## Purpose

Use this playbook to evaluate the published mdBook and the AI workflows demonstrated in it. It separates source review, automated checks, keyboard testing, assistive-technology testing, and student usability feedback. Passing one layer does not prove the others pass.

This is a practical quality-assurance procedure, not a WCAG conformance claim or certification. Record actual results; do not mark a test as passed because the Markdown looks correct.

## 1. Test scope and environment

Test both the learning book itself and any external AI service students are expected to use. The book and an AI service are separate products and may have different accessibility barriers.

For each test session, record:
- Date and tested URL or commit.
- Device type and operating system version.
- Browser and version.
- Screen reader and version, if used.
- Refreshable braille display and connection mode, if used.
- Zoom, magnification, contrast, speech, and other relevant settings.
- Tester role (student, educator, accessibility specialist, or developer); do not record unnecessary disability or medical details.

Use school-approved test accounts and fictional data. Do not enter real student information.

## 2. Source and content review

Review the Markdown and generated HTML for:

- One clear page-level heading and a logical heading hierarchy.
- Descriptive page titles and link text that make sense out of context.
- Real ordered and unordered lists rather than manually typed symbols.
- Tables only when tabular relationships are necessary, with a header row and simple structure.
- No instructions that depend only on color, location, shape, or visual appearance.
- Text alternatives for informative images; decorative images should not add noise.
- Text equivalents for charts, diagrams, and visual data.
- Clear labels and instructions for forms and interactive controls.
- Plain language, defined technical terms, and explanations for abbreviations.
- No reliance on emoji, special characters, or ASCII art to convey essential meaning.
- No unexplained screen-reader keystrokes that may vary by version or configuration.

Prefer short paragraphs, descriptive headings, and lists. Avoid wide tables and long unbroken URLs in student-facing material.

## 3. Keyboard-only test of the rendered book

Use the actual published or locally rendered site.

1. Load the book and navigate without a mouse.
2. Find and activate the skip link, if present.
3. Move through the table of contents, page content, search, theme controls, and navigation links using the keyboard.
4. Confirm that focus is visible and does not disappear behind sticky headers or overlays.
5. Confirm that focus order follows the reading and interaction order.
6. Open and close navigation or search controls. Check that focus remains understandable and can return to the invoking control.
7. Use the search field, submit a query, and navigate the results.
8. Follow a lesson link and return to the previous location.
9. Confirm that no keyboard trap prevents moving away from a control.
10. Repeat at narrow viewport widths and high zoom.

Record each failure with the page, control, steps, expected behavior, actual behavior, and severity.

## 4. Screen-reader test

Use the student's established screen reader and browser pairing. Do not require every student to use the same screen reader.

Test:
- Page title and main heading are announced meaningfully.
- Heading navigation exposes a logical outline.
- Navigation landmarks and main content can be located.
- Links have meaningful names and destinations.
- Lists are announced as lists and preserve their item order.
- Tables, where used, expose header relationships.
- Search controls have labels, and results are announced or discoverable.
- Focus and reading cursor behavior remain predictable after navigation.
- Theme and navigation controls expose their names and states.
- New content or status changes are not silent or excessively repetitive.
- The student can return to the table of contents and continue reading.

For an AI service, also test prompt entry, submission, response discovery, response reading, response actions, history, dialogs, file controls, and error messages. A readable answer alone is not an accessible workflow.

## 5. Braille review

When a refreshable braille display is available:
- Check that headings, lists, punctuation, links, and table relationships remain understandable.
- Review abbreviations, mathematical notation, code, and unusual symbols.
- Confirm that panning and cursor routing work in long responses.
- Check whether streaming updates interrupt reading or unexpectedly move the cursor.
- Ensure that tables and charts have a meaningful linear text equivalent.
- Record the display and screen-reader configuration used, without assuming that every display behaves identically.

Do not treat a braille display as a separate substitute for screen-reader testing; test the combination the student actually uses.

## 6. Visual access and reflow

For users who rely on magnification or low-vision settings, check:
- Text can be enlarged substantially without clipping or loss of content.
- Content reflows at narrow widths without requiring two-dimensional scrolling for ordinary paragraphs.
- Text and controls remain distinguishable in supported themes and contrast settings.
- Focus indicators remain visible.
- Links can be distinguished from surrounding text without relying on color alone.
- No content flashes or moves in a way that prevents reading.
- Browser zoom does not hide navigation or controls.

Ask the student which magnification, contrast, and display settings they normally use. Do not assume a single low-vision configuration.

## 7. Content equivalence review

For every visual or interactive learning activity, ask:
- What is the learning objective?
- What information does the visual presentation communicate?
- Is that information available in a text-first equivalent?
- Does the alternative preserve the same reasoning demand?
- Can a student complete the task independently with their usual access technology?

An alternative should not remove essential content or lower the intellectual expectation. For example, if students analyze a chart, provide its labels and underlying data in an accessible structure—not merely a vague sentence about what the chart looks like.

## 8. Severity and issue reporting

Classify barriers by their effect on completing the learning task:

- **Blocker:** a student cannot reach or complete an essential lesson or assessment.
- **High:** a major function is unavailable or the student needs substantial assistance.
- **Moderate:** a function is difficult or has a workaround that costs significant time or independence.
- **Low:** a minor inconvenience that does not materially prevent task completion.

Issue report template:

- **Page or service:**
- **Environment:** device, operating system, browser, screen reader/display, versions.
- **Starting point:**
- **Steps to reproduce:**
- **Expected result:**
- **Actual result:**
- **Impact on learning or independence:**
- **Workaround, if any:**
- **Severity:**
- **Suggested remediation:**

Avoid posting private student data, account details, or identifiable recordings in public issues.

## 9. Student usability review

Invite students who use the relevant access technologies to review tasks that matter to them. Participation should be voluntary and supported with time, accessible materials, and a clear feedback route.

Ask:
1. Could you find the lesson and understand where you were?
2. Could you complete the task independently with your usual setup?
3. Which part took the most effort?
4. Did any information appear only visually?
5. Did the response format work in speech, braille, or magnification?
6. What one change would make the task easier without changing what it teaches?

Do not make students responsible for certifying a product or fixing its accessibility. Compensate or recognize student testing work according to school practice.

## 10. Release decision

Do not publish a claim such as "fully accessible" based only on automated tools or source inspection. Before release:
- The mdBook build passes.
- Every navigation entry resolves.
- Keyboard testing is complete.
- Screen-reader testing is complete with available representative configurations.
- Braille and low-vision checks are recorded where relevant to the intended audience.
- Blocker issues are fixed or a clearly communicated equivalent path is provided.
- Remaining limitations and known barriers are documented.
- A maintainer reviews the evidence and approves the release.

## Test record

| Test area | Environment | Result (pass / issue / not tested) | Issue link or notes |
|---|---|---|---|
| mdBook build and internal links | CI | | |
| Keyboard navigation | | | |
| JAWS + browser | | | |
| NVDA + browser | | | |
| VoiceOver + browser | | | |
| Refreshable braille display | | | |
| Magnification and reflow | | | |
| Student usability feedback | | | |

A "not tested" result is not a pass. State which configurations were unavailable.
