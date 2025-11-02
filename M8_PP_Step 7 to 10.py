# Steps 7–10 Combined: Shopping Cart Program
# Includes add item, remove item, and change item quantity options

# ---------- Class Definitions ----------

# ItemToPurchase class (from milestone 1)
class ItemToPurchase:
    def __init__(self, item_name="none", item_price=0.0, item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${total}")

# ShoppingCart class (from milestone 2, expanded for steps 8–10)
class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    # Step 8: Add item
    def add_item(self, item):
        self.cart_items.append(item)

    # Step 9: Remove item
    def remove_item(self, item_name):
        found = False
        for item in self.cart_items:
            if item.item_name.lower() == item_name.lower():
                self.cart_items.remove(item)
                found = True
                print(f"{item_name} removed from cart.")
                break
        if not found:
            print("Item not found in cart. Nothing removed.")

    # Step 10: Modify item quantity
    def modify_item(self, modified_item):
        found = False
        for item in self.cart_items:
            if item.item_name.lower() == modified_item.item_name.lower():
                item.item_quantity = modified_item.item_quantity
                found = True
                print(f"Quantity for {item.item_name} updated to {item.item_quantity}.")
                break
        if not found:
            print("Item not found in cart. Nothing modified.")

    # Print all items and total
    def print_total(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()

# ---------- Main Program ----------

def main():
    # Step 7: Prompt for customer name and date
    customer_name = input("Enter customer's name:\n")
    current_date = input("Enter today's date:\n")

    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}\n")

    # Create ShoppingCart object
    customer_cart = ShoppingCart(customer_name, current_date)

    # Step 8: Add item to cart
    print("ADD ITEM TO CART")
    item_name = input("Enter the item name:\n")
    item_description = input("Enter the item description:\n")
    item_price = float(input("Enter the item price:\n"))
    item_quantity = int(input("Enter the item quantity:\n"))

    # Create and add the item
    new_item = ItemToPurchase(item_name, item_price, item_quantity, item_description)
    customer_cart.add_item(new_item)

    # Display cart
    customer_cart.print_total()

    # Step 9: Remove item from cart
    print("\nREMOVE ITEM FROM CART")
    item_to_remove = input("Enter name of item to remove:\n")
    customer_cart.remove_item(item_to_remove)

    # Display updated cart
    customer_cart.print_total()

    # Step 10: Change item quantity
    print("\nCHANGE ITEM QUANTITY")
    item_to_change = input("Enter the item name:\n")
    new_quantity = int(input("Enter the new quantity:\n"))

    # Create a temporary ItemToPurchase object with updated quantity
    modified_item = ItemToPurchase(item_name=item_to_change, item_quantity=new_quantity)
    customer_cart.modify_item(modified_item)

    # Display final cart
    customer_cart.print_total()

# ---------- Run Program ----------
if __name__ == "__main__":
    main()
