# Programming Environment: Selection, Setup, and Accessibility Validation

## Purpose

This guide proposes a first programming environment for the course and explains how to test it with the access methods students actually use.

The initial candidate is:

- **Editor:** desktop Visual Studio Code (VS Code).
- **Language runtime:** a school-approved, currently supported Python 3 release. The reference project in this book targets Python 3.11 or later.
- **Python support:** the Microsoft Python extension for VS Code.
- **Execution:** a text-based terminal, using the Python interpreter selected for the project.
- **AI assistance:** a separate school-approved LLM interface or a teacher-provided accessible prompt/response transcript. AI chat inside the editor is not required.

VS Code is a candidate because its documentation describes keyboard navigation, zoom, high-contrast themes, screen-reader optimization, and an Accessible View. Microsoft documents screen-reader testing with NVDA and JAWS on Windows, VoiceOver on macOS, and Orca on Linux. The Python extension is a separate component from both the editor and the Python interpreter. See the official [VS Code accessibility guide](https://code.visualstudio.com/docs/configure/accessibility/accessibility), [Python quick start](https://code.visualstudio.com/docs/python/python-quick-start), and [Python run guide](https://code.visualstudio.com/docs/python/run).

> [!IMPORTANT]
> This is a **candidate configuration, not a declaration of course-wide support**. The course team has not performed hands-on testing with students' individual computers, screen readers, braille displays, or magnification settings. A vendor's accessibility documentation is useful evidence, but it does not replace a complete local test of the student's workflow.

## Understand the three separate components

A Python programming setup has three parts:

1. **VS Code is the editor.** It is where students create and edit source files.
2. **The Python extension adds Python-specific features.** It provides commands for selecting an interpreter, running Python files, and configuring tests.
3. **The Python interpreter runs the code.** Installing the editor alone does not install Python.

This distinction matters when troubleshooting. If a file can be edited but does not run, the issue may be interpreter installation or selection rather than the editor.

## Installation plan for teachers

Installation should be completed or approved by the school's technology staff. Students should not need administrator rights or permission to install software for a lesson.

1. Review district software, privacy, security, and age requirements.
2. Install a supported desktop release of [Visual Studio Code](https://code.visualstudio.com/).
3. Install a school-approved Python 3 interpreter from [python.org](https://www.python.org/downloads/) or the school's approved package source.
4. Install the Microsoft [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) in VS Code.
5. Open the course project folder, not just an individual Python file.
6. Use the VS Code Command Palette to run **Python: Select Interpreter** and select the school-approved interpreter.
7. Open a Python file and use the Command Palette command **Python: Run Python File in Terminal** for the initial run. This provides a discoverable command name rather than requiring students to locate a visual play button.
8. Verify that the terminal or output is available with the student's access technology.
9. Complete the test sequence below before making the environment a required classroom setup.

Official VS Code documentation explains that the Python extension can run a file in the terminal and that the command is available through the Command Palette. The exact display and focus behavior still needs to be checked with each target configuration.

## Keyboard-first orientation

VS Code has keyboard navigation across its workbench. Its documentation describes F6 and Shift+F6 for moving between major workbench parts and Tab/Shift+Tab for moving among controls. It also documents a Tab Key Moves Focus command. The Tab key normally inserts indentation while the source editor has focus, so do not assume Tab will always move to the next interface control.

A teacher should demonstrate and test these actions with each student:

- Open the Command Palette and search for a command by name.
- Move among the editor, terminal, sidebar, and other workbench areas.
- Create, open, save, and close a file.
- Move by line and character in source code.
- Reach and activate the command that runs the active Python file.
- Find, read, and dismiss an error message.
- Return from the terminal to the source file.
- Navigate any file chooser without a mouse.

> [!TIP]
> Prefer searching for a named command in the Command Palette over asking students to find a small toolbar icon. The command name is easier to describe in text and can be searched without needing to interpret a picture.

## Screen-reader and braille orientation

VS Code's documentation describes a screen-reader-optimized mode and an Accessible View for reviewing content such as terminal output, notifications, and chat responses. The Accessible View can be opened using the command **Open Accessible View**; the documented keyboard shortcut varies by operating system. The editor and terminal also provide context-specific accessibility help.

For a screen-reader user, test the whole sequence:

1. Launch VS Code and identify the current window.
2. Open a project folder.
3. Locate the source file and editor.
4. Read the code, including punctuation and indentation.
5. Run the file.
6. Locate the terminal output.
7. Read the complete output.
8. Return to the editor and find the line that needs changing.
9. Save and rerun the program.
10. Review an intentional error and confirm the line reference is discoverable.

For a refreshable braille display, repeat the same sequence using the student's normal display and screen-reader settings. Check panning, cursor routing, punctuation, line endings, and whether focus or output updates interrupt reading. Do not assume that successful speech output proves that braille output is also usable.

> [!NOTE]
> Microsoft's accessibility guide lists NVDA and JAWS on Windows, VoiceOver on macOS, and Orca on Linux among the screen readers tested for VS Code. That is vendor-reported testing, not evidence that this course has tested every version, extension, terminal, Python runtime, or braille display.

## Magnification and low-vision orientation

VS Code documents editor zoom commands, high-contrast themes, keyboard navigation, and focus indicators. Students may also use operating-system magnification, larger text, contrast settings, or a larger pointer.

Test the student's actual configuration:

- Enlarge the editor text and interface.
- Increase browser or operating-system magnification if those are part of the student's setup.
- Check whether the current line, caret, and focus indicator remain visible.
- Move among the editor, terminal, file list, and dialogs.
- Confirm that labels and controls do not overlap or become hidden.
- Check that the student can keep their place while panning around the magnified screen.
- Verify that text contrast and focus indicators remain usable in the chosen theme.

Do not prescribe one zoom level for every student. Use the student's customary settings and record the settings used for testing.

## AI assistance is a separate access decision

The course teaches students to work with an LLM, but an AI chat feature inside an editor is not required for this environment.

Before using an AI service, confirm:

- It is approved by the school and permitted for the student's age.
- Its interface is usable with the student's keyboard and access technology.
- The student can enter a prompt, submit it, locate the response, review code, and return to the editor.
- Data handling and account requirements have been reviewed by the school.
- Students can use a teacher-provided accessible transcript or another equivalent route if the AI chat interface is blocked.

Do not require students to turn on an editor's AI agent or code-completion extension. Students can complete the core programming project with a separate approved LLM interface or without live AI access, using prepared example responses.

## Validation matrix

Record actual results before describing an environment as supported. Use one row per specific combination; do not combine multiple screen readers or operating systems into a single result.

| Environment | Vendor documentation | Course/student test status |
|---|---|---|
| Windows + NVDA + VS Code + Python terminal | NVDA is listed in VS Code's tested screen-reader combinations | Not yet tested for this course |
| Windows + JAWS + VS Code + Python terminal | JAWS is listed in VS Code's tested screen-reader combinations | Not yet tested for this course |
| macOS + VoiceOver + VS Code + Python terminal | VoiceOver is listed in VS Code's tested screen-reader combinations | Not yet tested for this course |
| Linux + Orca + VS Code + Python terminal | Orca is listed in VS Code's tested screen-reader combinations | Not yet tested for this course |
| Student's refreshable braille display + screen reader + VS Code | Must be checked against the actual display and settings | Not yet tested for this course |
| Student's magnification setup + VS Code | VS Code documents zoom and high-contrast options | Not yet tested for this course |

The phrase **not yet tested** is deliberate. Do not change it to “pass” based on documentation alone.

## Environment test record

Copy this record for every configuration tested:

- **Tester and date:**
- **Device and operating system/version:**
- **VS Code version:**
- **Python version and installation source:**
- **Python extension version:**
- **Screen reader, braille display, or magnifier and version:**
- **Browser or terminal, if applicable:**
- **Settings used:**
- **Task tested:** create / open / edit / save / run / read output / debug / rerun
- **Keyboard-only result:**
- **Screen-reader or braille result:**
- **Magnification result:**
- **Barriers and reproducible steps:**
- **Workaround or equivalent route:**
- **Overall status:** pass / issue / blocked / not tested
- **Retest date and result:**

## If the candidate environment is not accessible

Do not make the student change their established access method simply to use the teacher's preferred editor. Work with the student and school technology staff to select an alternative editor/runtime combination, then repeat the same full-task validation. A plain-text editor and terminal may be a useful alternative for some students, but they also require testing.

The learning goal is to program, understand, and test code—not to use one particular editor.
