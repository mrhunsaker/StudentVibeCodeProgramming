# Teacher Implementation Guide

> [!NOTE]
> Student fill-in sheets are editable DOCX/XLSX files. Open the [Student Download Center](student-downloads.md) to download the workbook and test record; use those files for written responses rather than this Markdown page.
## Purpose and scope

This guide supports grades 6–12 educators teaching programming with LLM assistance to students who are blind or have low vision, alongside sighted peers. It provides a teaching sequence, access expectations, assessment guidance, and implementation cautions.

This is an instructional resource, not legal advice or a substitute for district policy, an IEP, a Section 504 plan, an accessibility plan, or consultation with the student's educational team. Follow applicable school and district requirements and the student's established accommodations.

> [!IMPORTANT]
> Treat every editor, AI interface, browser, runtime, and assistive-technology combination as a configuration to validate—not as accessible by assumption. Vendor documentation and automated checks are useful evidence, but classroom support claims require task-based testing with the intended students and setups.

## 1. Instructional model

The course moves through six core parts:

1. **From an idea to a working solution:** use plain-language prompts to solve a small problem and evaluate the response.
2. **Build a first program:** learn basic Python, use an editor, run and test code, and debug.
3. **Make software accessible:** learn and test keyboard access, screen-reader structure, and magnification.
4. **Fix barriers and design accessibility-first:** identify and remediate real barriers, then write accessibility requirements and acceptance tests before coding.
5. **Become an AI programming partner:** move from plain-language requests to technical prompts and iterative pair-programming.
6. **Independent accessible programming project:** plan, build, test, explain, and document a small program.

An optional extension adds [Python collections](19-python-collections-and-data.md), [errors, modules, and tests](20-python-errors-modules-and-tests.md), and the [Accessible Reading Log Form](projects/accessible-reading-form/README.md). Use this extension after students can write and run a basic script. It is not a prerequisite for the original 18-lesson sequence.

The intended outcome is student agency and understanding, not simply getting an LLM to write more code.

## 2. Access is a course requirement

Plan every lesson and assessment for three access workflows:

- **Keyboard:** reach and operate every required control without a mouse; focus order is logical; focus is visible; no keyboard trap blocks the task.
- **Screen reader and braille:** page structure, control names, field labels, errors, status messages, code, and output are understandable in speech and/or braille.
- **Magnification and low vision:** text can be enlarged; ordinary content reflows; controls and labels do not overlap or disappear; contrast and focus visibility remain useful.

Do not assume a tool is accessible because it produces text or because one screen reader/browser combination works. Test the editor, AI interface, runtime, terminal, file dialogs, browser, and documentation as separate parts of the workflow.

## 3. Select and test the programming environment

Start with the [Programming Environment: Selection, Setup, and Accessibility Validation](environment-selection-and-setup.md) guide. It identifies a candidate VS Code and Python setup, explains the separate components, and provides a validation matrix and test record.

Do not treat the candidate as a supported classroom configuration until the complete workflow has been tested with the student's actual access technology. Include creating, editing, saving, running, reading output, debugging, and rerunning. Test braille displays and magnification using the student's normal settings. Do not require students to change their established access method to match the teacher's device.

## 4. Use a continuous first project

Use the [Accessible Assignment Tracker](projects/assignment-tracker/README.md) as the first cross-lesson programming project. It connects problem definition, requirements, Python basics, functions, testing, debugging, accessibility checks, and final explanation. It includes a starter scaffold, reference implementation, test plan, and automated tests. Students should attempt milestones before consulting reference code. Use fictional data.

## 5. Teach the optional extension

The [Python extension lessons](19-python-collections-and-data.md) and [20](20-python-errors-modules-and-tests.md) introduce lists, dictionaries, loops over collections, exceptions, focused functions, modules, and unit tests. Have students trace examples line by line, predict output, then run the code. Students should be able to explain the difference between an exception and an incorrect result.

The [Accessible Reading Log Form](projects/accessible-reading-form/README.md) applies requirements, validation, and testing to a browser interface. It uses semantic HTML and native controls. Students should run its functional test plan and then manually test keyboard access, screen-reader/braille output, and magnification/reflow in the target browser. Automated source checks do not certify accessibility.

## 6. Use the consistent lesson format

Each student lesson contains learning objectives, a core idea, a demonstration, an LLM collaboration prompt, independent practice, an access-technology review, a knowledge check, and reflection. Lessons should also identify the evidence students are expected to save.

Students should distinguish what the LLM suggested, what they changed, what they tested, and what remains unknown.

## 7. Scaffold by age and experience

For grades 6–8, use shorter prompts, concrete examples, small programs, guided debugging, and teacher-provided test cases. Focus on explaining behavior and making one change at a time.

For grades 9–12, expect more independent requirements, edge cases, test design, code review, accessibility issue reports, and explanations of technical trade-offs. Students can compare implementation strategies and document limitations.

Keep accessibility requirements in both pathways. Adjust pacing and program complexity, not whether students receive keyboard, screen-reader, or magnification access.

## 8. Teach responsible LLM use

- Use only school-approved tools and respect age and account requirements.
- Use fictional data; do not submit credentials, API keys, student records, accommodation documents, or personal information.
- Treat generated code as untrusted until reviewed and tested.
- Ask the model to explain unfamiliar syntax and changes.
- Prefer small changes and repeatable tests over replacing whole projects.
- Require students to run tests and record actual results.
- Do not let the model invent evidence, claim tests passed, or declare accessibility without testing.
- Make disclosure expectations clear. Students should identify what they asked the model to do and what they did themselves.

Access technology such as a screen reader, braille display, magnifier, OCR, or dictation should not be treated as suspicious or as evidence of AI authorship. Assess the skill the task is intended to measure.

## 9. Assessment

Use the [Project Assessment Rubric and Student Portfolio](assessment-rubric-and-portfolio.md) as a starting point. Assess both program behavior and student understanding.

Do not grade typing speed, navigation speed, use of a particular screen reader, or disclosure of disability-related information. Do not penalize a student because an external service has an access barrier; provide an equivalent route that preserves the learning objective. A blocked access test should trigger support and an alternative route, not an automatic low score.

## 10. Capstone expectations

A suitable project is small and text-first: the assignment tracker, reading log, practice log, or another student-selected tool. Require a project brief; readable source code; a prompt/work log; functional tests; keyboard, screen-reader, and magnification test records; a student explanation; and known limitations.

## 11. Respond to access barriers

When a student reports a barrier, stop the blocked activity, record the environment and reproducible steps, and provide an equivalent route. Do not require the student to troubleshoot an inaccessible product as the price of participating. Use the [When a Coding or AI Tool Is Not Accessible](accessible-learning-alternatives.md) guidance and report the issue through an approved channel.

## 12. Release and classroom review

Use the [Accessibility Testing Playbook](accessibility-testing-playbook.md) and [Accessibility and Release Checklist](accessibility-and-release-checklist.md). Record configurations actually tested. A successful build, source-level test, or automated scan is not proof that a student can complete a task. Avoid claims of universal accessibility or formal conformance without a suitable evaluation.
