from models.product import Product
from services.cart import Cart

def main():
    cart = Cart()

    # Add products
    p1 = Product("Laptop", 800)
    p2 = Product("Headphones", 150)
    p3 = Product("Mouse", 50)

    cart.add_product(p1)
    cart.add_product(p2)
    cart.add_product(p3)

    # Calculate total
    total = cart.calculate_total()
    print(f"Final Total: ${total}")

if __name__ == "__main__":
    main()