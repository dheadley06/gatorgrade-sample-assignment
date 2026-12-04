# gatorgrade-sample-assignment

This repository is a manual testing fixture for
[GatorGrade](https://github.com/GatorEducator/gatorgrade) developers.
Any material found in this repository is for testing purposes only.

## Repository Layout

### Assignment

`Assignment/` holds all of the test files GatorGrade can be run on. They
represent files that a student may work on. This includes two Python files,
`src/calculator.py` and `tests/test_calculator.py`, and a Markdown file:
`docs/reflection.md`.

### Root

The root holds the tooling and developer docs. This includes `gatorgrade.yml`,
`pyproject.toml`, `uv.lock`, and `docs/`.

`Docs/` contains `CONTRIBUTING.md` which acts as documentation for upkeep of
this repository, as well as `expected-output.md`, an explanation for the
expected output when GatorGrade is run on the test files in `assignment/`.

For GatorGrader's CountCommits check to work correctly, the `gatorgrade.yml`
must stay at the root. This is because the check only finds the .git folder
in the directory where gatorgrade runs, so running from a subfolder reports 0
commits.


## Prerequisites

- Python 3.11 or later
- UV
- Git

You will need the above prerequisites to run GatorGrade on this repository's
files. You do not need to install GatorGrade separately as it runs through uvx.

## How to Use This Repository

### Mode 1: Quick Testing

To test, first fully clone the repository. Then, run GatorGrade from the root
of the repository with one of two ways:

- Run the released version of the tool: `uvx gatorgrade`
- Run a local GatorGrade checkout:
`uv run --project <path-to-gatorgrade> gatorgrade`

You can edit files as you wish to test different results, but be sure not to
push any of these edits. Only push to this repository if you are contributing
to the project. Main must stay in its documented "some pass, some fail" state
for stronger testing. For a branch that passes all checks, use `git checkout
solution` to see every check pass.

### Mode 2: Student Experience Testing

For testing what a student sees, click "Use this template" on Github. This will
create a new repository with a single commit, like Github Classroom does. This
is useful for testing CountCommits, as the commits to this repository will not
be counted. Clone the template repository and run Gatorgrade on it to see
CountCommits fail until four more commits are made, reaching the goal of five
commits.

### Mode 3: Shallow Clone

You can also clone this repository by using `run git clone --depth 1`. Then, run
GatorGrade as usual. This too can be used to test CountCommits failing
as it will only detect the one commit from the shallow clone rather than the
number of commits in the full repository.

## Checks

Checks included in the `gatorgrade.yml` file:

| Check | Type | Weight | main | solution |
| Have at least 5 commits | CountCommits | 1 | pass | pass |
| Run the calculator program | shell command | 1 | pass | pass |
| Complete all TODOs in the calculator | MatchFileFragment | 2 | fail | pass |
| Use at least one if statement | MatchFileRegex | 1 | pass | pass |
| Pass all calculator test cases | shell command | 3 | fail | pass |
| Complete all TODOs in the reflection | MatchFileFragment | 1 | fail | pass |

Totals: main scores 3/6 checks and 3/9 points. Solution scores 6/6 checks
and 9/9 points. Explain why each failing check fails on main.

## Known Caveats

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

## Further Documentation

- [Expected output](https://github.com/GatorEducator/gatorgrade-sample-assignment/blob/main/docs/expected-output.md)
- [Contributing](https://github.com/GatorEducator/gatorgrade-sample-assignment/blob/main/docs/CONTRIBUTING.md)

## Possible Later Features

<!--
Summarize the later feature groups from the GatorGrade issue: reporting and
CI, output and scoring options, configuration options, report history and
filtering, auto-hint, and broader assignment content. Link each one to its
follow-up issue once it exists.
-->

## License

The repository uses the GNU GPL v3, the same
[license](https://github.com/GatorEducator/gatorgrade/blob/main/LICENSE)
as GatorGrade.