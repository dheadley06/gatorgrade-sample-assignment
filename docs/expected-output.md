# Expected Output

<!--
Note: replace every comment in this file with real content.

Show what GatorGrade prints in each scenario, with notes explaining the
important lines. Capture output by running gatorgrade from the repository
root. Adding --no-progress-bar gives cleaner output to copy.
-->

## Default State on Main

<!--
Run gatorgrade on main and paste the output in a text code block. Expected
summary: 3/6 checks (50%) and 3/9 points (33%).

Notes to add:

- The two TODO checks report how many TODOs remain (2 in the calculator and
  3 in the reflection).
- The test check's diagnostic lists the failing tests but is truncated after
  5 lines, so only 3 of the 4 failures appear.
- test_multiply_by_zero_returns_zero passes even though multiply is
  unfinished, which is an example of a test that passes for the wrong
  reason.
-->

## Solution Branch

<!--
Run git checkout solution, then gatorgrade, and paste the output. Expected
summary: 6/6 checks (100%) and 9/9 points (100%). Then switch back with git
checkout main.
-->

## Fresh Template Copy

<!--
Create a repository from the template, clone it, and run gatorgrade. Show
that CountCommits fails with the diagnostic "Found 1 commit(s) in the Git
repository", and that it passes after four more commits.
-->

## Shallow Clone

<!--
Run git clone --depth 1, then gatorgrade, and show that CountCommits fails
with 1 commit even though the full repository has more.
-->
