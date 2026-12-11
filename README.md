# From Vibe Coding to Programming for Students with Visual Impairments

A student-facing programming curriculum for grades 6–12, designed around students who are blind or have low vision and usable by their classmates.

The course starts with a small problem solved through everyday-language prompts to an LLM. Students then learn to build, understand, test, debug, and improve programs. As their skills grow, they move from broad prompts to precise technical instructions and an iterative AI pair-programming workflow.

**Accessibility is part of every stage.** Students practice keyboard-only operation, screen-reader workflows (speech and braille), and screen magnification. They plan for those access methods, test them, report barriers, and improve programs. Accessibility is not a cosmetic step at the end.

## Course content

The mdBook source is in [my-book/src](my-book/src/). Navigation is in [SUMMARY.md](my-book/src/SUMMARY.md), and the book configuration is [book.toml](my-book/book.toml).

The six parts contain 18 lessons:

1. **From an idea to a working solution:** describe a problem, prompt in plain language, and evaluate LLM output.
2. **Build your first small program:** learn Python fundamentals, use an editor, run and test code, and debug.
3. **Make software accessible:** understand and test keyboard access, screen-reader structure, and magnification.
4. **Fix accessibility in an existing program:** identify and remediate barriers.
5. **Become an AI programming partner:** write technical requirements and use an LLM iteratively for coding, tests, debugging, refactoring, and documentation.
6. **Independent accessible programming project:** plan, build, test, explain, and document a small program.

## Accessibility approach

- Essential instruction is available as text; no task depends on interpreting an image.
- Activities are designed for keyboard operation and use with a screen reader or magnification.
- Keyboard operation, screen-reader output, and magnification/reflow are explicit project acceptance criteria.
- Examples use semantic structure, meaningful labels, predictable text output, and descriptive links.
- Code and error messages are explained in manageable, linear text.
- Students are not graded on typing speed, navigation speed, or use of one specific assistive-technology product.
- External AI tools and coding environments must be tested separately; this repository does not claim every external service is accessible.

## Lesson format

Each lesson includes learning objectives, a concept explanation, a demonstration, an LLM collaboration prompt, independent practice, an access-technology review, a knowledge check, and reflection.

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
