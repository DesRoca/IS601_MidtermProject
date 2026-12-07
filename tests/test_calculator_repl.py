from app.calculator_repl import calculator_repl
from app.exceptions import OperationError
from unittest.mock import patch

def test_queue_command():
    inputs = [
        "queue",
        "add",
        "5",
        "3",
        "run_queue",
        "exit"
    ]

    with patch("builtins.input", side_effect=inputs):
        calculator_repl()


def test_empty_queue():
    inputs = ["run_queue", "exit"]

    with patch("builtins.input", side_effect=inputs):
        calculator_repl()


def test_queue_error():
    inputs = ["queue", "add", "invalid", "3", "exit"]

    with patch("builtins.input", side_effect=inputs):
        calculator_repl()


def test_run_queue_error():
    with patch("builtins.input", side_effect=["run_queue", "exit"]):
        with patch(
            "app.commands.CommandQueue.execute_all",
            side_effect=OperationError("Test error"),
        ):
            calculator_repl()


def test_queue_unexpected_error():
    with patch("builtins.input", side_effect=["queue", "add", "5", "3", "exit"]):
        with patch("app.calculator_repl.OperationFactory.create_operation", side_effect=Exception("Test error")):
            calculator_repl()


def test_run_queue_unexpected_error():
    with patch("builtins.input", side_effect=["run_queue", "exit"]):
        with patch(
            "app.commands.CommandQueue.execute_all",
            side_effect=Exception("Test error"),
        ):
            calculator_repl()