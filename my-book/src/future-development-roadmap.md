# Curriculum Development Roadmap: Make the Course More Immediately Useful

## Purpose

The course now includes the initial foundations of the first two development priorities: a documented programming-environment candidate and a continuous assignment-tracker project. These are useful starting materials, not completed accessibility validation. The next step is to test the toolchain and project with students using their real devices and access technologies.

The recommendations below remain prioritized by classroom value.

## Priority 1 — Validate and document the student programming environment

The [Programming Environment guide](environment-selection-and-setup.md) proposes desktop VS Code with a separately installed Python interpreter and Microsoft Python extension. Its official accessibility documentation makes it a reasonable candidate for validation: it describes keyboard-only navigation, zoom, high contrast, and screen-reader testing on common platforms.

The course team still needs to run the full create-save-run-debug workflow with the actual supported student configurations. Include screen-reader and braille combinations, magnification settings, and local school restrictions. Record specific software versions, test steps, results, barriers, workarounds, and retest dates.

**Next deliverable:** a completed, student-informed support matrix. Do not label a setup supported until its actual tasks have passed with the intended access method.

## Priority 2 — Validate and extend the continuous assignment-tracker project

The [Accessible Assignment Tracker](projects/assignment-tracker/README.md) connects the first 18 lessons. It includes a student scaffold, reference implementation, functional test plan, and automated tests.

The next improvement is to teach and test the project with students:

- Can students create and run it with their approved editor/runtime?
- Can they understand and change the code?
- Are the prompts, terminal output, errors, and saved files usable with their access methods?
- Do the milestones fit the class time and grade range?
- Which instructions or code explanations need a clearer accessible alternative?

**Next deliverable:** student-reviewed lesson materials, sample student work, and a teacher pacing guide.

## Priority 3 — Expand programming foundations

Add short units and exercises for:

- Strings, integers, decimals, booleans, and type conversion.
- Lists and dictionaries.
- Loops that process collections.
- Functions with parameters and return values.
- Input validation and exception handling.
- Reading and writing local files.
- Organizing code into modules.
- Automated unit tests and test-driven changes.

Each topic should include a text-first example, an LLM explanation prompt, a small independent change, and expected test results.

**Next deliverable:** a second programming unit with worked examples and progressively less scaffolding.

## Priority 4 — Add accessible web programming

Build dedicated activities for semantic HTML, forms, labels, validation, status feedback, keyboard interaction, focus management, screen-reader output, responsive layout, magnification, and text alternatives for complex visual content.

Teach the difference between an interface that looks accessible and one that can be operated and understood. Avoid treating a single ARIA attribute or an LLM checklist as proof of accessibility.

**Next deliverable:** an accessible form project with keyboard, screen-reader, and magnification acceptance tests.

## Priority 5 — Teach practical developer workflow and version control

Introduce meaningful saves, Git commits, change summaries/diffs, branches, issue reports, pull requests, and accessible project documentation. Provide tested keyboard and screen-reader workflows for each supported Git interface.

**Next deliverable:** a Git/GitHub lab using a sample repository and accessible text instructions.

## Priority 6 — Add reusable classroom supports and assessment

Add a lesson pacing guide, answer keys, sample responses, accessible worksheets, a project rubric, pre-course and post-course skills checks, a student portfolio template, and a troubleshooting guide for common editor/runtime/accessibility barriers.

Assess problem solving, code understanding, testing, debugging, and access outcomes—not speed, typing method, or use of one assistive-technology product.

**Next deliverable:** a teacher packet, student portfolio template, and rubric with annotated examples.

## Priority 7 — Make projects relevant to students' everyday lives

Invite students to suggest problems that matter to them. Candidate themes include study planning, reading lists, practice logs, club/activity information, personal collections, and classroom tools. Keep the first version small and use fictional data or non-sensitive local data.

**Next deliverable:** a student-selected project bank with accessible starter requirements and test ideas.

## Priority 8 — Establish a student co-design and review cycle

Students who use screen readers, braille displays, and magnification should have meaningful opportunities to shape examples and test materials. Participation should be voluntary, supported, and appropriately recognized.

Use the cycle: review materials, complete a task with the student's normal setup, record barriers, revise, retest, and publish the configurations actually evaluated. Do not make individual students responsible for certifying the curriculum or fixing third-party tools.

**Next deliverable:** a student feedback protocol and a documented issue-to-fix record.

## Suggested sequence for the next release

| Order | Development item | Why it comes next |
|---|---|---|
| 1 | Hands-on test of candidate environment | Establishes whether students can actually run the lessons |
| 2 | Student pilot of assignment tracker | Confirms that the continuous project is understandable and executable |
| 3 | Deeper Python foundations | Builds independence beyond prompt-driven code generation |
| 4 | Accessible web interface unit | Applies access principles to software other people can use |
| 5 | Git/GitHub workflow | Builds collaboration and project ownership |
| 6 | Teacher packet and assessment | Improves consistent classroom delivery |
| 7 | Student-selected projects and co-design | Keeps the course relevant and responsive |

## Definition of a classroom-ready unit

A new unit is not complete until it has:

- A clear learning objective and student deliverable.
- A worked example and independent practice.
- A prompt that supports student understanding rather than replacing it.
- Expected test cases and results.
- Keyboard, screen-reader/braille, and magnification procedures.
- An environment record showing what was actually tested.
- A teacher note and equivalent route for known barriers.
- Student review feedback where feasible.

The highest-value next investment is not simply adding more topics. It is making the current topics executable with a verified toolchain and projects students can understand, test, and extend.
