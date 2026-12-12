# Lesson 19: Work with collections of data

*Extension unit — Python foundations*

## Learning objectives

- Explain the difference between a list and a dictionary.
- Read, add, update, and remove items in a collection.
- Use a loop to process each item.
- Choose a data structure based on how the program needs to use information.
- Ask an LLM to explain a small change and verify it with examples.

## Core idea

A variable can hold one value. A collection holds several related values. Python lists keep an ordered sequence of items. Dictionaries associate keys with values so a program can look up information by a meaningful name.

Collections let a program work with sets of data without writing a separate variable or instruction for every item.

## Demonstration: A list of reading titles

```python
reading_list = ["The Hobbit", "A Wrinkle in Time", "Hidden Figures"]

for title in reading_list:
    print(title)
```

The list stores three strings. The `for` loop assigns each string to `title` in turn and prints it. The loop does not require the program to know the list length in advance.

Add an item with `reading_list.append("New title")`. Remove an item by value with `reading_list.remove("The Hobbit")`. Before using `remove`, consider what should happen if the value is not present.

> [!WARNING]
> Calling `list.remove(value)` raises `ValueError` when the value is not in the list. Check whether the item exists first, or handle that expected case explicitly. Do not assume a removal always succeeds.

## Demonstration: A dictionary record

```python
assignment = {
    "title": "Science report",
    "due_date": "2026-12-18",
    "completed": False,
}

print(assignment["title"])
assignment["completed"] = True
```

A dictionary maps keys such as `"title"` to values. A key lookup with square brackets raises a `KeyError` if the key is missing. The `get` method provides a default:

```python
status = assignment.get("status", "not recorded")
print(status)
```

## Work with a list of dictionaries

The assignment tracker uses a list of dictionaries: each list item represents one assignment, and each dictionary stores that assignment's fields.

```python
assignments = [
    {"title": "Science report", "completed": False},
    {"title": "Read chapter 4", "completed": True},
]

for item in assignments:
    if item["completed"]:
        status = "complete"
    else:
        status = "not complete"
    print(item["title"] + ": " + status)
```

Read the loop from top to bottom. For each dictionary, the program chooses a status and prints one line. This is a useful pattern for text-first output.

> [!TIP]
> Before writing a loop, predict how many times it will run and what one iteration will print. Then trace the same example with an empty list. This makes the loop's behavior easier to verify.

## Work with an LLM

> Explain this Python data structure as if I am learning it for the first time: [paste a small example]. Identify each list, dictionary, key, and value. Trace the program using the exact sample data. Then suggest one small change and give me two test cases with expected output. Do not rewrite the whole program.

## Independent practice

1. Create a list of four fictional book titles and print each title using a loop.
2. Add a fifth title and remove one title.
3. Create a dictionary for one fictional assignment with title, due date, and completed status.
4. Create a list containing two assignment dictionaries.
5. Print each assignment's title and completion status.
6. Test an empty list and a dictionary lookup for a missing key. Explain the result.

## Access-technology review

- **Keyboard:** edit, save, and run the script without using a mouse.
- **Screen reader/braille:** navigate brackets, quotes, commas, indentation, and nested structures. Adjust punctuation verbosity as needed; do not assume the default setting communicates every delimiter.
- **Magnification:** keep the current line and indentation visible. Break long expressions into shorter lines when that improves tracking.
- **Output:** use one record per line and include meaningful labels rather than relying on color or position.

## Save as evidence

Save the program, a short explanation of when you chose a list versus a dictionary, and the predicted and actual output for one non-empty list and one empty list. Record any missing-key or missing-item behavior you tested.

## Knowledge check

1. When is a list a better choice than a dictionary?
2. What does a dictionary key identify?
3. What happens when a loop processes an empty list?
4. Why might `dict.get("key", default)` be safer than `dict["key"]` when a key may be absent?
5. What exception can `list.remove(value)` raise when the value is missing?

## Reflection

Which data structure made your program easier to understand? What test helped you discover an assumption about missing or empty data?
