# Lesson 10: Accessibility is a requirement, not a decoration

*Part 3 — Make software accessible*

## Learning objectives

- Describe keyboard access, screen-reader access, and magnification needs.
- Identify a barrier in a program workflow.
- Turn an access need into a testable requirement.

## Core idea

Accessibility means people with different ways of accessing information can use the program. A student may navigate by keyboard, listen with a screen reader, read with a magnifier, or combine methods. Accessible design begins with the task and requirements.

## Demonstration

“The app should be accessible” is too vague. Stronger requirements include: every action can be completed using the keyboard; each input has a programmatic label; at 200% text zoom no content or control is lost; and messages do not rely on color alone.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Review this proposed feature: [describe it]. Identify barriers that could affect a keyboard user, a screen-reader user, and a person using screen magnification. Convert each concern into a requirement and a test. Keep requirements specific and do not claim conformance based on a guess.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Choose a familiar app or teacher-provided sample. Describe one task from start to finish. Identify where a student might have to see a control, use a mouse, interpret an unlabeled field, or track a small visual indicator. Write one requirement and one test for each barrier.

## Access-tech review

Trace the complete task by keyboard. Check labels, structure, reading order, and feedback with a screen reader. Check resize, reflow, contrast, focus visibility, and obscured content with magnification. Test a whole task rather than inspecting one control in isolation.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
