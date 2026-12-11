# Assistive Technology Labs: JAWS, NVDA, VoiceOver, and Braille

## Purpose and boundaries

These labs help students test whether an AI website or app can be operated and understood with their own access technology. They are not a test of how fast a student navigates or whether every student uses the same commands.

Use a school-approved AI tool, a fictional prompt, and a non-sensitive account or demonstration environment. Never enter passwords, private student records, accommodation documents, or classmates' personal information. Product interfaces and commands change; use the current documentation and the student's established settings. A student should not be required to switch away from their preferred assistive technology.

## Common test protocol

For each environment, record:
1. Device, operating system, browser, assistive technology, and versions if known.
2. Whether the page title and main heading are announced.
3. Whether the prompt field has a meaningful accessible name and role.
4. Whether all controls can be reached and activated without a mouse.
5. Whether focus remains predictable after sending a prompt.
6. Whether the new response is announced or can be located efficiently.
7. Whether headings, paragraphs, lists, links, and code are navigable in a meaningful order.
8. Whether menus, dialogs, file controls, and status messages are understandable.
9. Whether visual-only content has a useful text alternative.
10. Any barrier, workaround, and reproducible steps.

A result can be "works", "works with a workaround", "blocked", or "not tested". Do not infer that a feature is accessible just because one response can be read.

## Lab A: JAWS for Windows

**Goal:** Test a complete prompt-and-response workflow using JAWS with a supported Windows browser.

1. Start JAWS using the student's usual configuration.
2. Open the approved AI tool and review the page title and heading structure.
3. Use JAWS navigation methods familiar to the student to inspect headings, links, buttons, and form fields. Confirm that the prompt input is identified by a meaningful label.
4. Move to the prompt field, enter: "Explain the water cycle in four short steps. Use headings and a numbered list. Do not include a diagram."
5. Submit using the control's announced name or the student's normal keyboard method.
6. Determine whether focus moves, stays, or is lost. Locate the response using heading or reading navigation.
7. Review the response structure. Check whether controls such as copy, stop, regenerate, and new conversation are named and operable.
8. Repeat with a deliberately long response and check whether navigation remains manageable.

**Record:** JAWS version, browser, prompt-field label, response discovery method, focus behavior, and any unlabeled or unreachable controls.

## Lab B: NVDA for Windows

**Goal:** Compare the same workflow with NVDA without assuming it behaves identically to JAWS.

1. Start NVDA and open the approved AI tool in a supported browser.
2. Inspect page landmarks, headings, links, buttons, and form fields using the student's usual NVDA navigation methods.
3. Confirm that the prompt field's accessible name is meaningful.
4. Enter: "Give me three practice questions about fractions. Put each question on a separate numbered line. Do not solve them."
5. Submit the prompt and check whether a status message or new response is announced.
6. Navigate to the response using the student's normal reading and element-navigation methods.
7. Test whether keyboard focus can reach any response actions and return to the prompt field.
8. If the response streams in gradually, check whether announcements are understandable rather than excessively repetitive or silent.

**Record:** NVDA version, browser, announcements, response reading order, keyboard operation, and differences from the JAWS test. Do not treat differences as student error.

## Lab C: VoiceOver on macOS or iOS

**Goal:** Test the AI workflow using VoiceOver on the student's chosen Apple device.

1. Start VoiceOver and open the approved AI tool in the supported browser or app.
2. Review the page or screen title and identify the prompt input and available controls.
3. Use the student's familiar VoiceOver navigation gestures or keyboard commands to move among controls and content.
4. Enter: "Summarize the causes of the seasons in five plain-language sentences. Do not rely on a picture."
5. Submit and determine whether the response is announced, where navigation lands, and how the student can review it again.
6. Check whether menus, dialogs, attachments, and response actions expose useful names and states.
7. On iOS, verify that the workflow can be completed with the student's usual touch gestures and rotor settings. On macOS, verify keyboard access as well.

**Record:** Device and OS, VoiceOver context, navigation method, response announcement, and any gestures or controls that are difficult to discover.

## Lab D: Refreshable braille display

**Goal:** Confirm that the prompt-and-response workflow is understandable and operable through a refreshable braille display paired with the student's screen reader.

1. Connect and configure the display using the student's normal pairing and braille settings.
2. Confirm that focus, cursor routing, panning, and status information behave as expected in a familiar accessible document before opening the AI tool.
3. Navigate to the prompt field and confirm its label is understandable in braille.
4. Enter a short prompt using the student's usual input method, including braille input if supported and preferred.
5. Submit and review the response across display cells. Check punctuation, list numbering, headings, links, and any code or unusual characters.
6. Test panning and cursor routing within a long response. Confirm that the student can locate the beginning and end of the response and return to the prompt.
7. Check whether updates or streaming output interrupt reading or cause the display to jump unexpectedly.
8. If the tool returns a table, chart, image, or complex layout, determine whether an equivalent linear text representation is available.

**Record:** Display make/model if relevant, screen reader, connection mode, braille table and input/output settings if relevant, response structure, panning behavior, and any content that is difficult to interpret.

## Lab E: Compare and report

Use the same prompt and same task in two supported configurations when feasible. Do not rank students or devices. Compare the interface behavior.

| Check | JAWS | NVDA | VoiceOver | Braille display |
|---|---|---|---|---|
| Prompt field has a useful name | | | | |
| Keyboard or device operation works | | | | |
| Response can be found and reread | | | | |
| Headings and lists are understandable | | | | |
| Focus or cursor remains predictable | | | | |
| Visual content has a text alternative | | | | |

## Writing an accessibility bug report

Use this structure:

- **Environment:** device, operating system, browser, assistive technology and version.
- **Starting point:** page or app and the control being used.
- **Steps:** numbered steps another tester can repeat.
- **Expected result:** what should have been announced or happened.
- **Actual result:** what was announced or happened.
- **Impact:** what task is blocked or made difficult.
- **Workaround:** whether another path exists.

Avoid including personal information, student records, or private screenshots/audio in a public bug report.

## Student reflection

1. Which parts of the AI workflow were accessible in your test?
2. Which barriers affected your ability to work independently?
3. Did the response structure remain understandable in speech and braille?
4. What change would make the tool more usable?
5. Why should accessibility testing include the whole workflow, not only the generated text?

## Teacher and facilitator note

Students may use different screen readers, display configurations, browsers, and navigation strategies. Offer the student's usual device and preferred settings. Provide time, accessible instructions, and a non-AI alternative for the learning objective. Do not grade typing speed, navigation speed, or the disclosure of disability-related information. A student report of a barrier is evidence to investigate, not evidence of student failure.
