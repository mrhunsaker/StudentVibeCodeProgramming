# Lesson 3: Review an AI answer before you trust it

*Part 1 — From an idea to a working solution*

## Learning objectives

- Compare an AI response with your requirements.
- Identify assumptions, omissions, and unsupported claims.
- Ask for explanations in smaller steps.
- Describe evidence that would show whether a proposed solution works.

## Core idea

An LLM can produce an answer that sounds certain even when it is incomplete or wrong. It may misunderstand the task, invent a feature, overlook an important case, or claim that something is accessible without testing it.

Treat the response as a draft from a collaborator. You are the reviewer and decision-maker.

> [!WARNING]
> Do not accept a statement such as “this is fully accessible” as evidence. Accessibility has to be tested with the actual task, software, device, and access technology. A model cannot perform a test simply by describing one.

## Demonstration: Review a proposed assignment tracker

Compare the response with your requirements. Ask:

- Can a user add the information required?
- Can the user review, update, and remove an item if those actions are required?
- What happens when a field is blank?
- What happens when the date or other input is invalid?
- Does the design explain how information is saved?
- Can every action be completed by keyboard?
- Are controls and messages understandable with a screen reader?
- Can a person using magnification keep the current control and information in view?

For each requirement, identify what evidence the response provides. A sentence that says “keyboard friendly” is not evidence that every action works without a mouse.

## Work with an LLM

> Compare your proposed design with these requirements: [paste your requirements]. For each requirement, state whether the design appears to address it, what evidence in the design supports that conclusion, and what still needs a test. List assumptions and unanswered questions separately. Do not claim accessibility or successful operation without test evidence. Do not write code yet.

Ask the model to explain any unfamiliar phrase. If two requirements conflict, ask it to describe the trade-off rather than silently choosing one.

## Independent practice

Create a review with these headings:

- Requirement.
- Evidence in the AI response.
- What is missing or uncertain.
- My decision.
- How I would test it.

Choose at least one requirement that the model overlooked. Ask for a revision and compare the revised response with your original requirements. Do not let the model change the requirements just to make its answer look successful.

## Access-tech review

- **Keyboard:** navigate the whole review activity without drag-and-drop, pointer-only selection, or controls that cannot be activated from the keyboard.
- **Screen reader or braille:** request plain text with meaningful headings and lists. Check that the chat answer can be located, reread, and compared against your requirements.
- **Magnification:** inspect long responses and code samples at your normal magnification. Check whether lines wrap and whether you can keep the requirement you are reviewing in view.

## Save as evidence

Save the requirements review and one example of a model suggestion you accepted, rejected, or revised. State why you made that decision.

## Check your understanding

1. Why is a confident AI response not necessarily correct?
2. What is the difference between a claim and evidence?
3. How could you test the claim that a program supports keyboard use?

## Reflection

What is one question you should ask before using code that an LLM generated?
