# Lesson 12: Design for screen readers and meaningful structure

*Part 3 — Make software accessible*

## Learning objectives

- Explain why controls need meaningful labels.
- Recognize headings and semantic structure.
- Make a result or status message available without relying on visual position.

## Core idea

A screen reader communicates interface information through speech and/or braille. Meaningful headings, labels, button names, status messages, and reading order help users understand what a program contains and what has changed.

## Demonstration

In a web form, connect visible label text to its input. Use a real heading for the page title and a real button for an action. When an action finishes, provide a text status message that assistive technology can discover. Do not use placeholder text as the only label.

**Example code**

```python
<label for="task-name">Task name</label>\n<input id="task-name" name="task-name" type="text">
```

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Review this form or interface description: [paste]. Explain what a screen-reader user would encounter when navigating by headings, form fields, buttons, and reading order. Identify missing or unclear labels and status feedback. Suggest semantic HTML where appropriate, then give a test plan for at least one screen reader.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Inspect a teacher-provided form or small web page. Check the page title, main heading, field labels, button names, error messages, and success messages. For a command-line program, check whether prompts, errors, and results are announced in a predictable sequence.

## Access-tech review

Reach every field and action by keyboard in logical order. Navigate by headings and form controls; confirm labels and newly displayed results can be found. With magnification, ensure labels remain with fields and errors are not identified only by color.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
