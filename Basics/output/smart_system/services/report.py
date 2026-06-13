from services.calculator import Calculator
from utils.logger import Logger
from config.settings import APP_NAME, VERSION

class ReportGenerator:
    def __init__(self):
        self.calculator = Calculator()
        self.logger = Logger()

    def generate_report(self, a, b):
        self.logger.log("Generating report...")
        add_result = self.calculator.add(a, b)
        multiply_result = self.calculator.multiply(a, b)

        print("\n==========================")
        print(f"App: {APP_NAME} (v{VERSION})")
        print("Results:")
        print(f"Addition: {add_result}")
        print(f"Multiplication: {multiply_result}")
        print("==========================")