import random
from datetime import datetime
import re

class PaymentProcessor:
    """Handles payment processing for bus tickets"""
    
    def __init__(self):
        self.payment_methods = {
            1: "Credit Card",
            2: "Debit Card",
            3: "Mobile Money (EcoCash)",
            4: "PayPal",
            5: "Cash on Boarding"
        }
        self.transactions = []
    
    def display_payment_methods(self):
        print("\n========== PAYMENT METHODS ==========")
        for key, method in self.payment_methods.items():
            print(f"{key}. {method}")
        print("=====================================")
    
    def validate_credit_card(self, card_number):
        """Validate credit card using Luhn algorithm"""
        if not card_number.isdigit() or len(card_number) != 16:
            return False
        
        digits = [int(d) for d in card_number]
        checksum = 0
        
        for i, digit in enumerate(reversed(digits)):
            if i % 2 == 1:
                digit *= 2
                if digit > 9:
                    digit -= 9
            checksum += digit
        
        return checksum % 10 == 0
    
    def validate_mobile_money(self, phone_number):
        """Validate mobile money number"""
        # Simple validation for format like 0771234567 or +263771234567
        pattern = r'^(\+263|0)[0-9]{9}$'
        return bool(re.match(pattern, phone_number))
    
    def process_payment(self, amount, payment_method):
        """Process payment based on method"""
        print(f"\n========== PAYMENT PROCESSING ==========")
        print(f"Amount to Pay: USD ${amount}")
        
        if payment_method == 1:  # Credit Card
            return self.process_credit_card(amount)
        
        elif payment_method == 2:  # Debit Card
            return self.process_debit_card(amount)
        
        elif payment_method == 3:  # Mobile Money
            return self.process_mobile_money(amount)
        
        elif payment_method == 4:  # PayPal
            return self.process_paypal(amount)
        
        elif payment_method == 5:  # Cash on Boarding
            return self.process_cash_on_boarding(amount)
        
        else:
            print("Invalid payment method!")
            return False
    
    def process_credit_card(self, amount):
        """Process credit card payment"""
        print("\n--- Credit Card Payment ---")
        
        try:
            card_number = input("Enter 16-digit card number: ").strip()
            
            if not self.validate_credit_card(card_number):
                print("❌ Invalid card number!")
                return False
            
            expiry = input("Enter expiry date (MM/YY): ").strip()
            if not re.match(r'^\d{2}/\d{2}$', expiry):
                print("❌ Invalid expiry date format!")
                return False
            
            cvv = input("Enter CVV (3 digits): ").strip()
            if not cvv.isdigit() or len(cvv) != 3:
                print("❌ Invalid CVV!")
                return False
            
            # Simulate payment processing
            print("\n⏳ Processing payment...")
            transaction_id = f"CC{random.randint(100000, 999999)}"
            print(f"✅ Payment successful!")
            print(f"Transaction ID: {transaction_id}")
            print(f"Amount charged: USD ${amount}")
            
            self.transactions.append({
                "method": "Credit Card",
                "amount": amount,
                "transaction_id": transaction_id,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "status": "Success"
            })
            
            return True
        
        except Exception as e:
            print(f"❌ Payment failed: {str(e)}")
            return False
    
    def process_debit_card(self, amount):
        """Process debit card payment"""
        print("\n--- Debit Card Payment ---")
        
        try:
            card_number = input("Enter 16-digit debit card number: ").strip()
            
            if not self.validate_credit_card(card_number):
                print("❌ Invalid card number!")
                return False
            
            pin = input("Enter 4-digit PIN: ").strip()
            if not pin.isdigit() or len(pin) != 4:
                print("❌ Invalid PIN!")
                return False
            
            # Simulate payment processing
            print("\n⏳ Processing payment...")
            transaction_id = f"DC{random.randint(100000, 999999)}"
            print(f"✅ Payment successful!")
            print(f"Transaction ID: {transaction_id}")
            print(f"Amount charged: USD ${amount}")
            
            self.transactions.append({
                "method": "Debit Card",
                "amount": amount,
                "transaction_id": transaction_id,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "status": "Success"
            })
            
            return True
        
        except Exception as e:
            print(f"❌ Payment failed: {str(e)}")
            return False
    
    def process_mobile_money(self, amount):
        """Process mobile money payment (EcoCash)"""
        print("\n--- Mobile Money Payment (EcoCash) ---")
        
        try:
            phone = input("Enter mobile number (e.g., 0771234567 or +263771234567): ").strip()
            
            if not self.validate_mobile_money(phone):
                print("❌ Invalid mobile number format!")
                return False
            
            # Simulate payment processing
            print("\n⏳ Processing payment...")
            transaction_id = f"MM{random.randint(100000, 999999)}"
            print(f"✅ Payment successful!")
            print(f"Transaction ID: {transaction_id}")
            print(f"Amount charged: USD ${amount}")
            print(f"Confirmation sent to {phone}")
            
            self.transactions.append({
                "method": "Mobile Money",
                "amount": amount,
                "transaction_id": transaction_id,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "status": "Success"
            })
            
            return True
        
        except Exception as e:
            print(f"❌ Payment failed: {str(e)}")
            return False
    
    def process_paypal(self, amount):
        """Process PayPal payment"""
        print("\n--- PayPal Payment ---")
        
        try:
            email = input("Enter PayPal email: ").strip()
            
            if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                print("❌ Invalid email address!")
                return False
            
            # Simulate payment processing
            print("\n⏳ Processing payment...")
            transaction_id = f"PP{random.randint(100000, 999999)}"
            print(f"✅ Payment successful!")
            print(f"Transaction ID: {transaction_id}")
            print(f"Amount charged: USD ${amount}")
            print(f"Confirmation sent to {email}")
            
            self.transactions.append({
                "method": "PayPal",
                "amount": amount,
                "transaction_id": transaction_id,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "status": "Success"
            })
            
            return True
        
        except Exception as e:
            print(f"❌ Payment failed: {str(e)}")
            return False
    
    def process_cash_on_boarding(self, amount):
        """Process cash on boarding"""
        print("\n--- Cash on Boarding ---")
        print(f"✅ Payment arranged!")
        print(f"Amount to pay on boarding: USD ${amount}")
        print("Please keep your ticket for reference.")
        
        transaction_id = f"CASH{random.randint(100000, 999999)}"
        
        self.transactions.append({
            "method": "Cash on Boarding",
            "amount": amount,
            "transaction_id": transaction_id,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "Pending"
        })
        
        return True


