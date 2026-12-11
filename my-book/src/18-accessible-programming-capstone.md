# Lesson 18: Capstone — build and explain an accessible program

*Part 6 — Independent accessible programming project*

## Learning objectives

- Define a problem and write testable functional and accessibility requirements.
- Build a small program in reviewable steps with LLM assistance.
- Demonstrate keyboard, screen-reader, and magnification testing.
- Explain the code, tests, design decisions, limitations, and next steps.
- Distinguish tested behavior from assumptions and untested configurations.

## Core idea

The capstone demonstrates that you can identify a problem, plan a solution, collaborate with an LLM, understand and change code, test behavior, and evaluate accessibility.

The goal is not the largest program or the most impressive AI-generated interface. The goal is a useful program you can explain, operate, test, and improve.

> [!IMPORTANT]
> Your project is not complete just because the code runs. You must show that the intended user task works and document the keyboard, screen-reader, and magnification tests you actually performed. Do not claim support for configurations you did not test.

## Choose a project

Choose a small, text-first program that solves a real but non-sensitive problem. Possible ideas include:

- A study-session planner.
- A reading list.
- A practice log.
- A simple assignment tracker.
- A personal collection catalog using fictional sample data.
- A reminder list that does not store sensitive personal details.

Start with one essential user task. Add optional features only after the first task works.

## Demonstration: Build in milestones

**Milestone 1 — Project brief:** state the user, problem, essential task, inputs, outputs, and privacy boundaries.

**Milestone 2 — Requirements:** write functional requirements and acceptance tests for keyboard, screen-reader, and magnification use.

**Milestone 3 — First working version:** ask the LLM for a plan, approve it, and build one small part at a time.

**Milestone 4 — Functional tests:** test normal, boundary, invalid, and missing input. Record expected and actual results.

**Milestone 5 — Accessibility tests:** complete the same user task by keyboard, with a screen reader or braille display, and with magnification.

**Milestone 6 — Review and explain:** describe how the program works, what you changed, what the LLM helped with, what tests passed, and what remains incomplete.

## Work with an LLM

> I am planning my capstone: [problem and intended users]. Help me create a project brief with the user need, one essential task, core features, inputs, outputs, accessibility requirements, privacy boundaries, and acceptance tests. Then guide me one small step at a time. Explain every code change, ask me to run tests, and do not claim success until I report the results. Keep keyboard, screen-reader, braille, and magnification use in scope.

## Independent practice and submission

Submit:

1. Project brief and requirements.
2. Source code and instructions for running it.
3. Selected prompts and a short record of important LLM-assisted decisions.
4. Functional test cases with expected and actual results.
5. Keyboard test record.
6. Screen-reader and/or braille test record.
7. Magnification test record.
8. A short demonstration or explanation of the code.
9. Known limitations and one next improvement.

Do not include passwords, API keys, private conversations, student records, or personal information in the submission. Use approved tools and fictional data.

## Access-tech review

- **Keyboard:** demonstrate the essential task from beginning to end without a mouse.
- **Screen reader or braille:** demonstrate that inputs, actions, errors, and results are understandable and discoverable in speech or braille.
- **Magnification:** demonstrate the task using the student's normal settings, including enlarged text and a narrow viewport where applicable.

Record the exact software and settings used. Mark unavailable or untested configurations as **not tested**.

## Capstone review questions

- Does the program solve the stated problem?
- Can you explain the important parts of the code?
- Did you write and run meaningful tests?
- Can the essential task be completed with a keyboard?
- Can a screen-reader user understand the controls, messages, and results?
- Can a magnification user keep the content and focus visible?
- What did you change after reviewing the LLM's output?
- What still needs work?

## Reflection

What can you now build or improve that you could not do at the start of the course? What is the next skill you want to develop?
