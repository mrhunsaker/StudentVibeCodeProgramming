# Lesson 12: Design for screen readers and meaningful structure

*Part 3 — Make software accessible*

## Learning objectives

- Explain why controls need meaningful names, roles, and states.
- Recognize headings, landmarks, labels, and semantic HTML.
- Associate instructions and error messages with form fields.
- Make dynamic results and status messages discoverable without relying on visual position.

## Core idea

A screen reader presents information through speech and/or braille. The user needs to understand what a control is, what it does, whether it is selected or disabled, and what changed after an action.

Well-structured content helps users move by headings, landmarks, links, and form controls instead of listening to an entire page from beginning to end. Semantic HTML gives browsers and assistive technologies meaningful information about the purpose of each element.

## Demonstration: Label a form field

A visible label should be connected to its input. Placeholder text is not a substitute for a label because it may disappear when the user starts typing.

```html
<label for="task-name">Task name</label>
<input id="task-name" name="task-name" type="text">
```

A field can also be connected to instructions and an error message:

```html
<label for="due-date">Due date</label>
<input id="due-date" name="due-date" type="text"
       aria-describedby="due-date-help due-date-error">
<p id="due-date-help">Enter a date such as 2026-12-15.</p>
<p id="due-date-error">Enter a valid date.</p>
```

The application must manage the error text and its relationship to the field correctly. Do not show an error that is unrelated to the current field value.

A status message can help communicate the result of an action:

```html
<p id="save-status" role="status" aria-live="polite"></p>
```

The program should update the message when an important operation finishes. Test the announcement with the screen reader and browser combinations your students use.

> [!NOTE]
> A page can look clear while still being confusing to a screen reader. Visual proximity, bold text, and placeholder text do not automatically create programmatic labels or relationships.

## Work with an LLM

> Review this form or interface description: [paste]. Describe what a screen-reader user would encounter when navigating by headings, landmarks, form fields, buttons, and reading order. Identify missing names, roles, states, labels, instructions, and status/error feedback. Suggest semantic HTML where appropriate. Then provide separate test steps for a screen reader and keyboard. Do not claim that the page is accessible until it has been tested.

Ask for an explanation of each HTML element and attribute. Do not accept an ARIA attribute just because the model recommends it; ask what user-facing behavior it is supposed to provide.

## Independent practice

Inspect a teacher-provided form or small web page. Check:

- Page title and main heading.
- Heading levels and landmarks, where used.
- Form field names and associated instructions.
- Button names and purposes.
- Error messages and how they relate to the field.
- Success or status messages after an action.
- Reading order and whether content appears in a sensible sequence.

For a command-line program, check that prompts, errors, and results are presented in a predictable text sequence.

## Access-tech review

- **Keyboard:** reach and operate every field and action in a logical order.
- **Screen reader or braille:** navigate by headings and form controls; confirm the name, purpose, and state of each control. Submit both valid and invalid data and locate the resulting message.
- **Magnification:** ensure labels remain associated visually with fields, focus is easy to locate, and enlarged text does not hide error messages or controls.

## Save as evidence

Save the form markup or a description of the interface, a list of controls and their labels, and results from the screen-reader test. Include the exact browser and screen-reader combination.

## Check your understanding

1. Why is placeholder text not enough to label an input?
2. What information should a screen reader provide for a button?
3. Why should error messages be associated with the field that needs correction?

## Reflection

What is one piece of information that should be announced after a user completes an action?
