# Curriculum Development Roadmap: Make the Course More Immediately Useful

## Purpose

The course includes a candidate programming environment and a continuous Python assignment-tracker project. This release adds deeper Python lessons and a small accessible web-form project with source-level checks and manual assistive-technology procedures. These additions expand the curriculum; they do not replace student pilot testing or hands-on validation of actual device/access-technology combinations.

## Current development status

| Area | Materials now available | Still required |
|---|---|---|
| Programming environment | Candidate VS Code/Python setup guide and test record | Hands-on validation with student configurations |
| First Python project | Assignment tracker, starter, reference implementation, automated functional tests | Student pilot, pacing feedback, and access testing |
| Deeper Python | Collections; exceptions, modules, and unit testing lessons | Classroom trials and differentiated worked examples |
| Accessible web programming | Semantic reading-log form, HTML/CSS/JavaScript source, source-level checks, manual test plan | Browser and assistive-technology testing with students |
| Assessment | Project rubric and student portfolio template | Teacher review and annotated examples |
| Developer workflow | Existing pair-programming guidance | Dedicated accessible Git/GitHub lab |
| Student co-design | Testing and feedback principles | Voluntary, supported pilot and documented issue-to-fix cycle |

## Priority 1 — Validate and document the student programming environment

The [Programming Environment guide](environment-selection-and-setup.md) proposes desktop VS Code with a separately installed Python interpreter and Microsoft Python extension. Its official accessibility documentation makes it a reasonable candidate for validation, but the course team must still run the complete create-save-run-debug workflow with actual student configurations.

Record software versions, access technology, test steps, results, barriers, workarounds, and retest dates. Include screen-reader and braille combinations and magnification settings. Do not label a setup supported until its intended tasks have passed.

## Priority 2 — Pilot the continuous assignment tracker

The [Accessible Assignment Tracker](projects/assignment-tracker/README.md) connects the first 18 lessons and includes a starter scaffold, reference implementation, test plan, and automated tests.

A student pilot should answer: Can students create and run the project? Can they explain and change it? Are prompts, output, errors, and files usable with their access methods? Do milestones fit the grade range and class time? Which instructions need revision?

## Priority 3 — Extend Python foundations

The new [collections lesson](19-python-collections-and-data.md) and [errors, modules, and tests lesson](20-python-errors-modules-and-tests.md) extend beyond basic variables and control flow. They introduce lists, dictionaries, iteration, exceptions, focused functions, modules, and repeatable unit tests.

Next improvements should add differentiated examples, additional exercises, and student-reviewed explanations of nested data and debugging. The current examples are a starting point, not a complete second programming course.

## Priority 4 — Pilot accessible web programming

The [Accessible Reading Log Form](projects/accessible-reading-form/README.md) uses semantic HTML, native form controls, associated labels, text-based validation, status feedback, and responsive CSS. Its automated tests inspect source-level properties only. Its [manual test plan](projects/accessible-reading-form/TEST_PLAN.md) must be run in actual browsers with keyboard, screen-reader/braille, and magnification configurations.

Next improvements should include student task observations, browser-specific results, and an issue-to-fix record. Do not treat source inspection or an automated scan as proof of accessibility or WCAG conformance.

## Priority 5 — Teach practical developer workflow and version control

Introduce meaningful saves, Git commits, change summaries/diffs, branches, issue reports, pull requests, and accessible project documentation. Provide tested keyboard and screen-reader workflows for each supported Git interface.

## Priority 6 — Improve classroom supports and assessment

The [Project Assessment Rubric and Student Portfolio](assessment-rubric-and-portfolio.md) provide a first reusable assessment structure. Next, add teacher pacing notes, annotated student work examples, answer keys, pre/post skill checks, and troubleshooting scenarios.

Assess problem solving, code understanding, testing, debugging, and access outcomes—not speed, typing method, or use of one assistive-technology product.

## Priority 7 — Make projects relevant to students

Invite students to suggest problems that matter to them, such as study planning, reading lists, practice logs, club information, personal collections, and classroom tools. Keep initial projects small and use fictional or non-sensitive data.

## Priority 8 — Establish a student co-design cycle

Students who use screen readers, braille displays, and magnification should have meaningful opportunities to shape examples and test materials. Participation should be voluntary, supported, and appropriately recognized.

Use the cycle: review materials, complete a task with the student's normal setup, record barriers, revise, retest, and publish only the configurations actually evaluated. Do not make students responsible for certifying the curriculum or fixing third-party tools.

## Definition of a classroom-ready unit

A unit is not complete until it has:

- A clear learning objective and student deliverable.
- A worked example and independent practice.
- A prompt that supports understanding rather than replacing student work.
- Expected test cases and results.
- Keyboard, screen-reader/braille, and magnification procedures.
- An environment record showing what was actually tested.
- A teacher note and equivalent route for known barriers.
- Student review feedback where feasible.

The next release should prioritize student pilots and hands-on access validation, then refine these new lessons before expanding into more advanced topics.