class BusTicketingApp:
    def __init__(self):
        self.routes = {
            1: {"route": "Harare to Mutare", "price": 15},
            2: {"route": "Harare to Bulawayo", "price": 25},
            3: {"route": "Mutare to Masvingo", "price": 20},
            4: {"route": "Bulawayo to Victoria Falls", "price": 30}
        }
        self.bookings = []
        self.payment_processor = PaymentProcessor()

    def display_routes(self):
        print("\n========== AVAILABLE BUS ROUTES ==========")
        for key, value in self.routes.items():
            print(f"{key}. {value['route']} - USD ${value['price']}")

    def generate_ticket_number(self):
        return f"BT{random.randint(1000, 9999)}"

    def book_ticket(self):
        print("\n========== BOOK A TICKET ==========")
        name = input("Enter passenger name: ")

        self.display_routes()

        try:
            choice = int(input("Choose route number: "))

            if choice not in self.routes:
                print("Invalid route selected!")
                return

            seats = int(input("Enter number of seats: "))
            
            if seats <= 0:
                print("Invalid number of seats!")
                return

            route = self.routes[choice]
            total_cost = route['price'] * seats
            ticket_number = self.generate_ticket_number()
            booking_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Display payment options
            self.payment_processor.display_payment_methods()
            
            try:
                payment_choice = int(input("Choose payment method: "))
                
                if payment_choice not in self.payment_processor.payment_methods:
                    print("Invalid payment method!")
                    return
                
                # Process payment
                if not self.payment_processor.process_payment(total_cost, payment_choice):
                    print("❌ Booking cancelled due to payment failure.")
                    return
                
                # Payment successful, create booking
                booking = {
                    "ticket_number": ticket_number,
                    "name": name,
                    "route": route['route'],
                    "seats": seats,
                    "total_cost": total_cost,
                    "payment_method": self.payment_processor.payment_methods[payment_choice],
                    "date": booking_date,
                    "status": "Confirmed"
                }

                self.bookings.append(booking)

                print("\n========== TICKET CONFIRMATION ==========")
                print(f"Ticket Number : {ticket_number}")
                print(f"Passenger Name: {name}")
                print(f"Route         : {route['route']}")
                print(f"Seats Booked  : {seats}")
                print(f"Total Cost    : USD ${total_cost}")
                print(f"Payment Method: {booking['payment_method']}")
                print(f"Booking Date  : {booking_date}")
                print(f"Status        : {booking['status']}")
                print("=========================================")
            
            except ValueError:
                print("Invalid input! Please enter a number.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    def view_bookings(self):
        print("\n========== ALL BOOKINGS ==========")

        if not self.bookings:
            print("No bookings available.")
            return

        for booking in self.bookings:
            print(f"\nTicket Number : {booking['ticket_number']}")
            print(f"Passenger Name: {booking['name']}")
            print(f"Route         : {booking['route']}")
            print(f"Seats Booked  : {booking['seats']}")
            print(f"Total Cost    : USD ${booking['total_cost']}")
            print(f"Payment Method: {booking['payment_method']}")
            print(f"Booking Date  : {booking['date']}")
            print(f"Status        : {booking['status']}")
            print("-" * 40)

    def view_transactions(self):
        print("\n========== PAYMENT TRANSACTIONS ==========")
        
        if not self.payment_processor.transactions:
            print("No transactions available.")
            return
        
        for transaction in self.payment_processor.transactions:
            print(f"\nMethod         : {transaction['method']}")
            print(f"Amount         : USD ${transaction['amount']}")
            print(f"Transaction ID : {transaction['transaction_id']}")
            print(f"Timestamp      : {transaction['timestamp']}")
            print(f"Status         : {transaction['status']}")
            print("-" * 40)

    def cancel_booking(self):
        print("\n========== CANCEL BOOKING ==========")
        ticket_number = input("Enter ticket number: ")

        for booking in self.bookings:
            if booking['ticket_number'] == ticket_number:
                self.bookings.remove(booking)
                print("✅ Booking cancelled successfully.")
                print("Note: Refund policy applies based on payment method.")
                return

        print("❌ Ticket number not found.")

    def menu(self):
        while True:
            print("\n========== BUS TICKETING SYSTEM ==========")
            print("1. View Routes")
            print("2. Book Ticket")
            print("3. View Bookings")
            print("4. View Payment Transactions")
            print("5. Cancel Booking")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.display_routes()

            elif choice == '2':
                self.book_ticket()

            elif choice == '3':
                self.view_bookings()

            elif choice == '4':
                self.view_transactions()

            elif choice == '5':
                self.cancel_booking()

            elif choice == '6':
                print("Thank you for using the Bus Ticketing System.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = BusTicketingApp()
    app.menu()
