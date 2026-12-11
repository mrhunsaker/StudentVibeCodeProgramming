# Lesson 10: Accessibility is a requirement, not a decoration

*Part 3 — Make software accessible*

## Learning objectives

- Describe keyboard access, screen-reader access, and magnification needs.
- Identify barriers in a complete user workflow.
- Convert a general accessibility concern into a testable requirement.
- Explain why access needs must influence the design before coding begins.

## Core idea

Accessibility means designing information and controls so people with different ways of accessing information can use them. A person may use a keyboard, a screen reader, a refreshable braille display, a screen magnifier, or a combination of methods.

These methods reveal different kinds of barriers. A mouse-only menu is a keyboard barrier. An input with no programmatic label is a screen-reader barrier. Text that clips when enlarged is a magnification barrier. A single program can have all three.

## Demonstration: Make “accessible” measurable

The requirement “the app should be accessible” is too vague to test. Replace it with observable statements:

- A user can complete every essential action without a mouse.
- Every form field has a meaningful label that is available to assistive technology.
- Keyboard focus is visible and follows a logical order.
- Error and success messages are available as text and can be found with a screen reader.
- Text can be enlarged and the layout remains usable at narrow viewport widths.
- Meaning is not communicated by color alone.

A good requirement names the task, the expected behavior, and how the behavior will be checked.

> [!IMPORTANT]
> Accessibility is part of what the program must do. Do not first build a sighted, mouse-only version and assume that an LLM can make it accessible with one final prompt.

## Work with an LLM

> Review this proposed feature: [describe it]. Identify possible barriers for (1) a keyboard user, (2) a screen-reader user who may use speech or braille, and (3) a person using screen magnification. Convert each concern into a measurable requirement and a repeatable test. Separate design suggestions from things that must be tested. Do not claim standards conformance.

Ask the LLM to make vague requirements more specific. Decide whether each suggested test really checks the requirement.

## Independent practice

Choose a familiar app or teacher-provided sample. Describe one complete task, from opening the app to reaching the result. Identify where a user might have to:

- See a control that has no text equivalent.
- Use a mouse or drag an item.
- Guess what an unlabeled field means.
- Hear or see an unexplained status change.
- Track a small visual indicator.
- Read text that is clipped or hidden when enlarged.

Write one requirement and one test for each barrier you identify.

## Access-tech review

- **Keyboard:** trace the complete task and record every action. Identify any step that requires a pointer or cannot be activated.
- **Screen reader or braille:** check headings, labels, control names, reading order, and status/error messages.
- **Magnification:** check text resizing, reflow, contrast, focus visibility, clipping, and controls that move outside the viewport.

## Save as evidence

Save a user-task description and at least three accessibility requirements—one for keyboard use, one for screen-reader use, and one for magnification—with a test for each.

## Check your understanding

1. Why is “make the app accessible” not a testable requirement?
2. Give one keyboard barrier and one screen-reader barrier.
3. Why should magnification be tested on the complete task?

## Reflection

Which access requirement would you include in the very first project plan, and how would you test it?
