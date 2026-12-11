# From Vibe Coding to Programming for Students with Visual Impairments

A student-facing programming curriculum for grades 6–12, designed around students who are blind or have low vision and usable by their classmates.

The course starts with a small problem solved through everyday-language prompts to an LLM. Students then learn to build, understand, test, debug, and improve programs. As their skills grow, they move from broad prompts to precise technical instructions and an iterative AI pair-programming workflow.

**Accessibility is part of every stage.** Students practice keyboard-only operation, screen-reader workflows (speech and braille), and screen magnification. They plan for those access methods, test them, report barriers, and improve programs. Accessibility is not a cosmetic step at the end.

## Course content

The mdBook source is in [my-book/src](my-book/src/). Navigation is in [SUMMARY.md](my-book/src/SUMMARY.md), and the book configuration is [book.toml](my-book/book.toml).

The course contains 18 lessons across six parts: problem solving and prompting; Python basics; accessibility foundations; accessibility remediation; technical prompts and AI pair-programming; and an independent capstone.

## Start with the practical materials

- [Programming Environment: Selection, Setup, and Accessibility Validation](my-book/src/environment-selection-and-setup.md)
- [Continuous Project: Accessible Assignment Tracker](my-book/src/projects/assignment-tracker/README.md)
- [Assignment Tracker Test Plan](my-book/src/projects/assignment-tracker/TEST_PLAN.md)
- [Curriculum Development Roadmap](my-book/src/future-development-roadmap.md)

The environment guide proposes a candidate VS Code/Python setup and clearly distinguishes vendor documentation from actual student testing. The assignment tracker includes starter code, a reference implementation, and automated functional tests.

## Accessibility approach

- Essential instruction is available as text; no task depends on interpreting an image.
- Activities are designed for keyboard operation and use with a screen reader or magnification.
- Keyboard operation, screen-reader output, and magnification/reflow are explicit project acceptance criteria.
- Examples use semantic structure, meaningful labels, predictable text output, and descriptive links.
- Code and error messages are explained in manageable, linear text.
- Students are not graded on typing speed, navigation speed, or use of one specific assistive-technology product.
- External AI tools and coding environments must be tested separately; this repository does not claim every external service is accessible.

## Build and preview

Install [mdBook](https://rust-lang.github.io/mdBook/) and run:

```sh
cd my-book
mdbook build
mdbook serve
```

The generated site is written to `my-book/docs`. GitHub Pages is configured for this repository's site path.

## Teaching and safety

Use only tools approved by the school and family and permitted for the student's age. Do not require students to create accounts or submit personal information to complete the course. Use fictional examples. A student should never have to disable or abandon an established access method to participate.
