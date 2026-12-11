# Lesson 13: Design for screen magnification and low vision

*Part 3 — Make software accessible*

## Learning objectives

- Identify clipped, overlapping, or fixed-size content.
- Explain text resizing, browser zoom, screen magnification, and reflow.
- Test a program with the student's normal magnification and display settings.
- Explain why color and visual position should not be the only way to communicate meaning.

## Core idea

People who use magnification may see only part of the screen at one time. They need to keep their place while moving around an interface. Text should enlarge, content should reflow when possible, focus should remain visible, and controls should not disappear or overlap.

Browser zoom and screen magnification are related but different. A student may use browser zoom, an operating-system magnifier, larger text, a high-contrast setting, a larger pointer, or several options together. Ask the student which configuration they actually use.

## Demonstration: Check a page at higher zoom

1. Open a page with text, a form, and several controls.
2. Increase browser zoom or text size to 200%, where available.
3. Reduce the viewport width.
4. Navigate through the page with the keyboard.
5. Check whether headings, labels, buttons, instructions, and focus remain available.
6. Look for text that is clipped, controls that overlap, or content that moves outside the visible area.

A useful layout allows ordinary content to reflow into a readable sequence. Code samples and wide data tables may need their own scrolling region, but they should not make the entire page difficult to navigate.

> [!TIP]
> Ask students to test using the magnification and contrast settings they actually use. A single browser zoom setting cannot represent every low-vision workflow.

## Work with an LLM

> Review this layout or CSS: [paste]. Evaluate it for a person using screen magnification. Look for fixed widths and heights, clipped text, overlapping controls, weak focus indicators, low contrast, and information conveyed only by color. Propose one small change and a repeatable zoom/reflow test. Explain what the test does and does not prove. Do not claim WCAG conformance based on this limited review.

## Independent practice

Test an existing page at 200% zoom and at a narrow viewport. Record:

- What remains readable?
- What is clipped or hidden?
- Do buttons and labels overlap?
- Can you find the keyboard focus?
- Does the page require two-dimensional scrolling for ordinary text?
- Are errors and status messages distinguishable without color alone?

Ask the LLM to suggest one improvement at a time. Apply one change, repeat the same test, and compare the result.

## Access-tech review

- **Keyboard:** navigate at the student's normal zoom. Confirm that focused controls stay visible and can be operated.
- **Screen reader or braille:** check that visual changes have not removed labels, headings, or logical reading order.
- **Magnification:** test the actual magnifier or zoom settings, text resizing, reflow, contrast, focus visibility, and the ability to keep your place.

## Save as evidence

Keep a list of the settings and viewport size used, the issues observed, the change made, and the result of the repeated test.

## Check your understanding

1. What is reflow?
2. Why might browser zoom and a screen magnifier produce different experiences?
3. Why is 200% zoom a useful test but not proof that a product conforms to an accessibility standard?

## Reflection

Which part of a page is most difficult to keep in view when magnified, and how could its design improve?
