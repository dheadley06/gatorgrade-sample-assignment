"""A small calculator program for the GatorGrade sample assignment."""


def add(first: float, second: float) -> float:
    """Return the sum of two numbers."""
    return first + second


def subtract(first: float, second: float) -> float:
    """Return the difference of two numbers."""
    return first - second


def divide(first: float, second: float) -> float:
    """Return the quotient of two numbers."""
    if second == 0:
        raise ValueError("Cannot divide by zero.")
    return first / second


def multiply(first: float, second: float) -> float:
    """Return the product of two numbers."""
    # TODO: return the product of first and second instead of zero
    return 0


def average(numbers: list[float]) -> float:
    """Return the average of a list of numbers."""
    # TODO: return the average of the numbers, raising a ValueError
    # when the list is empty, instead of always returning zero
    return 0


def main() -> None:
    """Display the result of each calculator operation."""
    print(f"add(6, 3) = {add(6, 3)}")
    print(f"subtract(6, 3) = {subtract(6, 3)}")
    print(f"multiply(6, 3) = {multiply(6, 3)}")
    print(f"divide(6, 3) = {divide(6, 3)}")
    print(f"average([6, 3, 9]) = {average([6, 3, 9])}")


if __name__ == "__main__":
    main()
