from decimal import Decimal
from unittest.mock import MagicMock
from app.commands import CalculatorCommand, CommandQueue
from app.operations import Addition, Multiplication


def test_command():
    command = CalculatorCommand(
        Addition(),
        Decimal("5"),
        Decimal("3")
    )

    assert command.execute() == Decimal("8")


def test_command_queue(calculator):
    queue = CommandQueue()

    queue.add(
        CalculatorCommand(Addition(), Decimal("5"), Decimal("3"))
    )
    queue.add(
        CalculatorCommand(Multiplication(), Decimal("4"), Decimal("2"))
    )

    results = queue.execute_all(calculator)

    assert results == [Decimal("8"), Decimal("8")]
    assert len(queue.commands) == 0
    assert len(calculator.history) == 2


def test_queue_observers(calculator):
    queue = CommandQueue()
    observer = MagicMock()
    calculator.add_observer(observer)

    queue.add(
        CalculatorCommand(Addition(), Decimal("5"), Decimal("3"))
    )

    queue.execute_all(calculator)

    observer.update.assert_called_once_with(calculator.history[-1])


def test_empty_queue(calculator):
    queue = CommandQueue()

    results = queue.execute_all(calculator)

    assert results == []
    assert len(queue.commands) == 0