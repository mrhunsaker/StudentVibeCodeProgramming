# Curriculum Development Roadmap: Make the Course More Immediately Useful

## Purpose

The first 18 lessons establish a coherent pathway from plain-language prompting to accessible AI-assisted programming. The next phase should turn that pathway into a classroom-ready learning experience with tested tools, reusable starter projects, and clear evidence of student progress.

The recommendations below are prioritized by immediate classroom value. They are proposals for the next development cycle, not claims that the work is already complete.

## Priority 1 — Select and document a tested student programming environment

This is the most important next step. Students cannot practice independently if the editor, runtime, file dialog, terminal, AI interface, or help materials are inaccessible.

Create an environment guide for the configurations the course will actually support. Include:

- Operating system, device type, browser/editor, runtime, and software versions.
- Screen-reader/browser/editor combinations tested, including JAWS, NVDA, and VoiceOver where available.
- Braille display configurations used in the tests.
- Magnification, text-size, contrast, focus, and zoom settings used.
- Keyboard steps for creating, saving, running, editing, and debugging a file.
- Known barriers, workarounds, and an equivalent route.
- Date of test and the person or team who performed it.

Do not select a tool based solely on popularity, price, or a sighted teacher's experience. Involve blind and low-vision students and educators in the selection and evaluation. Re-test after material software updates.

**Deliverable:** an environment support matrix and one step-by-step setup guide for each supported configuration.

## Priority 2 — Build a complete worked project that grows with the lessons

The course would become more practical if students followed one small project across multiple lessons instead of treating every exercise as unrelated.

A good candidate is a text-first assignment tracker or reading list:

1. Start with a plain-language problem statement.
2. Write essential features and access requirements.
3. Build a console-based first version.
4. Add validation and error handling.
5. Create test cases and debug failures.
6. Add file-based saving and reopening.
7. Test the workflow with keyboard, screen reader/braille, and magnification.
8. Optionally build an accessible web interface after the underlying logic is understood.

Provide a completed reference version, a starter version with gaps, and a deliberately flawed version for debugging. Every file should be plain text, clearly named, and usable with the supported editor.

**Deliverable:** a teacher guide, student starter files, reference solution, test cases, and an accessible demonstration transcript.

## Priority 3 — Expand programming foundations beyond the first examples

The current sequence introduces variables, input, conditionals, loops, and functions. Students will need more structured practice to move from examples to independent programs.

Add short modules and exercises for:

- Strings, integers, decimals, booleans, and type conversion.
- Lists and dictionaries.
- Loops that process collections.
- Functions with parameters and return values.
- Input validation and exception handling.
- Reading and writing local files.
- Organizing code into modules.
- Simple unit tests and test-driven changes.

Each topic should include a text-first example, a prompt for an LLM explanation, a small independent change, and expected test results. Avoid adding advanced concepts before students can explain and modify the earlier ones.

**Deliverable:** a second programming unit with worked examples and progressively less scaffolding.

## Priority 4 — Add accessible web programming as a practical application

Students should eventually apply their programming skills to an interface other people can use. Web programming is a useful next pathway because semantic HTML gives students concrete ways to express headings, labels, form controls, buttons, and status information.

Build dedicated activities for:

- Semantic HTML and page structure.
- Form labels, instructions, and validation messages.
- Keyboard interaction and focus management.
- Screen-reader names, roles, states, and status feedback.
- Responsive layouts, reflow, text resizing, and focus visibility.
- Accessible tables and text alternatives for charts or other complex content.
- Testing with the supported browsers and assistive technologies.

Teach the difference between a page that looks accessible and one that can be operated and understood. Avoid treating a single ARIA attribute or an LLM-generated checklist as proof of accessibility.

**Deliverable:** an accessible form project with keyboard, screen-reader, and magnification acceptance tests.

## Priority 5 — Teach practical developer workflow and version control

Once students can edit and test a small program, introduce the tools used to manage changes and collaborate:

- Save meaningful versions of a project.
- Use Git commits to record a working change.
- Read a change summary or diff.
- Create and respond to a small issue.
- Use a branch for an experiment.
- Review a pull request or change proposal.
- Write a README with setup, run, test, and accessibility instructions.

Provide keyboard and screen-reader workflows for each supported Git interface. Students should never be required to use a visual-only contribution workflow.

**Deliverable:** a short Git and GitHub lab using a sample repository and accessible text instructions.

## Priority 6 — Add reusable classroom supports and assessment

To reduce teacher preparation and make progress observable, add:

- A lesson pacing guide with suggested class periods and shorter-session alternatives.
- A glossary with code examples and speech-friendly explanations.
- Printable or downloadable plain-text student worksheets.
- An answer key and sample responses for each knowledge check.
- A project rubric with separate functional, programming, and accessibility dimensions.
- A pre-course and post-course skills check.
- A student project portfolio template.
- A troubleshooting guide for common editor, runtime, screen-reader, and magnification barriers.

Assessment should measure problem solving, code understanding, testing, debugging, and access outcomes—not speed, typing method, or use of a particular assistive-technology product.

**Deliverable:** teacher packet, student portfolio template, and rubric with annotated examples.

## Priority 7 — Make projects relevant to students' everyday lives

Invite students to suggest problems that matter to them. Candidate project themes include study planning, reading lists, practice logs, accessible club or activity information, personal collections, and classroom tools.

For each project:

1. Ask students to identify the user and task.
2. Keep the first version small.
3. Use fictional data or locally stored non-sensitive information.
4. Require keyboard, screen-reader, and magnification tests.
5. Let students explain which features they selected and which they deliberately left out.

Do not make students disclose disability-related information or build projects based on private educational or medical records.

**Deliverable:** a student-selected project bank with accessible starter requirements and test ideas.

## Priority 8 — Establish a student co-design and review cycle

Students who use screen readers, braille displays, and magnification should have meaningful opportunities to shape examples and test materials. Their role should be voluntary, supported, and appropriately recognized.

Use a simple feedback cycle:

- Review the lesson and starter files.
- Complete the task with the student's normal setup.
- Record barriers and confusing instructions.
- Revise the materials.
- Retest the same task.
- Publish the tested configurations and known limits.

Do not make individual students responsible for certifying the curriculum or repairing inaccessible third-party tools.

**Deliverable:** a student feedback protocol and a documented issue-to-fix record.

## Suggested sequence for the next release

| Order | Development item | Why it comes first |
|---|---|---|
| 1 | Tested environment and setup guides | Makes the current lessons executable in real classrooms |
| 2 | Complete assignment tracker or reading-list project | Connects lessons into one meaningful build |
| 3 | Deeper Python practice | Supports independent programming rather than prompt-only code generation |
| 4 | Accessible web interface unit | Lets students apply access principles to a real interface |
| 5 | Git/GitHub workflow | Builds collaboration and project ownership |
| 6 | Teacher packet, sample work, and assessment | Improves consistent classroom delivery |
| 7 | Student-selected project bank and co-design cycle | Keeps the course relevant and responsive |

## Definition of a classroom-ready expansion

A new unit should not be considered complete until it has:

- A clear learning objective and student deliverable.
- A worked example and independent practice.
- A prompt that supports student understanding rather than replacing it.
- Expected test cases and results.
- Keyboard, screen-reader/braille, and magnification procedures.
- An environment record showing what was actually tested.
- A teacher note and an equivalent route for known barriers.
- Student review feedback where feasible.

The best next investment is not more topics alone. It is making the existing topics executable with a verified toolchain and a project that students can build, understand, and use.
