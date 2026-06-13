from utils.logger import Logger

class Cart:
    def __init__(self):
        self.products = []
        self.logger = Logger()

    def add_product(self, product):
        self.products.append(product)
        self.logger.log(f"Added product: {product.name} - ${product.price}")

    def calculate_total(self):
        total = sum(p.price for p in self.products)
        self.logger.log(f"Total cost calculated: ${total}")
        return total