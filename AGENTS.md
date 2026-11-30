# AGENTS.md

Guidelines for AI coding agents, and the humans who direct them, working in
this repository. Read the whole file before making any change.

## What This Repository Is

This repository is a **sample assignment for manually testing
[GatorGrade](https://github.com/GatorEducator/gatorgrade)**. It is a test
fixture, not real course material and not a library.

The assignment is **unfinished on purpose**. On `main`, some GatorGrade
checks must fail so that developers can see GatorGrade's failure output.
That means the following are **correct and expected** on `main`:

- `assignment/src/calculator.py` contains TODO comments, and `multiply` and
  `average` return a placeholder value of `0`.
- `assignment/docs/reflection.md` contains TODO placeholders.
- `uv run pytest` reports **4 failed, 6 passed**.
- `gatorgrade` exits with a non-zero status.

**Do not "fix" any of these on `main`.** Finishing the TODOs, changing the
placeholders, or making the failing tests pass on `main` breaks the
repository's purpose. The finished version lives on the `solution` branch.

## Repository Layout

```text
assignment/              what a student works on
  src/calculator.py      starter program with unfinished functions
  tests/test_calculator.py
  docs/reflection.md     student reflection with placeholders
docs/                    developer documentation
  expected-output.md
  CONTRIBUTING.md
gatorgrade.yml           GatorGrade configuration (must stay at the root)
pyproject.toml           pytest configuration and dev dependency
uv.lock                  locked dependency versions (commit it)
README.md                landing page for developers
AGENTS.md                this file
```

`gatorgrade.yml`, `pyproject.toml`, and `uv.lock` **must stay at the
repository root**. GatorGrader's CountCommits check only looks for the
`.git` folder in the directory where `gatorgrade` runs, without searching
parent folders. Running from a subfolder, or moving the config into
`assignment/`, makes CountCommits report 0 commits.

## Branches and Their Invariants

There are two long-lived branches, and each one must always produce an exact
result.

| Branch | Assignment state | Checks | Points | pytest |
| --- | --- | --- | --- | --- |
| `main` | unfinished | 3/6 (50%) | 3/9 (33%) | 4 failed, 6 passed |
| `solution` | finished | 6/6 (100%) | 9/9 (100%) | 10 passed |

- Make shared changes (config, tests, docs, layout) on `main` first.
- Then bring `solution` up to date with `git checkout solution` and
  `git merge main`.
- **Never merge `solution` into `main`**, since that would publish the
  answers and break the expected failures.
- If a change is meant to alter either result, update the Checks table in
  `README.md` and the captured output in `docs/expected-output.md` in the
  same change.

## Tooling

- Python 3.11 or later, managed with [uv](https://docs.astral.sh/uv/). Use
  `uv` for everything. Do not use `pip`, `venv`, or a bare `python`/`python3`
  command, because `python3` does not exist on Windows and `python` may not
  exist on macOS or Linux.
- The repository must work the same way on Windows, macOS, and Linux.
- `pytest` is the only dependency. Do not add another one without a
  discussion in an issue first. If `pyproject.toml` changes, run `uv sync`
  and commit the updated `uv.lock`.

### Commands

Run every command from the **repository root**.

```bash
uv sync
```

```bash
uv run pytest
```

```bash
uvx gatorgrade
```

To test a local GatorGrade checkout instead of the released version:

```bash
uv run --project <path-to-gatorgrade> gatorgrade
```

When an agent captures or pipes GatorGrade's output, add
`--no-progress-bar` and set `PYTHONIOENCODING=utf-8`. Without the encoding
variable, piped output on Windows can crash with a `UnicodeEncodeError`
while drawing box characters. That's a GatorGrade bug, not a problem with
this repository.

```bash
PYTHONIOENCODING=utf-8 uvx gatorgrade --no-progress-bar
```

## Rules for Each Kind of File

### gatorgrade.yml

- Shell checks always run from the repository root, even when nested under a
  file. Use full paths such as `assignment/src/calculator.py`.
- Run tools through `uv run --quiet`. Without `--quiet`, uv warnings fill up
  the 5-line diagnostic shown for failing checks.
- Nest file checks under folder keys (`assignment:` → `src:` →
  `calculator.py:`). GatorGrade joins them into a path.
- Keep CountCommits at `count: 5` without `exact: true`. History grows with
  every merged pull request, so an exact count would break.
- Give every check a clear `description` and an integer `weight`.

### assignment/src/calculator.py

- The two TODO checks count every occurrence of the text `TODO` in
  `assignment/src/calculator.py` and `assignment/docs/reflection.md`,
  including comments, docstrings, and instructions. Never add the word
  anywhere in those files unless it's a deliberate new placeholder, and
  make sure `solution` removes every one. Elsewhere in the repository the
  word is harmless.
- Keep at least one `if` statement, because a check requires it.
- Unfinished functions must return a wrong placeholder value rather than
  raise an error or crash, so that "Run the calculator program" keeps
  passing on `main` while the tests fail.
- Keep the code short and readable at the level of an introductory student,
  with type hints and single-line docstrings.

### assignment/tests/test_calculator.py

- Each test checks one behavior and has a descriptive `test_` name and a
  single-line docstring.
- Tests for unfinished functions must fail on `main` and pass on
  `solution`.
- `test_multiply_by_zero_returns_zero` passes on `main` **on purpose**,
  because the placeholder happens to return `0`. It demonstrates a test that
  passes for the wrong reason. Do not remove or "fix" it.
- Tests must not print output or depend on running in a particular order.

### Documentation

- Markdown lines must be 80 characters or fewer.
- `README.md` stays at the root. Developer docs go in the root `docs/`
  folder. `assignment/docs/` is only for files that students edit.
- Some docs are still skeletons. Each starts with a "Note: replace every
  comment in this file with real content" line and has HTML comments
  describing what to write. Replace a comment with real content instead of
  adding text around it, and remove the Note line once a file is complete.
- Keep facts consistent across `README.md`, `docs/expected-output.md`, and
  `docs/CONTRIBUTING.md`, especially check names, weights, and scores.

## Verifying a Change

Before handing work back, run these steps and report the actual results:

1. On `main`, from the root, run `uv run pytest`. Expect 4 failed and 6
   passed.
2. On `main`, run GatorGrade. Expect 3/6 checks and 3/9 points.
3. If the change affects `solution`, merge `main` into it, then run
   GatorGrade there. Expect 6/6 checks and 9/9 points.
4. Check that every Markdown line you touched is 80 characters or fewer.

If a result differs from what is expected and the change was not meant to
alter it, stop and report it. Do not adjust the expectations to match.

## Git and Commits

- The human developer makes commits and pushes. Do not commit, push, or
  open pull requests unless asked to. Give the developer the commands to run
  instead.
- Do not run destructive commands such as `git stash`, `git reset --hard`,
  `git clean`, or force pushes.
- Commit messages use a Conventional Commits prefix (`feat`, `fix`, `test`,
  `docs`, `refactor`, `chore`) followed by a capitalized summary, for
  example `docs: Add expected output for the solution branch`.
- When an AI agent contributed to a commit, add a `Co-Authored-By:` trailer
  naming the agent, as a separate paragraph at the end of the message.

## Scope

This repository covers only the core GatorGrade use cases: GatorGrader file
checks, CountCommits, shell checks, weights, and pass/fail output. More
advanced features (reports, GitHub Actions, filtering, auto-hint, extra
languages, and so on) are planned as separate follow-up issues. Do not add
them unless the task asks for one, and when one is added, follow the steps
in `docs/CONTRIBUTING.md`.
