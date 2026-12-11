# Teacher Implementation Guide

## Purpose and scope

This guide supports grades 6–12 educators teaching programming with LLM assistance to students who are blind or have low vision, alongside sighted peers. It provides a teaching sequence, access expectations, assessment guidance, and implementation cautions.

This is an instructional resource, not legal advice or a substitute for district policy, an IEP, a Section 504 plan, an accessibility plan, or consultation with the student's educational team. Follow applicable school and district requirements and the student's established accommodations.

## 1. Instructional model

The course moves through six parts:

1. **From an idea to a working solution:** use plain-language prompts to solve a small problem and evaluate the response.
2. **Build a first program:** learn basic Python, use an editor, run and test code, and debug.
3. **Make software accessible:** learn and test keyboard access, screen-reader structure, and magnification.
4. **Fix accessibility in an existing program:** identify and remediate real barriers.
5. **Become an AI programming partner:** move from plain-language requests to technical prompts and iterative pair-programming.
6. **Independent accessible programming project:** plan, build, test, explain, and document a small program.

The progression is from using an LLM to get a solution, to understanding and directing the process that creates a program. Avoid making the main goal “get the AI to write more code.” The intended outcome is student agency and understanding.

## 2. Access is a course requirement

Plan every lesson and assessment for three access workflows:

- **Keyboard:** reach and operate every required control without a mouse; focus order is logical; focus is visible; no keyboard trap blocks the task.
- **Screen reader and braille:** page structure, control names, field labels, errors, status messages, code, and output are understandable in speech and/or braille.
- **Magnification and low vision:** text can be enlarged; ordinary content reflows; controls and labels do not overlap or disappear; contrast and focus visibility remain useful.

Do not assume a tool is accessible because it produces text or because one screen reader/browser combination works. Test the editor, AI interface, runtime, terminal, file dialogs, and documentation as separate parts of the workflow.

## 3. Select and test the programming environment

Start with the [Programming Environment: Selection, Setup, and Accessibility Validation](environment-selection-and-setup.md) guide. It identifies a candidate VS Code and Python setup, explains the separate components, and provides a validation matrix and test record.

Do not treat the candidate as a supported classroom configuration until the complete workflow has been tested with the student's actual access technology. Include:

- Creating and naming a file.
- Editing code and navigating lines.
- Saving, reopening, and organizing files.
- Running code and finding output.
- Finding errors and returning to the relevant line.
- Using menus, dialogs, terminal panels, and settings.
- Reading code punctuation, indentation, and longer lines.
- Zooming and navigating at magnified settings.
- Completing the same task with the student's normal braille display, if used.

A text-based editor and command-line workflow may be appropriate for some students, but do not assume it is automatically accessible. The student's preferred setup and the tested workflow determine suitability. Do not require students to change screen readers, braille settings, or magnification tools to match the teacher's device.

## 4. Use a continuous project

Use the [Accessible Assignment Tracker](projects/assignment-tracker/README.md) as the first cross-lesson programming project. It connects the lessons into a sequence of small deliverables: problem statement, requirements, first script, input and data, functions, testing, debugging, accessibility checks, and final explanation.

The project includes a starter scaffold, a complete reference implementation, a test plan, and automated unit tests. Students should attempt the milestones before consulting the reference code. Use fictional data.

## 5. Use the consistent lesson format

Each student lesson contains learning objectives, a core idea, a demonstration, an LLM collaboration prompt, independent practice, an access-technology review, evidence to save, a knowledge check, and reflection.

The format keeps the learning objective explicit and requires evidence rather than repetition of an AI-generated claim. Students should distinguish what the LLM suggested, what they changed, what they tested, and what remains unknown.

## 6. Scaffold by age and experience

For grades 6–8, use shorter prompts, concrete examples, small programs, guided debugging, and teacher-provided test cases. Focus on explaining behavior and making one change at a time.

For grades 9–12, expect more independent requirements, edge cases, test design, code review, accessibility issue reports, and explanations of technical trade-offs. Students can compare implementation strategies and document limitations.

Keep accessibility requirements in both pathways. Adjust pacing and program complexity, not whether students receive keyboard, screen-reader, or magnification access.

## 7. Teach responsible LLM use

- Use only school-approved tools and respect age and account requirements.
- Use fictional data; do not submit credentials, API keys, student records, accommodation documents, or personal information.
- Treat generated code as untrusted until reviewed and tested.
- Ask the model to explain unfamiliar syntax and changes.
- Prefer small changes and repeatable tests over replacing whole projects.
- Require students to run tests and record actual results.
- Do not let the model invent evidence, claim tests passed, or declare accessibility without testing.
- Make disclosure expectations clear. Students should identify what they asked the model to do and what they did themselves.

Access technology such as a screen reader, braille display, magnifier, OCR, or dictation should not be treated as suspicious or as evidence of AI authorship. Assess the skill the task is intended to measure.

## 8. Assessment

Assess both program behavior and student understanding.

| Dimension | Evidence |
|---|---|
| Problem definition | Clear user need and requirements |
| Programming | Student can explain and modify the code |
| Functional testing | Test cases, expected outcomes, and actual results |
| Debugging | Reproducible error, reasoned fix, and retest |
| Keyboard access | Complete task using keyboard only |
| Screen-reader access | Controls, errors, and results are meaningful in speech/braille |
| Magnification | Text, focus, and controls remain usable at enlarged settings |
| AI partnership | Prompts, review decisions, and student contribution are documented |
| Reflection | Limits, untested configurations, and next steps are explained |

Do not grade typing speed, navigation speed, use of a particular screen reader, or disclosure of disability-related information. Do not penalize a student because an external service has an access barrier; provide an equivalent route that preserves the learning objective.

## 9. Capstone expectations

A suitable project is small and text-first: the assignment tracker, a reading list, a practice log, or another student-selected tool. Require a project brief; readable source code; a prompt/work log; functional tests; keyboard, screen-reader, and magnification test records; a student explanation; and known limitations.

A small program that the student can explain and test is stronger evidence of learning than a large generated application the student cannot explain.

## 10. Respond to access barriers

When a student reports a barrier, stop the blocked activity, record the environment and reproducible steps, and provide an equivalent route. Do not require the student to troubleshoot an inaccessible product as the price of participating. Use the [When a Coding or AI Tool Is Not Accessible](accessible-learning-alternatives.md) guidance and report the issue through an approved channel.

## 11. Next curriculum development priorities

After the environment and first continuous project have been validated with students, follow the [Curriculum Development Roadmap](future-development-roadmap.md). The highest-value next units are deeper Python foundations, accessible web programming, Git/GitHub workflows, and teacher/student assessment supports.

## 12. Release and classroom review

Use the [Accessibility Testing Playbook](accessibility-testing-playbook.md) and [Accessibility and Release Checklist](accessibility-and-release-checklist.md). Record configurations actually tested. A successful build or automated scan is not proof that a student can complete a task. Avoid claims of universal accessibility or formal conformance without a suitable evaluation.
