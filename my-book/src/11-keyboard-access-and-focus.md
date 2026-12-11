# Lesson 11: Design for keyboard access and visible focus

*Part 3 — Make software accessible*

## Learning objectives

- Explain keyboard focus and focus order.
- Identify mouse-only controls, missing focus indicators, and keyboard traps.
- Test a full user task using only a keyboard.
- Describe the difference between reaching a control and operating it.

## Core idea

Keyboard access means users can reach and operate every required control without a mouse. Focus identifies which control will receive the next keyboard action. A visible focus indicator helps users who can see the screen, including many people using magnification, understand where they are.

A logical focus order follows the task. It should not jump unpredictably around the page.

## Demonstration: Test a simple form

Imagine a form with a name field, a due-date field, an Add button, and a list of saved tasks.

A keyboard test should answer:

1. Can you move to the first field?
2. Can you enter text?
3. Can you move to the next field?
4. Can you activate Add?
5. Can you reach and operate actions for each saved task?
6. Can you open and close any menus or dialogs?
7. Can you leave every control or dialog and continue using the page?

For standard web controls, Tab and Shift+Tab typically move focus forward and backward. Enter, Space, and arrow keys have different behavior depending on the control. Do not assume every key has the same meaning everywhere.

> [!WARNING]
> A keyboard trap occurs when a user can move focus into a component but cannot move focus out using the keyboard. A missing or invisible focus indicator can also make a task very difficult even when keyboard activation technically works.

## Work with an LLM

> Review this interface or code: [paste description or code]. Create a keyboard-only test for the complete task. List every control in expected focus order, how to activate it, how to close menus or dialogs, and how to recover from errors. Identify mouse-only behavior, unexpected focus movement, missing visible focus, and keyboard traps. Suggest the smallest code changes and provide retest steps.

Ask the model to explain any unfamiliar HTML or event-handling code. Test the proposed change yourself.

## Independent practice

Use the keyboard to complete the same task you described in Lesson 10. Record the control reached at each step and whether it can be operated.

Try the sequence with Tab, Shift+Tab, Enter, Space, arrow keys, and Escape where appropriate. If a key does not behave as expected, record the control and its announced or visible behavior instead of assuming the key is broken.

## Access-tech review

- **Keyboard:** complete the task without a mouse. Verify that all controls can be reached and activated, focus order is logical, and no trap prevents leaving a component.
- **Screen reader or braille:** listen to the name, role, and state of each control while navigating. Confirm the announced control matches the visible focus.
- **Magnification:** follow the focus indicator at the student's normal zoom. Check that it is not clipped, hidden behind sticky headers, or moved outside the magnified view.

## Save as evidence

Keep the numbered focus sequence, any barrier report, and a retest record after a change. State the browser and operating system used.

## Check your understanding

1. What is keyboard focus?
2. What makes a focus order logical?
3. What is a keyboard trap, and why does it block access?

## Reflection

What would you do if a button is visible but cannot be reached or activated with the keyboard?
