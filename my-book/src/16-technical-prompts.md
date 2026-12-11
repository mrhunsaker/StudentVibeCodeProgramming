# Lesson 16: Move from plain-language prompts to technical instructions

*Part 5 — Become an AI programming partner*

## Learning objectives

- Translate a plain-language goal into technical requirements.
- Use terms such as function, input, output, data structure, and test accurately.
- Ask the LLM to plan before generating code.
- Request accessibility evidence alongside technical implementation.

## Core idea

As you learn programming, you gain words that make your prompts more precise. Technical language is useful when it describes something you understand or need the model to explain. You do not need to use jargon to sound like a programmer.

A strong prompt links the user's goal to the technical design and the tests that will show whether the design works.

## Demonstration: Improve a prompt in stages

**Plain language:** “Help me make a program to track assignments.”

**More specific:** “Build a small assignment tracker. A user should be able to add an assignment, enter a due date, list saved assignments, and mark an assignment complete.”

**Technical:** “Use Python. Separate adding, listing, and completing assignments into functions. Validate dates and handle invalid input. Keep the first version text-based. Include test cases for valid, missing, and invalid values. Explain each function and describe how I can run the tests.”

**Accessibility requirements:** “The workflow must be keyboard-operable. Prompts and results must be understandable with a screen reader. Any interface controls must have meaningful labels and status feedback. The interface must remain usable with screen magnification and enlarged text.”

Each version adds useful detail. None of them should ask for features you do not need.

> [!TIP]
> Use technical terms when they help you specify a design or ask a precise question. When you are unsure about a term, ask the model to define it and show a small example before using it in a larger request.

## Work with an LLM

> I want to build [goal]. First, restate the goal in plain language. Then propose a simple design with inputs, outputs, functions, data structures, validation, and error cases. Include functional tests and keyboard, screen-reader, and magnification acceptance criteria. Explain unfamiliar technical terms. Do not write the full program until I approve the plan.

After approving the plan, ask for only one function or feature at a time.

## Independent practice

Create three versions of a prompt for the same idea:

1. Plain-language request.
2. Requirements-based request.
3. Technical request with language, functions, input/output, error cases, tests, and accessibility criteria.

Compare the responses. Which version made the design easiest to understand and verify? Which version caused the model to assume details you had not specified?

## Access-tech review

- **Keyboard:** request steps for the exact approved editor and verify them in that environment. Do not assume the model knows your shortcut configuration.
- **Screen reader or braille:** ask for explanations in numbered, line-referenced sections. Keep code and prose separated so the code can be reviewed accurately.
- **Magnification:** keep code samples short enough to inspect and check that the review interface supports zoom, reflow, and visible focus.

## Save as evidence

Save the three prompts, compare their responses, and record the technical terms you can now explain in your own words.

## Check your understanding

1. How does a technical prompt differ from a vague request?
2. Why should you ask for a plan before code?
3. What should you do when you do not understand a technical term?

## Reflection

Which technical term helped you communicate your idea more clearly?
