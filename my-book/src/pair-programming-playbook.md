# AI Pair-Programming Playbook

## Purpose

Use an LLM as a collaborator while you remain responsible for the program. The process is iterative: plan a small change, inspect it, run a test, review the result, and decide what happens next.

The [DeepLearning.AI course Pair Programming with a Large Language Model](https://www.deeplearning.ai/courses/pair-programming-llm) provides a useful model for using an LLM to simplify code, write tests, debug, refactor, and explain or document code.

## The seven-step loop

1. **State the task.** Describe one problem or improvement and how you will know it is complete.
2. **Plan before code.** Ask the LLM to restate the task, identify assumptions, name the files/functions affected, and propose a minimal plan.
3. **Implement one small change.** Ask for the smallest useful change. Avoid replacing a whole project when one function or control is responsible.
4. **Explain.** Ask the LLM to explain what changed, why, and what the code does. Ask about unfamiliar syntax.
5. **Test.** Run the program and relevant tests yourself. Compare actual results with expected results.
6. **Review and improve.** Inspect errors, accessibility, readability, and side effects. Refactor only when behavior can be preserved and retested.
7. **Document.** Record how to run the program, what each important part does, known limitations, and tests performed.

> [!IMPORTANT]
> Do not tell the model to continue making changes until it “works” without reviewing each change. Keep the task small and make the model wait for your test results before moving on.

## Prompt patterns

**Plan before code**

> My goal is [goal]. The current behavior is [current behavior]. The expected behavior is [expected behavior]. Ask clarifying questions, then propose a short plan. Do not write code until I approve the plan.

**Implement a small change**

> Implement only [one change] in [file/function]. Show the minimal code change, explain each part, and identify any assumptions. Do not change unrelated files or behavior.

**Create tests**

> Propose tests for typical, boundary, missing, and invalid input. For each test, state the input/action, expected result, and why the test matters. Do not modify code yet.

**Debug**

> I expected [expected] and observed [actual]. Here is the exact error and smallest relevant code section: [code]. Explain the likely cause, suggest a minimal fix, and give me a retest plan. Do not rewrite the program.

**Refactor**

> Explain what this function does. Suggest one way to make it easier to read while preserving behavior. First identify tests that should pass before and after the refactor. Wait for me to run them.

**Document**

> Write a short explanation of this code for a student who is learning programming. Explain inputs, outputs, important functions, assumptions, how to run it, and tests that have actually been performed. Do not claim that an untested feature works.

## Accessibility review prompts

**Keyboard:** List each control and action in this workflow. Explain how a keyboard user reaches and operates it. Identify mouse-only behavior, illogical focus movement, missing visible focus, and keyboard traps. Give repeatable tests.

**Screen reader:** Describe the expected names, roles, states, heading structure, form labels, reading order, errors, and status feedback. Explain how a screen-reader user finds newly displayed results. Distinguish design review from actual testing.

**Magnification:** Review text resize, reflow, clipped or overlapping content, focus visibility, contrast, and controls that disappear at high zoom. Give repeatable tests at enlarged settings and a narrow viewport.

## Code review before accepting a change

- Does the change solve the approved task?
- Can I explain the code in my own words?
- Did I review every changed file or function?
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
