from decimal import Decimal
from collections import deque
from app.operations import Operation


class CalculatorCommand:
    """
    Encapsulate a calculator operation request.
    """

    def __init__(
        self,
        operation: Operation,
        operand1: Decimal,
        operand2: Decimal
    ):
        self.operation = operation
        self.operand1 = operand1
        self.operand2 = operand2

    def execute(self):
        return self.operation.execute(self.operand1, self.operand2)


class CommandQueue:
    """
    Store and execute calculator commands in order.
    """

    def __init__(self):
        self.commands = deque()

    def add(self, command: CalculatorCommand) -> None:
        self.commands.append(command)

    def execute_all(self, calculator):
        results = []

        while self.commands:
            command = self.commands.popleft()
            calculator.set_operation(command.operation)
            results.append(
                calculator.perform_operation(
                    command.operand1,
                    command.operand2
                )
            )

        return results