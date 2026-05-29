# Python Calculator

A command-line calculator application built with Python, featuring automated tests and GitHub Actions CI.

## Features

- Addition, subtraction, multiplication, and division
- Interactive REPL (Read-Eval-Print Loop) command-line interface
- Automated tests with 100% code coverage using pytest
- Continuous Integration via GitHub Actions

## Project Structure

```
calculator_app/
├── app/
│   ├── calculator/      # REPL calculator function
│   └── operations/      # Arithmetic functions
├── tests/
│   ├── test_calculator.py
│   └── test_operations.py
├── .github/workflows/tests.yml
├── main.py
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd calculator_app

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Example:
```
calc> add 10 5
Result: 15.0
calc> divide 9 3
Result: 3.0
calc> exit
Goodbye!
```

## Running Tests

```bash
pytest
```

## CI/CD

GitHub Actions automatically runs all tests on every push to `main`.
