# Lesson 17: Pair-program: plan, implement, test, refactor, and explain

*Part 5 — Become an AI programming partner*

## Learning objectives

- Work with an LLM in small, reviewable steps.
- Ask for tests before and after a code change.
- Use the LLM to help debug, simplify, refactor, explain, and document code.
- Review code changes and decide whether to accept them.
- Retest keyboard, screen-reader, and magnification behavior after a change.

## Core idea

Pair programming is a collaborative process in which participants discuss a task, make changes, and review the result. When one partner is an LLM, the student still supplies the goal, evaluates the plan, checks the code, runs the tests, and decides what to do next.

Useful LLM pair-programming activities include:

- **Explain:** describe what an unfamiliar function or block of code does.
- **Simplify:** identify confusing code and propose a clearer version.
- **Test:** propose test cases for normal, boundary, and invalid conditions.
- **Debug:** interpret an error and suggest a minimal fix.
- **Refactor:** improve the organization of code while preserving behavior.
- **Document:** write comments or instructions that explain how the program is used and tested.

> [!CAUTION]
> Never accept a large unexplained rewrite. Review the change, keep a known-good copy or version-control checkpoint, and run tests yourself. Generated code can remove working behavior or introduce security and accessibility problems.

## Demonstration: Refactor one function safely

Choose one function you understand. First write down what it is supposed to do. Ask the LLM to propose tests that capture the current behavior. Run those tests and record the results. Only then ask for a simpler version.

Compare the old and new code. Ask:

- Does the new code still meet the same requirements?
- Did the model change anything unrelated?
- Are the function name and variable names meaningful?
- Do the original tests still pass?
- Do access-tech tests still pass?

If you cannot explain the new function, ask the model to explain it before moving forward.

## Work with an LLM

> Act as my pair-programming partner. Work on one small task at a time. For each task: restate the goal, identify the file and function affected, propose a plan, show the smallest code change, explain every change, provide tests, and wait for my test results before moving to the next task. Preserve keyboard, screen-reader, and magnification requirements. Do not silently rewrite unrelated code.

## Independent practice

Use the sequence:

1. **Plan:** describe one small task and agree on how to test it.
2. **Implement:** ask for the smallest change that meets the task.
3. **Explain:** ask what changed and why.
4. **Test:** run the relevant tests yourself.
5. **Review:** check behavior, code clarity, and accessibility.
6. **Improve:** request a focused refactor or correction.
7. **Document:** record how to run the program and what was tested.

Complete one change using this sequence. Keep the before-and-after code and test results.

## Access-tech review

- **Keyboard:** complete all programming, review, and test actions with the keyboard.
- **Screen reader or braille:** check that code, test output, errors, and documentation can be read and navigated. Long output should not make it impossible to return to the relevant line or control.
- **Magnification:** inspect changed code and test output at the student's normal zoom. Check focus, line wrapping, and whether changed lines can be identified without losing context.

Rerun the access tests after refactoring. A functionally correct code change can still make the interface harder to use.

## Save as evidence

Keep the task description, approved plan, before-and-after code, tests planned, tests actually run, results, access technology used, and next step.

## Check your understanding

1. What does it mean to refactor code?
2. Why should you write or run tests before refactoring?
3. What remains the student's responsibility when an LLM is a programming partner?

## Reflection

Which pair-programming step helped you understand the code most clearly?
