"""
Order Processing System
A simple e-commerce order processor with various technical debt issues
"""

class OrderProcessor:
    def __init__(self):
        self.orders = []
        self.db_connection = "mysql://root:password123@localhost/orders"

    def process_order(self, customer_name, items, payment_type):
        # Calculate total
        total = 0
        for item in items:
            if item['type'] == 'book':
                total += item['price'] * 0.9  # 10% discount on books
            elif item['type'] == 'electronics':
                total += item['price'] * 0.95  # 5% discount on electronics
            else:
                total += item['price']

        # Add shipping
        if total < 50:
            total += 5.99

        # Apply tax
        total = total * 1.19  # 19% VAT

        # Process payment
        if payment_type == 'credit_card':
            # Connect to payment gateway
            print("Processing credit card payment...")
            # Simulate payment
            payment_successful = True
        elif payment_type == 'paypal':
            # Connect to PayPal
            print("Processing PayPal payment...")
            payment_successful = True
        else:
            payment_successful = False

        # Save to database
        if payment_successful:
            order = {
                'customer': customer_name,
                'items': items,
                'total': total,
                'status': 'completed'
            }
            self.orders.append(order)

            # Send confirmation email
            email_body = "Dear " + customer_name + ",\n\nYour order has been confirmed.\n"
            email_body += "Total amount: €" + str(total) + "\n"
            email_body += "Items:\n"
            for item in items:
                email_body += "- " + item['name'] + ": €" + str(item['price']) + "\n"
            print("Sending email:", email_body)

            # Update inventory
            for item in items:
                if item['type'] == 'book':
                    # Query database
                    query = "UPDATE inventory SET stock = stock - 1 WHERE product_id = " + str(item['id'])
                    print("Executing:", query)
                elif item['type'] == 'electronics':
                    # Query database
                    query = "UPDATE inventory SET stock = stock - 1 WHERE product_id = " + str(item['id'])
                    print("Executing:", query)
                else:
                    # Query database
                    query = "UPDATE inventory SET stock = stock - 1 WHERE product_id = " + str(item['id'])
                    print("Executing:", query)

            return True
        else:
            return False

    def get_customer_orders(self, customer_name):
        customer_orders = []
        for order in self.orders:
            if order['customer'] == customer_name:
                customer_orders.append(order)
        return customer_orders

    def calculate_revenue(self):
        revenue = 0
        for order in self.orders:
            if order['status'] == 'completed':
                revenue += order['total']
        return revenue


# Example usage
if __name__ == "__main__":
    processor = OrderProcessor()

    # Process an order
    items = [
        {'id': 1, 'name': 'Python Programming Book', 'price': 29.99, 'type': 'book'},
        {'id': 2, 'name': 'Wireless Mouse', 'price': 15.99, 'type': 'electronics'}
    ]

    processor.process_order("John Doe", items, "credit_card")

    # Get customer orders
    orders = processor.get_customer_orders("John Doe")
    print(f"\nFound {len(orders)} orders for John Doe")

    # Calculate revenue
    revenue = processor.calculate_revenue()
    print(f"Total revenue: €{revenue:.2f}")
