# Lesson 14: Find and fix barriers in a working program

*Part 4 — Fix accessibility in an existing program*

## Learning objectives

- Describe an accessibility barrier in reproducible steps.
- Prioritize a barrier by its effect on task completion and independence.
- Identify the smallest part of a program that may be responsible.
- Make one targeted improvement and retest the original task.

## Core idea

Improving an existing program is sometimes called remediation or retrofitting. Start with a real task, not a quick visual inspection. Record what you expected, what actually happened, and which access technology you used. Then investigate the smallest part of the program that could be responsible.

A useful issue report helps another person reproduce the problem without guessing.

## Demonstration: A button that cannot be reached

Suppose a form contains an Add button. A mouse user can activate it, but a keyboard user cannot reach it with Tab. A useful report includes:

- **Starting point:** the form is open.
- **Steps:** use Tab to move through each control.
- **Expected:** focus reaches the Add button and shows a visible indicator.
- **Actual:** focus skips the Add button.
- **Impact:** a keyboard user cannot submit the form.
- **Environment:** browser, operating system, and relevant assistive technology.

This report is more useful than saying “the button is broken.”

> [!WARNING]
> A fix for one access method can introduce a new problem for another. After each change, repeat the keyboard, screen-reader, and magnification tests—not only the test that originally failed.

## Work with an LLM

> Act as an accessibility debugging partner. Here is the user task, expected behavior, actual behavior, access technology, environment, and relevant code: [paste only non-sensitive information]. Identify the likely source of the barrier. Explain how you reached that conclusion. Suggest the smallest fix, describe possible side effects, and provide separate keyboard, screen-reader, and magnification retests. Do not rewrite unrelated parts of the program.

Ask the LLM to distinguish what it knows from what it is guessing. Review the proposed code before applying it.

## Independent practice

Choose a small sample app or form. Complete one task using:

1. Keyboard only.
2. A screen reader or braille display.
3. Screen magnification.

Write at least two issue reports. Select one barrier, make one targeted change, and repeat the same test steps. Record whether the issue was fixed, partly fixed, or still present.

## Access-tech review

- **Keyboard:** reproduce and retest the original barrier without a mouse. Check focus order and activation.
- **Screen reader or braille:** verify names, roles, states, reading order, instructions, and feedback after the change.
- **Magnification:** verify the fix does not introduce clipping, tiny controls, overlapping labels, or hidden focus.

## Save as evidence

Keep the original issue report, the code change or design change, and a retest report. Do not include private student information in public issue trackers.

## Check your understanding

1. What details make an accessibility issue reproducible?
2. Why should you make one small change at a time?
3. What tests should be repeated after a fix?

## Reflection

What evidence would convince you that an accessibility barrier was actually fixed?
