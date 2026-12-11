# Lesson 9: Debug with the LLM while staying in control

*Part 2 — Build your first small program*

## Learning objectives

- Capture an exact error message and the smallest relevant code section.
- Ask an LLM to explain a likely cause without rewriting the entire program.
- Make one change at a time.
- Rerun the original test to confirm whether the fix worked.

## Core idea

Debugging is the process of finding and correcting the cause of a problem. An error message is evidence. It may identify the type of problem and where it occurred, but it does not always explain the full cause.

An LLM can help interpret an error and suggest a fix. You should still compare the suggestion with the code, understand the change, and run the test yourself.

## Demonstration: A misspelled variable

The following example contains a mistake:

```python
assignment_name = "Read chapter"
print(assingment_name)
```

The variable is created as `assignment_name`, but the print statement uses `assingment_name`. The names do not match. Python treats them as different names.

Fix the spelling in one place, save the file, and rerun the same program. The goal is to understand why the error happened—not just to make the message disappear.

> [!CAUTION]
> Do not paste passwords, API keys, access tokens, private student records, or confidential source code into an AI chat. Share only the smallest non-sensitive code sample and the error text needed to explain the problem.

## Work with an LLM

> I expected [expected behavior], but I got [actual behavior]. Here is the exact error message and the smallest relevant code section: [paste]. Explain the error in plain language. Identify the most likely cause, suggest the smallest change, and explain how I can test whether the change fixed it. Do not rewrite the whole program or change unrelated code.

Before accepting the suggestion, ask:

- Which line or name is involved?
- Why does the proposed change address the error?
- Could the change affect other behavior?
- Which test should I rerun?

## Independent practice

Use a teacher-provided program with one intentional error. Predict what it should do, run it, capture the error, ask the LLM for help, and decide whether the explanation matches what you see. Make one correction and rerun the original test.

Keep a before-and-after note that explains the mistake and the fix in your own words.

## Access-tech review

- **Keyboard:** locate the error, return to the referenced code line, edit, save, and rerun without a mouse.
- **Screen reader or braille:** preserve the complete error message and line reference. Ask for a plain-language explanation that does not remove the original technical detail.
- **Magnification:** keep the error and relevant code in a navigable view. Confirm that zoom does not hide the save or run controls or make the current line impossible to track.

## Save as evidence

Save the original code, corrected code, exact error message, test result before the fix, and test result after the fix. Do not include secrets or unrelated personal information.

## Check your understanding

1. Why should you capture the exact error message?
2. Why is it better to change one thing at a time?
3. How do you know whether the fix worked?

## Reflection

What would you do if the LLM suggested a change that you could not explain?
