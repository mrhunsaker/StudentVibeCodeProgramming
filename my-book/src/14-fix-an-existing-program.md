# Lesson 14: Find and fix barriers in a working program

*Part 4 — Fix accessibility in an existing program*

## Learning objectives

- Describe a reproducible accessibility barrier.
- Prioritize barriers by their effect on task completion.
- Make and test one targeted improvement.

## Core idea

Retrofitting means improving a program that already exists. Start by testing the whole task, recording the barrier, and fixing the smallest responsible part. Retest the original task after each change.

## Demonstration

Suppose a form can be submitted with a mouse, but keyboard users cannot reach the submit action. Record the starting page, navigation steps, expected result, and actual result. Inspect the code for a non-semantic clickable element or missing keyboard behavior.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Act as an accessibility debugging partner. Here is the task, expected behavior, actual behavior, access technology, and relevant code: [paste]. Identify the likely source of the barrier. Suggest the smallest fix, state what might be affected, and give separate keyboard, screen-reader, and magnification retests.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Choose a small sample app. Conduct a keyboard test, a screen-reader review, and a magnification review. Write at least two issue reports. Fix one barrier and repeat the exact test steps to show whether the change worked.

## Access-tech review

Reproduce and retest the barrier without a mouse. Confirm that control names, state, reading order, and feedback remain accurate after the fix. Check that the fix did not introduce clipping, tiny controls, or hidden focus. Record anything not tested.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
