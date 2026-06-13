from utils.logger import Logger
from utils.formatter import Formatter

class Calculator:
    def __init__(self):
        self.logger = Logger()
        self.formatter = Formatter()

    def add(self, a, b):
        result = a + b
        self.logger.log(f"Adding {a} + {b}")
        return self.formatter.format_currency(result)

    def multiply(self, a, b):
        result = a * b
        self.logger.log(f"Multiplying {a} * {b}")
        return self.formatter.format_currency(result)