# Expected Output

This document shows the expected output for running Gatorgrade on each of the
branches in this repository.

## Default State on Main

Running GatorGrade on the main branch should provide an output with 3/6 passing
checks. This allows for testing both passing and failing checks.

```bash
✓  Have at least 5 commits in the repository
✓  Run the calculator program without errors
✕  Complete all TODOs in the calculator program
✓  Use at least one if statement in the calculator program
✕  Pass all calculator test cases
✕  Complete all TODOs in the reflection

──────────────────────────────────────

────────── Failing Check(s) ──────────

✕  Complete all TODOs in the calculator program
   → Diagnostic: Found 2 fragment(s) in the calculator.py or the output while expecting exactly 0
   → Details: check: MatchFileFragment, fragment: TODO, count: 0, exact: True
   → Weight: 2
✕  Pass all calculator test cases
   → Diagnostic:
     .....F.FFF                                                               [100%]
     =========================== short test summary info ============================
     FAILED assignment/tests/test_calculator.py::test_multiply_returns_product_of_two_numbers
     FAILED assignment/tests/test_calculator.py::test_average_returns_mean_of_numbers
     FAILED assignment/tests/test_calculator.py::test_average_of_one_number_returns_that_number
   ... (output truncated from 7 to 5 line(s))
   → Weight: 3
   → Run this command: uv run --quiet pytest -q --tb=no
✕  Complete all TODOs in the reflection
   → Diagnostic: Found 3 fragment(s) in the reflection.md or the output while expecting exactly 0
   → Details: check: MatchFileFragment, fragment: TODO, count: 0, exact: True
   → Weight: 1

- Project: gatorgrade-sample-assignment
- Checks: 3/6 (50%)
- Points: 3/9 (33%)
```

Important notes to add:

- The two TODO checks report how many TODOs remain (2 in the calculator and
  3 in the reflection).
- The test check's diagnostic lists the failing tests but is truncated after
  5 lines, so only 3 of the 4 failures appear.
- test_multiply_by_zero_returns_zero passes even though multiply is
  unfinished, which is an example of a test that passes for the wrong
  reason.

## Solution Branch

Running GatorGrade on the solution branch should provide an output of 6/6
passing checks.

```bash
✓  Have at least 5 commits in the repository
✓  Run the calculator program without errors
✓  Complete all TODOs in the calculator program
✓  Use at least one if statement in the calculator program
✓  Pass all calculator test cases
✓  Complete all TODOs in the reflection

- Project: gatorgrade-sample-assignment
- Checks: 6/6 (100%)
- Points: 9/9 (100%)
```

## CountCommits
To test output for the CountCommits check, see the README for creating a
template (Mode 2) or shallow cloning (Mode 3). These options will have only one
commit, so GatorGrade should then fail that check until further commits are
made.
