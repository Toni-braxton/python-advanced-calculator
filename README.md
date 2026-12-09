# Python Advanced Calculator

An interactive command-line calculator built with Python and object-oriented programming (OOP). The `Calculator` class stores operations in a dictionary, and custom operations can be registered with `add_operation()`.

## Features

- Addition (`+`), subtraction (`-`), multiplication (`*`), and division (`/`)
- Exponentiation (`^`)
- Square root (`sqrt`)
- Logarithm (`log`) with a user-specified base
- Validates numeric inputs and operation symbols
- Handles division by zero, invalid square roots, and invalid logarithm arguments
- Runs repeatedly until the user chooses to quit

## Requirements

- Python 3
- No third-party packages required (uses Python's built-in `math` library)

## Run the Program

From a terminal in this repository, run:

```bash
python calculator.py
```

## How to Use

1. Enter the first number.
2. Enter an operation: `+`, `-`, `*`, `/`, `^`, `sqrt`, or `log`.
3. Enter the second number.
4. Read the result and continue, or type `q` at an input prompt to exit.

### Advanced operations

- `^`: raises the first number to the power of the second number (for example, `2 ^ 3 = 8`).
- `sqrt`: calculates the square root of the first number; the second number is ignored.
- `log`: calculates the logarithm of the first number using the second number as the base (for example, `log(8, 2) = 3`).

## Project Concepts

This project practices classes, instance attributes, dictionaries, methods, higher-order functions, input validation, exception handling, loops, and the `math` module.
