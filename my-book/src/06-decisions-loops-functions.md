# Lesson 6: Make decisions, repeat steps, and organize tasks

*Part 2 — Build your first small program*

## Learning objectives

- Explain how a conditional chooses what a program does.
- Recognize a loop that repeats an instruction.
- Explain why a function is useful.
- Read and describe indentation in Python.

## Core idea

Three programming structures appear in many useful programs:

- A **conditional** makes a decision based on a condition.
- A **loop** repeats an instruction or group of instructions.
- A **function** groups instructions under a meaningful name so they can be used more than once.

These structures make it possible to build programs that do more than display a single message.

## Demonstration 1: Make a decision

```python
minutes = 20

if minutes >= 15:
    print("Practice goal reached")
else:
    print("Keep going")
```

The condition `minutes >= 15` asks whether the value is at least 15. If it is true, Python runs the first indented block. Otherwise, it runs the `else` block.

## Demonstration 2: Repeat a task

```python
subjects = ["math", "science", "history"]

for subject in subjects:
    print(subject)
```

The `for` loop works through the list one item at a time. The indented instruction runs once for each item.

## Demonstration 3: Give a task a name

```python
def describe_goal(minutes):
    if minutes >= 15:
        return "Practice goal reached"
    return "Keep going"

message = describe_goal(20)
print(message)
```

The function `describe_goal` accepts a value named `minutes` and returns a message. The program can call this function whenever it needs the same decision.

> [!TIP]
> Ask for one concept at a time. First explain the conditional, then the loop, then the function. A screen-reader user may find a shorter, line-by-line explanation easier to review than a long explanation of three new structures at once.

## Work with an LLM

> Teach me the Python [conditional / loop / function] in this example: [paste code]. Explain each line, indentation level, and punctuation mark. First explain what the code does in everyday language. Then give me two small changes to predict before running it. Do not introduce another programming concept until I can explain this one.

## Independent practice

1. Change the value of `minutes` and predict the conditional's result before running the code.
2. Add one item to the `subjects` list and predict how many times the loop will run.
3. Change the function's threshold or returned message.
4. Explain the purpose of the function without reading the code.

Ask the LLM for help with one change at a time. Keep a copy of the original code so you can compare changes.

## Access-tech review

- **Keyboard:** use the editor's keyboard commands to move between lines, change indentation, save, and run. Verify the commands for the actual editor rather than assuming they are universal.
- **Screen reader or braille:** listen to indentation, punctuation, and line breaks. If the code is difficult to follow, ask for a numbered explanation that identifies each indented block.
- **Magnification:** confirm that indentation and the current line remain visible. Avoid narrow code panes that cut off the beginning of lines or make the indentation hierarchy hard to track.

## Save as evidence

Keep one example of a conditional, one loop, and one function. For each, write one sentence explaining its purpose and one input or change that would produce a different result.

## Check your understanding

1. When does an `else` block run?
2. How many times does a loop run when a list contains three items?
3. Why might a programmer place repeated instructions inside a function?

## Reflection

Which structure helps you most with the problem you want to solve, and why?
