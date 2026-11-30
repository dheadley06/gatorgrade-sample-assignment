# Contributing

<!--
Note: replace every comment in this file with real content.

Explain that this repository grows alongside GatorGrade. When GatorGrade
gains a feature, this repository should gain a way to try it.
-->

## Branches

<!--
Explain the two long-lived branches:

- main holds the unfinished assignment and must always produce the
  documented mix of passing and failing checks.
- solution holds the finished assignment and must always pass every check.

Never merge solution into main. After changing main, update solution with:
git checkout solution, then git merge main.
-->

## Adding a Check for a New GatorGrade Feature

<!--
List the steps:

1. Add the check to gatorgrade.yml at the repository root, nested under
   assignment/ when it targets a student file.
2. Add or change files under assignment/ if the check needs them.
3. Decide whether the check should pass or fail on main, and make sure it
   passes on solution.
4. Update the Checks table in README.md.
5. Refresh the captured output in docs/expected-output.md.
6. Merge main into solution and confirm solution still scores 100%.
-->

## Rules for gatorgrade.yml

<!--
Cover these:

- gatorgrade.yml, pyproject.toml, and uv.lock stay at the repository root,
  because CountCommits only finds the .git folder where gatorgrade runs.
- Shell commands run from the repository root, even when nested under a
  file, so they need full paths such as assignment/src/calculator.py.
- Use uv run --quiet for shell commands so that uv warnings do not fill up
  the diagnostics.
- Do not use exact: true for CountCommits, since the history grows with
  every merged pull request.
-->

## Commit Messages

<!--
Describe the commit style used so far: a Conventional Commits prefix (feat,
fix, test, chore, refactor, docs), a colon, and a capitalized summary. For
example: "docs: Add expected output for the solution branch".
-->
