# Lesson 17: Pair-program: plan, implement, test, refactor, and explain

*Part 5 — Become an AI programming partner*

## Learning objectives

- Work in small, reviewable steps.
- Use tests before and after a code change.
- Ask for refactoring and documentation without losing behavior.

## Core idea

Pair programming with an LLM is an iterative partnership. You set the goal, inspect the plan, request a small change, test the result, and decide what to do next. An LLM can help simplify code, write tests, debug, refactor, and explain or document code—but you remain the decision-maker.

## Demonstration

Take one function from your project. Ask the LLM to explain it, identify one confusing part, and suggest a simpler version. Before replacing the original, ask for tests that capture its current behavior. Run those tests before and after refactoring.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Act as my pair-programming partner. Work on one small task at a time. For each task: restate the goal, identify the file and function affected, propose a plan, show the smallest code change, explain it, provide tests, and wait for my test results before moving on. Preserve keyboard, screen-reader, and magnification requirements. Do not silently rewrite unrelated code.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Use the sequence Plan → Implement → Test → Review → Improve → Document. Ask the LLM to add one feature, generate test cases, interpret a failure, suggest a refactor, and write a short explanation for another student. Review each change and run the tests yourself.

## Access-tech review

Verify all programming and testing actions by keyboard. Ensure code and test output can be read and navigated with a screen reader, including long errors. Inspect code changes and output at high zoom; rerun access tests after a refactor.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
