import random
from datetime import datetime

class BusTicketingApp:
    def __init__(self):
        self.routes = {
            1: {"route": "Harare to Mutare", "price": 15},
            2: {"route": "Harare to Bulawayo", "price": 25},
            3: {"route": "Mutare to Masvingo", "price": 20},
            4: {"route": "Bulawayo to Victoria Falls", "price": 30}
        }
        self.bookings = []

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

            route = self.routes[choice]
            total_cost = route['price'] * seats
            ticket_number = self.generate_ticket_number()
            booking_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            booking = {
                "ticket_number": ticket_number,
                "name": name,
                "route": route['route'],
                "seats": seats,
                "total_cost": total_cost,
                "date": booking_date
            }

            self.bookings.append(booking)

            print("\n========== TICKET CONFIRMATION ==========")
            print(f"Ticket Number : {ticket_number}")
            print(f"Passenger Name: {name}")
            print(f"Route         : {route['route']}")
            print(f"Seats Booked  : {seats}")
            print(f"Total Cost    : USD ${total_cost}")
            print(f"Booking Date  : {booking_date}")
            print("=========================================")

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
            print(f"Booking Date  : {booking['date']}")

    def cancel_booking(self):
        print("\n========== CANCEL BOOKING ==========")
        ticket_number = input("Enter ticket number: ")

        for booking in self.bookings:
            if booking['ticket_number'] == ticket_number:
                self.bookings.remove(booking)
                print("Booking cancelled successfully.")
                return

        print("Ticket number not found.")

    def menu(self):
        while True:
            print("\n========== BUS TICKETING SYSTEM ==========")
            print("1. View Routes")
            print("2. Book Ticket")
            print("3. View Bookings")
            print("4. Cancel Booking")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.display_routes()

            elif choice == '2':
                self.book_ticket()

            elif choice == '3':
                self.view_bookings()

            elif choice == '4':
                self.cancel_booking()

            elif choice == '5':
                print("Thank you for using the Bus Ticketing System.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = BusTicketingApp()
    app.menu()
