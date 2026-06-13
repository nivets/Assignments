# finance.py

class TaxCalculator:
    def calculate_tax(self, income):
        if income <= 250000:
            return 0
        elif income <= 500000:
            return income * 0.05   # 5% tax
        elif income <= 1000000:
            return income * 0.20   # 20% tax
        else:
            return income * 0.30   # 30% tax