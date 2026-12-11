# Lesson 15: Write accessibility requirements before coding

*Part 4 — Build accessibility in from the start*

## Learning objectives

- Write functional and accessibility requirements.
- Turn each requirement into an acceptance test.
- Prioritize the essential task before optional features.

## Core idea

Designing access into the first version is often easier than repairing a barrier later. Requirements should describe the task the user must complete and how you will prove that the program supports it.

## Demonstration

For an assignment tracker, requirements might include: add and list assignments; give every field a visible and programmatic label; allow every task using a keyboard; announce validation errors and save status; preserve readable order; and remain usable at 200% zoom.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Help me create a short requirements document for this project: [describe project]. Include user goals, functional requirements, keyboard requirements, screen-reader requirements, magnification requirements, privacy boundaries, and acceptance tests. Separate must-have features from optional ideas. Ask clarifying questions before proposing code.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Write a one-page plan for a small program. For each requirement, describe a test another student could repeat. Ask the LLM to identify vague words such as “easy,” “clear,” or “accessible” and replace them with observable behavior.

## Access-tech review

Plan a keyboard test for every required action. Plan a speech/braille test for every input, action, error, and result. Include text resize, reflow, focus visibility, and contrast checks. Do not postpone these requirements until the end.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
