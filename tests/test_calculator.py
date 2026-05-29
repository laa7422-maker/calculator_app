"""
tests/test_calculator.py

Integration tests for the calculator() REPL function in app.calculator.
Uses pytest's monkeypatch to simulate user input and captures stdout
to verify the correct output is printed.
"""

import sys
from io import StringIO
from app.calculator import calculator


def run_calculator(monkeypatch, inputs):
    """
    Helper: simulate a sequence of user inputs to the REPL and
    return all printed output as a single string.
    """
    input_iter = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _: next(input_iter))
    captured = StringIO()
    sys.stdout = captured
    calculator()
    sys.stdout = sys.__stdout__
    return captured.getvalue()


# --- Positive Operation Tests ---

def test_repl_addition(monkeypatch):
    output = run_calculator(monkeypatch, ["add 2 3", "exit"])
    assert "Result: 5.0" in output


def test_repl_subtraction(monkeypatch):
    output = run_calculator(monkeypatch, ["subtract 10 4", "exit"])
    assert "Result: 6.0" in output


def test_repl_multiplication(monkeypatch):
    output = run_calculator(monkeypatch, ["multiply 4 5", "exit"])
    assert "Result: 20.0" in output


def test_repl_division(monkeypatch):
    output = run_calculator(monkeypatch, ["divide 10 2", "exit"])
    assert "Result: 5.0" in output


# --- Error Handling Tests ---

def test_repl_division_by_zero(monkeypatch):
    output = run_calculator(monkeypatch, ["divide 5 0", "exit"])
    assert "Division by zero is not allowed" in output


def test_repl_unknown_command(monkeypatch):
    output = run_calculator(monkeypatch, ["modulus 5 3", "exit"])
    assert "Unknown command" in output


def test_repl_invalid_number_input(monkeypatch):
    output = run_calculator(monkeypatch, ["add two three", "exit"])
    assert "Invalid input" in output


def test_repl_too_few_arguments(monkeypatch):
    output = run_calculator(monkeypatch, ["add 5", "exit"])
    assert "Invalid input" in output


# --- Exit Test ---

def test_repl_exit(monkeypatch):
    output = run_calculator(monkeypatch, ["exit"])
    assert "Goodbye" in output
