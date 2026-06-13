# test_finance.py

from finance import TaxCalculator

# Create object
tax_calc = TaxCalculator()

# Test with different incomes
print("Income: 200000, Tax:", tax_calc.calculate_tax(200000))
print("Income: 400000, Tax:", tax_calc.calculate_tax(400000))
print("Income: 800000, Tax:", tax_calc.calculate_tax(800000))
print("Income: 1500000, Tax:", tax_calc.calculate_tax(1500000))