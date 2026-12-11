# Accessibility and Release Checklist

Use this checklist for student projects and course updates. A checkbox is evidence only when the listed test was actually performed. Record **not tested** when a configuration was unavailable.

> [!WARNING]
> Do not check an item because the code appears to support it, an LLM says it is accessible, or an automated scan reports no issue. Check it only after the stated task has been performed with the relevant access method.

## Before coding

- [ ] The intended user and essential task are described.
- [ ] Functional requirements are written in observable terms.
- [ ] Keyboard access is a requirement for every essential action.
- [ ] Screen-reader names, roles, states, structure, and feedback are planned.
- [ ] Magnification, text enlargement, reflow, focus visibility, and contrast are planned.
- [ ] Visual information has a meaningful text equivalent.
- [ ] Data collection is minimized; no unnecessary personal information is requested.

## During coding

- [ ] Use semantic controls and meaningful labels.
- [ ] Keep a logical reading and focus order.
- [ ] Do not rely on color, position, sound, or hover alone to convey meaning.
- [ ] Ensure errors and status changes are available as text.
- [ ] Keep code understandable and changes small enough to review.
- [ ] Ask the LLM to explain generated code before accepting it.
- [ ] Test after each meaningful change.

## Before release

- [ ] The program builds or runs in the intended environment.
- [ ] Core functions have expected results and test cases.
- [ ] Keyboard-only testing covers the complete task.
- [ ] Screen-reader testing covers inputs, controls, errors, and output.
- [ ] Braille is reviewed when it is part of the intended workflow.
- [ ] Magnification/low-vision testing checks text resizing, reflow, focus, and contrast.
- [ ] Content remains understandable in linear speech and braille.
- [ ] No required control or message is hidden, clipped, or available only visually.
- [ ] Known limitations and untested configurations are documented.
- [ ] A student or reviewer using the relevant access method has had an opportunity to provide feedback.

## Release decision

Do not describe a program as “fully accessible” based only on automated checks, source inspection, or a successful build. State which tasks and configurations were tested, what passed, what remains unresolved, and what alternatives are available. Accessibility is evaluated in context of real users, devices, software, and tasks.

## Issue severity

- **Blocker:** an essential task cannot be completed.
- **High:** a major function is unavailable or requires substantial assistance.
- **Moderate:** the task is possible but a barrier causes significant effort or loss of independence.
- **Low:** a minor inconvenience that does not materially prevent task completion.

For every issue, record environment, starting point, reproducible steps, expected result, actual result, impact, workaround, and suggested fix.
