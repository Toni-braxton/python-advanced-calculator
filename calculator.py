import math
from numbers import Real


class Calculator:
    def __init__(self):
        """Initialize the calculator with basic operations."""
        self.operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": self._divide,
        }

    @staticmethod
    def _divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    def add_operation(self, symbol, function):
        """Register a new operation using its symbol and function."""
        if not isinstance(symbol, str) or not symbol.strip():
            raise ValueError("The operation symbol must be a non-empty string.")
        if not callable(function):
            raise TypeError("The operation must be a callable function.")
        self.operations[symbol.strip()] = function

    def calculate(self, first_number, operation_symbol, second_number):
        """Perform an operation after validating the inputs."""
        if not isinstance(first_number, Real) or isinstance(first_number, bool):
            message = "The first value must be a number."
            print(f"Error: {message}")
            raise TypeError(message)

        if not isinstance(second_number, Real) or isinstance(second_number, bool):
            message = "The second value must be a number."
            print(f"Error: {message}")
            raise TypeError(message)

        if operation_symbol not in self.operations:
            message = f"Invalid operation: {operation_symbol!r}"
            print(f"Error: {message}")
            raise ValueError(message)

        try:
            return self.operations[operation_symbol](first_number, second_number)
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print(f"Error: {error}")
            raise


# Advanced operations. Each function accepts two numbers to match calculate().
def exponentiation(a, b):
    return a ** b


def square_root(a, _unused):
    if a < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(a)


def logarithm(a, base):
    if a <= 0:
        raise ValueError("The logarithm input must be greater than zero.")
    if base <= 0 or base == 1:
        raise ValueError("The logarithm base must be greater than zero and not equal to one.")
    return math.log(a, base)


def main():
    calculator = Calculator()
    calculator.add_operation("^", exponentiation)
    calculator.add_operation("sqrt", square_root)
    calculator.add_operation("log", logarithm)

    print("Advanced Python Calculator")
    print("Operations: +, -, *, /, ^, sqrt, log")
    print("For sqrt, the first number is used and the second is ignored.")
    print("For log, enter the number first and the logarithm base second.")
    print("Type 'q' at an operation prompt to quit.")

    while True:
        try:
            first_input = input("\nEnter the first number (or q to quit): ").strip()
            if first_input.lower() == "q":
                print("Goodbye!")
                break

            first_number = float(first_input)
            operation = input("Enter operation (+, -, *, /, ^, sqrt, log): ").strip()
            if operation.lower() == "q":
                print("Goodbye!")
                break

            second_input = input("Enter the second number: ").strip()
            second_number = float(second_input)

            result = calculator.calculate(first_number, operation, second_number)
            print("Result:", result)

        except ValueError as error:
            # This also handles non-numeric text entered for a number.
            print(f"Input/calculation error: {error}")
        except (TypeError, ZeroDivisionError, OverflowError) as error:
            print(f"Calculation error: {error}")


if __name__ == "__main__":
    main()
