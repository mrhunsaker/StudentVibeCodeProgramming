# AI Pair-Programming Playbook

## Purpose

Use an LLM as a collaborator while you remain responsible for the program. The process is iterative: plan a small change, inspect it, run a test, review the result, and decide what happens next.

This approach aligns with the workflow explored in DeepLearning.AI's course [Pair Programming with a Large Language Model](https://www.deeplearning.ai/courses/pair-programming-llm), including code simplification, test cases, debugging, refactoring, and code explanation/documentation.

## The seven-step loop

1. **State the task.** Describe one problem or improvement and how you will know it is complete.
2. **Plan before code.** Ask the LLM to restate the task, identify assumptions, name the files/functions affected, and propose a minimal plan.
3. **Implement one small change.** Ask for the smallest useful change. Avoid replacing a whole project when one function or control is responsible.
4. **Explain.** Ask the LLM to explain what changed, why, and what the code does. Ask about unfamiliar syntax.
5. **Test.** Run the program and relevant tests yourself. Compare actual results with expected results.
6. **Review and improve.** Inspect errors, accessibility, readability, and side effects. Refactor only when behavior can be preserved and retested.
7. **Document.** Record how to run the program, what each important part does, known limitations, and tests performed.

## Prompt pattern

> Act as my pair-programming partner. The task is: [one task]. The existing behavior is: [what currently happens]. The expected behavior is: [what should happen]. First restate the task and ask clarifying questions. Then propose a small plan. Do not write code until I approve the plan. When you do write code, explain each change, identify the file and function, provide tests, and wait for my results before moving to the next task. Keep keyboard, screen-reader, and screen-magnification requirements in scope.

## Accessibility review prompts

**Keyboard:** List each control and action in this workflow. Explain how a keyboard user reaches and operates it. Identify mouse-only behavior, illogical focus movement, and keyboard traps. Give repeatable tests.

**Screen reader:** Describe the expected names, roles, states, heading structure, form labels, reading order, errors, and status feedback. Explain how a screen-reader user finds newly displayed results.

**Magnification:** Review text resize, reflow, clipped or overlapping content, focus visibility, contrast, and controls that disappear at high zoom. Give a repeatable test at enlarged settings and a narrow viewport.

## Review questions before accepting code

- Does the change solve the stated task?
- Can I explain the code in my own words?
- Did I run the tests, or am I relying on the LLM's statement that they pass?
- Did the change introduce errors or remove working behavior?
- Can a keyboard user complete the task?
- Can a screen-reader user understand the controls, messages, and output?
- Can a magnification user find the current focus and read the content?
- Did I keep credentials, private data, and unapproved student information out of the prompt?

## Stop conditions

Stop and ask for help when the model proposes code you cannot explain, recommends disabling security or access features, requests private information, invents a test result, makes broad changes unrelated to the task, or suggests a workflow that has not been tested with the intended access technology.

## Work log

For each change, record: task, approved plan, files/functions changed, tests planned, tests actually run, results, access technology used, issues found, and next step. A blank test record means “not tested,” not “passed.”
