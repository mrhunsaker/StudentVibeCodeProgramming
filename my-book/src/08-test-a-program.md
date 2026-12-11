# Lesson 8: Test a program with examples

*Part 2 — Build your first small program*

## Learning objectives

- Write an expected result before running a test.
- Create typical, boundary, and invalid-input test cases.
- Record actual results and identify differences.
- Explain why a successful single example does not prove that a program works.

## Core idea

A test case is a planned input or action and the result you expect. Testing checks whether a program behaves as intended. A program that works for one example may still fail with an empty value, an unusual value, or incorrect input.

Think about tests before asking the LLM to change the code. That gives you a way to tell whether the change improved the program.

## Demonstration: Test a practice-minute input

Suppose a program asks for a number of practice minutes. Plan tests before running it:

- **Typical input:** `20`. Expected: the program accepts the number.
- **Boundary input:** `0`. Expected: the program responds according to the rule you chose for zero.
- **Invalid input:** `hello`. Expected: the program gives a clear message instead of crashing.
- **Negative input:** `-5`. Expected: the program rejects a value that does not make sense for the task.
- **Empty input:** press Enter without typing. Expected: the program asks for a valid value or explains what is missing.

Be specific about what a correct result means. “It works” is not a test result.

> [!TIP]
> Test an ordinary case, an edge or boundary case, and an invalid case. This simple habit catches many errors before a program becomes more complicated.

## Work with an LLM

> Help me design test cases for this program: [paste code]. Do not change the code. Create a numbered list with the input or action, expected result, and reason for the test. Include a typical case, boundary case, invalid input, and empty input. Keep test names and results understandable when read linearly by a screen reader.

Review the proposed tests. Add any that are missing and correct any expected results that do not match your requirements.

## Independent practice

Run each test yourself. Record:

- Test name.
- Input or action.
- Expected result.
- Actual result.
- Pass, issue, or blocked.
- Notes about what you will investigate.

If actual behavior differs from the expected result, describe the difference before asking the LLM for possible causes. Do not let the model invent test results.

## Access-tech review

- **Keyboard:** run every test and recover from invalid input without a mouse. Confirm the user can edit the value and try again.
- **Screen reader or braille:** make prompts, errors, and results explicit. Confirm that each test result can be located and understood without relying on color or position.
- **Magnification:** ensure test output and records reflow. Check that errors are not shown only as red text, a color change, or a brief visual flash.

## Save as evidence

Save your test list and the actual results. Keep one example where the program passed and one example where it did not behave as expected.

## Check your understanding

1. What is the difference between expected and actual results?
2. Why should a test include invalid input?
3. What does “not tested” mean?

## Reflection

Which test would you add first when someone asks you to trust a program you have never used?
