# gatorgrade-sample-assignment

<!--
Note: replace every comment in this file with real content.

Explain that this repository is a manual testing fixture for GatorGrade
developers, not real course material. Link to GatorGrade:
https://github.com/GatorEducator/gatorgrade
-->

## Repository Layout

<!--
Explain the two halves of the repository:

- assignment/ holds what a student works on: src/calculator.py,
  tests/test_calculator.py, and docs/reflection.md.
- The root holds the tooling and developer docs: gatorgrade.yml,
  pyproject.toml, uv.lock, and docs/.

Note that gatorgrade.yml must stay at the root. GatorGrader's CountCommits
check only finds the .git folder in the directory where gatorgrade runs, so
running from a subfolder reports 0 commits.
-->

## Prerequisites

<!--
List Python 3.11 or later, uv, and git. GatorGrade itself runs through uvx,
so it does not need to be installed separately.
-->

## How to Use This Repository

### Mode 1: Quick Testing

<!--
For developers checking a GatorGrade change. Cover:

- Make a full clone, not a shallow one (no --depth 1).
- Run the released tool from the repository root: uvx gatorgrade
- Run a local GatorGrade checkout from the repository root:
  uv run --project <path-to-gatorgrade> gatorgrade
- Edit files freely to try different results, but never push those edits
  to main. Main must stay in its documented "some pass, some fail" state.
- Use git checkout solution to see every check pass.
-->

### Mode 2: Student Experience Testing

<!--
For testing what a student sees. Cover:

- Click "Use this template" on GitHub, which creates a new repository with
  a single commit, the same way GitHub Classroom does.
- Running gatorgrade there fails CountCommits (1 of 5 commits) until four
  more commits are made.
-->

## Checks

<!--
Turn this into a table with the columns Check, Type, Weight, main, and
solution:

| Check | Type | Weight | main | solution |
| Have at least 5 commits | CountCommits | 1 | pass | pass |
| Run the calculator program | shell command | 1 | pass | pass |
| Complete all TODOs in the calculator | MatchFileFragment | 2 | fail | pass |
| Use at least one if statement | MatchFileRegex | 1 | pass | pass |
| Pass all calculator test cases | shell command | 3 | fail | pass |
| Complete all TODOs in the reflection | MatchFileFragment | 1 | fail | pass |

Totals: main scores 3/6 checks and 3/9 points. Solution scores 6/6 checks
and 9/9 points. Explain why each failing check fails on main.
-->

## Known Caveats

<!--
Cover each of these:

- CountCommits depends on git history, not file contents. It fails on
  shallow clones (1 commit), ZIP downloads (0 commits), fresh template
  copies (1 commit), and when gatorgrade runs outside the repository root.
- A shell check nested under a file in gatorgrade.yml still runs from the
  repository root, because the file only changes the check's identifier.
- The test check's diagnostic is cut off after 5 lines, so it shows only
  3 of the 4 failing tests.
- test_multiply_by_zero_returns_zero passes on main even though multiply is
  unfinished, because the placeholder happens to return 0.
- On Windows, piping gatorgrade output (to a file or another command) can
  crash with a UnicodeEncodeError. Set PYTHONIOENCODING=utf-8 to avoid it.
-->

## Further Documentation

<!--
Link to docs/expected-output.md and docs/CONTRIBUTING.md.
-->

## Possible Later Features

<!--
Summarize the later feature groups from the GatorGrade issue: reporting and
CI, output and scoring options, configuration options, report history and
filtering, auto-hint, and broader assignment content. Link each one to its
follow-up issue once it exists.
-->

## License

<!--
State that the repository uses the GNU GPL v3, the same license as
GatorGrade, and link to LICENSE.
-->
