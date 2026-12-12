# Lesson 20: Handle errors, organize code, and test changes

*Extension unit — Python foundations*

## Learning objectives

- Distinguish a syntax error, a runtime exception, and an incorrect result.
- Use a narrow `try`/`except` block to handle an expected input or file error.
- Explain why functions and modules make a program easier to maintain.
- Write a repeatable test for a function.
- Verify an LLM-suggested change with tests and manual review.

## Core idea

Errors are information about what happened. A useful program anticipates ordinary failure cases, reports them clearly, and avoids hiding defects. Functions give a task a name. Modules let related functions live in separate files. Tests make expected behavior repeatable.

## Three kinds of problems

- **Syntax error:** Python cannot parse the source code, such as a missing colon.
- **Runtime exception:** the program starts but an operation fails, such as converting the text `"tomorrow"` to an integer.
- **Logic error:** the program runs but produces the wrong answer, such as marking an assignment complete when the user selected a different item.

Read the full error message. Identify the exception type and the line where it occurred. Do not change several unrelated lines at once.

## Demonstration: Validate conversion

```python
def read_positive_number(raw_value):
    try:
        number = int(raw_value)
    except ValueError:
        return None

    if number <= 0:
        return None
    return number
```

The `try` block contains only the conversion that may raise `ValueError`. The program returns `None` when the text is not an integer or the value is not positive. A calling function can then display a helpful message.

> [!WARNING]
> Avoid a broad `except:` or `except Exception:` that silently catches every problem. It can hide programming defects and make debugging difficult. Catch the specific exception you expect, and provide a clear response or let unexpected errors remain visible during development.

## Demonstration: Keep functions focused

A function should have a clear purpose, useful parameters, and a meaningful return value. For example, a function that validates a title should not also print a menu, write a file, and change unrelated records.

```python
def normalize_title(raw_title):
    title = raw_title.strip()
    if not title:
        return None
    if len(title) > 80:
        return None
    return title
```

This function can be tested without starting the entire application.

## Demonstration: A simple unit test

Save the function in `title_tools.py`. Create a folder named `tests` and save this test as `test_title_tools.py`:

```python
import unittest

from title_tools import normalize_title


class NormalizeTitleTests(unittest.TestCase):
    def test_removes_outer_spaces(self):
        self.assertEqual(normalize_title("  Read chapter  "), "Read chapter")

    def test_rejects_blank_title(self):
        self.assertIsNone(normalize_title("   "))


if __name__ == "__main__":
    unittest.main()
```

Run the tests from the project folder:

```sh
python -m unittest discover -s tests -v
```

A passing test means that the tested example behaved as expected. It does not prove that every possible input works or that the interface is accessible.

> [!NOTE]
> A unit test checks a defined piece of behavior under the conditions in that test. It does not replace testing the whole user task, keyboard operation, screen-reader/braille behavior, or magnification.

## Organize code into a module

When a program grows, move a group of related functions into a module. Import only what the program needs. Keep the main program responsible for coordinating the user task, and keep reusable logic in focused functions.

Do not split a tiny program into many files just to appear advanced. Organization should make the code easier to understand, test, and change.

## LLM collaboration prompt

> Review this function and the tests I wrote: [paste code and tests]. First explain the current behavior. Identify one likely edge case. Propose the smallest code change and a test that would fail before the change and pass afterward. Do not claim the test passed; I will run it and report the result.

## Independent practice

1. Write a function that validates a non-empty label of at most 40 characters.
2. Write tests for a normal value, outer spaces, blank input, and an overlong value.
3. Introduce a deliberate syntax error, run the program, and locate the reported line.
4. Introduce a logic error in a testable function, observe the failing test, and fix it.
5. Move the validation function into a separate module and rerun the tests.
6. Record the command, test names, result, and any cases not tested.

## Access-technology review

- **Keyboard:** run tests and move between the reported source line and terminal using keyboard commands.
- **Screen reader/braille:** confirm that exception type, file name, line number, and test failure are discoverable. Read punctuation and indentation in the test file.
- **Magnification:** keep failure messages and the relevant source line trackable; avoid relying on side-by-side panes if they force excessive panning.
- **Equivalent access:** if an IDE test explorer is difficult to use, run the documented text command in the terminal.

## Save as evidence

Save the function, its tests, the command you ran, the actual test output, and a short explanation of one defect or edge case. Mark any test you did not run as **not tested**.

## Knowledge check

1. Why should an exception handler be narrow?
2. What is the difference between a runtime exception and a logic error?
3. Why is a small function easier to test than an entire interactive application?
4. What does a passing unit test establish—and what does it not establish?

## Reflection

Describe one defect you found with a test. What evidence showed that your fix addressed the defect without changing unrelated behavior?
