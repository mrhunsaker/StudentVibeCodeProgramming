# Lesson 5: Input, output, variables, and data

*Part 2 — Build your first small program*

## Learning objectives

- Identify input, processing, and output.
- Use a variable to store a value.
- Distinguish text from numeric values.
- Describe why programs should validate user input.

## Core idea

Many programs follow a simple pattern:

1. Receive information from a user or another source.
2. Store or process that information.
3. Produce a result.

A variable is a named place to store a value while a program runs. A descriptive variable name helps you and other programmers understand the code.

## Demonstration: Ask for information

```python
activity = input("What would you like to practice? ")
print("You chose: " + activity)
```

The `input` function displays a prompt and waits for the user to enter text. The result is stored in the variable named `activity`. The `print` function displays a sentence that includes the value.

An important Python detail: `input` returns text, even when the user types digits. To perform arithmetic, you must convert numeric text to a number and handle invalid input.

```python
minutes_text = input("How many minutes will you practice? ")

try:
    minutes = int(minutes_text)
    print("Your practice goal is", minutes, "minutes.")
except ValueError:
    print("Please enter a whole number, such as 15.")
```

The second example uses `int` to convert text to a whole number. The `try` and `except` statements prevent the program from stopping with an error when the user enters something that is not a whole number.

> [!NOTE]
> A program should not assume that every user enters perfect information. A clear prompt and a helpful error message make the next step understandable instead of leaving the user guessing.

## Work with an LLM

> Explain this Python program line by line: [paste code]. Define input, output, variable, string, integer, and validation in student-friendly language. Explain what happens when the user enters letters instead of a number. Suggest one safe change and give me tests for both valid and invalid input. Explain how a screen reader user can locate the prompts, messages, and output.

Ask the model to distinguish text from numbers using examples you can verify.

## Independent practice

Create a small program that asks for a non-sensitive favorite subject or hobby and prints a sentence using the answer. Then create a second version that asks for a number, converts it, and handles invalid input.

Do not ask the program to collect real names, passwords, addresses, grades, health information, or other private data. Keep the exercise data fictional.

## Access-tech review

- **Keyboard:** complete the input-and-run cycle using only the keyboard. Confirm that the user can correct an entry and recover from an error.
- **Screen reader or braille:** ensure each prompt clearly states what information is expected. Check that error and success messages are spoken or available in braille and appear in a predictable order.
- **Magnification:** verify that enlarged prompts, input areas, and results do not overlap or become clipped. Make sure the focus or caret is visible while entering data.

## Save as evidence

Keep both program versions, one valid input example, one invalid input example, and a short explanation of what validation does.

## Check your understanding

1. What is a variable?
2. Why does `input` return text?
3. What should a program do when a user enters invalid data?

## Reflection

What information should your program ask for—and what information does it not need?
