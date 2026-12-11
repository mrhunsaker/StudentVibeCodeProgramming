# Lesson 9: Debug with the LLM while staying in control

*Part 2 — Build your first small program*

## Learning objectives

- Capture the exact error message and relevant code.
- Ask for a likely cause and a minimal fix.
- Run the same test again to confirm the repair.

## Core idea

Debugging is finding and correcting the cause of a problem. Error messages provide clues. The LLM can help interpret them, but you should understand and verify the proposed fix.

## Demonstration

A `NameError` may occur when code refers to a variable name that has not been defined. Compare the spelling of the variable in the assignment and the line that uses it. Change one thing at a time, then rerun the test.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> I expected [expected behavior], but I got [actual behavior]. Here is the exact error message and the smallest relevant code section: [paste]. Explain the error in plain language. Identify the most likely cause, suggest the smallest change, and explain how I can test whether the change fixed it. Do not rewrite the whole program.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Use a teacher-provided, intentionally flawed short program. Predict its behavior, run it, capture the error, ask the LLM for help, decide whether the suggestion makes sense, and rerun the original test. Keep a short before-and-after note.

## Access-tech review

Reach the error output, move to the relevant line, edit, save, and rerun without a mouse. Preserve the full error text and line reference for the screen reader. At high zoom, keep the error and relevant code visible where practical and do not hide save/run controls.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
