# Lesson 13: Design for screen magnification and low vision

*Part 3 — Make software accessible*

## Learning objectives

- Identify clipped, overlapping, or fixed-size content.
- Explain text resize and reflow in practical terms.
- Test a program with magnification and high-contrast settings.

## Core idea

People who use magnification need to see the part of the interface they are working on without losing context. Text should enlarge, content should reflow, focus should remain visible, and important information should not depend on color alone.

## Demonstration

Increase browser zoom or text size to 200%. Then reduce the viewport width. Check whether headings, form labels, buttons, and instructions remain available without overlapping. Try the focus indicator on each interactive control. Aim for a single reading direction rather than unnecessary horizontal and vertical scrolling for ordinary content.

## Work with an LLM

Use an approved tool and fictional or non-sensitive information. The prompt below is a starting point; revise it to match your own requirements.

> Review this layout or CSS: [paste]. Evaluate it for a person using screen magnification. Look for fixed widths and heights, clipped text, overlapping controls, weak focus indicators, low contrast, and information conveyed only by color. Propose a small change and a repeatable zoom/reflow test. Do not claim WCAG conformance unless the full applicable checks are completed.

After the response, ask: What did the model assume? What can I verify? What should I change? Do not paste confidential information, credentials, API keys, or another person's data into an AI tool.

## Independent practice

Test an existing page at 200% zoom and at a narrow viewport. Record anything clipped, hidden, hard to track, or requiring unnecessary two-dimensional scrolling. Ask the LLM to suggest one fix at a time and retest after each change.

## Access-tech review

Keep focused controls visible while tabbing at high zoom. Confirm that redesign does not remove labels or logical reading order. Test text resize, browser zoom, reflow, contrast, and focus visibility with the intended student's settings; do not rely on screenshots alone.

For this lesson, record the device, operating system, browser or editor, screen reader or magnifier, and relevant settings used. Mark a check as **not tested** when you did not run it; do not report an assumption as a pass.

## Knowledge check

1. What is one idea from this lesson that you can explain in your own words?
2. What did you ask the LLM to do, and what did you decide for yourself?
3. What evidence shows that the result worked—or what still needs testing?

## Reflection

What is one thing you understand better now, and what is one next step you can complete without asking the LLM to do all the work?
