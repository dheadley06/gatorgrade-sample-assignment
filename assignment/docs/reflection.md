# Calculator Assignment Reflection

Replace each placeholder below with your own response. Write at least two
complete sentences for each question.

## What did you learn by finishing the multiply and average functions?

Finishing multiply showed me that a placeholder return value can look correct
for some inputs, since returning zero still passed the multiply by zero test.
Finishing average taught me to compute the mean with sum and len instead of
writing a loop by hand.

## How did you decide what average should do when given an empty list?

The average of an empty list is undefined, and dividing by a length of zero
would crash with a ZeroDivisionError. I raised a ValueError with a clear
message instead, which matches how the divide function handles a zero divisor.

## Which test case was the most helpful while you worked, and why?

The test for averaging an empty list was the most helpful because it was the
only one that failed after I wrote the basic formula. It reminded me to handle
the edge case before calculating the result.
