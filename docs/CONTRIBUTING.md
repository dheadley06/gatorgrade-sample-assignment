# Contributing

This repository was created as a way to test GatorGrade. As GatorGrade is
updated, consider if any changes should be made to this repository to
reflect that.

## Branches

This repository currently has two branches:

- Main is an example of an unfinished assignment. It must always produce the
documented output (see `expected-output.md`) of a mix of passing and failing
checks.
- Solution is an example of a finished assignment. It must always produce the
documented output (see `expected-output.md`) of every check passing.

Never merge solution into main. After changing main, update solution with:
git checkout solution, then git merge main.

## Adding a Check for a New GatorGrade Feature

Follow these steps when adding a new check:

1. Add the check to the `gatorgrade.yml` file found in the root of this
repository. Be sure the check targets the correct file.
2. Add or changes the files the check is being run on if necessary.
3. Know whether or not the check should pass on main. It should always pass on
solution.
4. Update the Checks table in `README.md`.
5. Update the output in `docs/expected-output.md`.
6. Push the changes to main. Then, merge main into solution. Confirm solution
still passes all checks.

## Rules for gatorgrade.yml

- `gatorgrade.yml`, `pyproject.toml`, and `uv.lock` must all stay in the root
of the repository. This is because CountCommits only finds the .git folder
where GatorGrade runs
- Any shell commands will need full paths such as assignment/src/calculator.py
because they run from the root.
- Use uv run --quiet for shell commands so that uv warnings do not fill up
  the diagnostics.
- Do not use exact: true for CountCommits, as the history grows with
  every merged pull request. Doing so could cause solution to fail.


## Commit Messages

When writing a commit message, use the following format:
`<Conventional Commits prefix>: <Capitalized Summary>`. For example: "docs: Add
expected output for the solution branch". See
[here](https://www.conventionalcommits.org/en/v1.0.0/)
for Conventional Commits prefixes (feat, fix, chore, refactor, docs, etc.).
