# Lesson 2: Explain your idea in plain language

*Part 1 — From an idea to a working solution*

## Learning objectives

- Describe an intended user and the task they need to complete.
- Separate essential features from optional ideas.
- Explain what information goes into a program and what result should come out.
- Ask clarifying questions before requesting code.

## Core idea

A useful prompt is a short requirements conversation. You do not need technical language at first. You do need to explain the goal, the intended user, the information the program receives, what it should do, what it should produce, and any limits that matter.

A prompt should reduce ambiguity. It should not become a long list of unrelated features.

## Demonstration: Improve a vague request

The request “make me a homework app” leaves many questions unanswered. A clearer first request might be:

- **User:** a student managing school tasks.
- **Problem:** it is easy to forget what is due.
- **Input:** a task description and due date.
- **Output:** a list of saved tasks, including due dates.
- **Required actions:** add a task, list tasks, mark a task complete.
- **Limits:** use fictional examples; keep the first version small.
- **Accessibility:** every action must work by keyboard; fields need meaningful labels; messages must be understandable to a screen reader; text and controls must remain usable with magnification.

This description gives the LLM a much clearer task while keeping you in charge of the features.

> [!TIP]
> Ask the LLM to restate your requirements and ask questions before it writes code. Correcting a misunderstanding in the plan is usually easier than finding it after the model has generated a large program.

## Work with an LLM

> Help me plan a small program for this problem: [describe the problem]. First, restate the problem in everyday language. Then ask up to five clarifying questions about the user, input, output, required actions, and accessibility. After I answer, create a short requirements list with essential features and optional features separated. Do not write code until I approve the requirements.

Answer the questions one at a time. If you do not know an answer, say so and ask the model to explain the options in plain language.

## Independent practice

Return to the problem you chose in Lesson 1. Create a requirements list using these headings:

1. User and goal.
2. Problem to solve.
3. Information entered.
4. Result the program should produce.
5. Essential actions.
6. Accessibility requirements.
7. Privacy and safety limits.
8. Features that can wait.

Ask the LLM to identify missing details. Accept, reject, or revise each suggestion. Write one sentence explaining why each essential feature belongs in the first version.

## Access-tech review

- **Keyboard:** confirm you can edit the prompt, move through the response, and submit follow-up questions without pointer-only controls.
- **Screen reader or braille:** ask the model to return its questions as a numbered list with one question per item. Check that labels and controls in the chat interface are announced meaningfully.
- **Magnification:** review the prompt and long response at your usual magnification. Check line wrapping, focus visibility, and whether controls overlap or disappear.

## Save as evidence

Keep your revised requirements list and the final prompt. Mark each requirement as essential, optional, or not yet decided.

## Check your understanding

1. What information should a prompt include before code is generated?
2. Why is it useful to separate essential and optional features?
3. Give one accessibility requirement that can be tested.

## Reflection

Which part of your original idea became clearer after you answered the LLM's questions?
