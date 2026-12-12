# Lesson 15: Write accessibility requirements before coding

*Part 4 — Fix barriers and design accessibility-first*

## Learning objectives

- Write functional and accessibility requirements before implementation.
- Turn each requirement into an acceptance test.
- Prioritize the essential task before optional features.
- Explain how early accessibility decisions reduce rework.

## Core idea

Accessibility is easier to plan when the team describes how users will complete a task before code is written. A requirement should describe observable behavior. An acceptance test should show how someone can check that behavior.

Avoid statements such as “the page should be easy” or “the app should work for everyone.” Specify the action, result, and test.

## Demonstration: Plan an assignment tracker

A first release might have only three features:

1. Add an assignment with a title and due date.
2. List saved assignments.
3. Mark an assignment complete.

Then create access requirements:

- **Keyboard:** all three actions work without a mouse; focus order is logical and focus is visible.
- **Screen reader:** every input and button has a meaningful name; validation errors identify the field; status messages can be found.
- **Magnification:** text can be enlarged; controls do not overlap; ordinary content reflows; focused controls remain visible.
- **Privacy:** the program does not ask for a student's full name, school login, or other personal data when that information is not needed.

> [!IMPORTANT]
> Write acceptance tests before asking the LLM to generate the full program. A requirement that has no test is difficult to verify and easy for a model to overlook.

## Work with an LLM

> Help me create a short requirements document for this project: [describe project]. Include user goals, essential features, inputs, outputs, keyboard requirements, screen-reader requirements, magnification requirements, privacy boundaries, and acceptance tests. Separate must-have features from optional ideas. Identify vague requirements and ask clarifying questions before proposing code.

Review the requirements yourself. Remove features that do not support the user's main task.

## Independent practice

Write a one-page project plan with:

- User and task.
- Three or fewer essential features for the first version.
- Information entered and results produced.
- Keyboard acceptance tests.
- Screen-reader and braille acceptance tests.
- Magnification and reflow acceptance tests.
- Privacy and safety boundaries.
- Features deliberately deferred.

Ask a classmate or teacher to follow the tests without you explaining them. Revise any test that is unclear.

## Access-tech review

- **Keyboard:** every required action has a planned keyboard test.
- **Screen reader or braille:** every field, action, error, and result has a planned announcement or navigation test.
- **Magnification:** the plan includes text resizing, zoom, reflow, focus visibility, and contrast checks using the target student's settings.

## Save as evidence

Save the project requirements and acceptance tests. Mark each as not tested until a person has performed the test.

## Check your understanding

1. What makes an accessibility requirement testable?
2. Why should the first version have only a few essential features?
3. What is an acceptance test?

## Reflection

Which accessibility requirement would be hardest to add after a program is already built?
