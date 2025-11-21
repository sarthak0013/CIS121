class Room:
    def __init__(self, room_id, room_type, description, rate_per_night, is_available=True):
        self.room_id = room_id
        self.room_type = room_type
        self.description = description
        self.rate_per_night = rate_per_night
        self.is_available = is_available

    def __str__(self):
        avail = "Yes" if self.is_available else "No"
        return (f"ID: {self.room_id} | Type: {self.room_type} | "
                f"Description: {self.description} | Rate: ${self.rate_per_night:.2f}/night | Available: {avail}")


class Guest:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.booked_room = None
        self.stay_duration = 0

    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"


class Hotel:
    def __init__(self):
        self.rooms = []
        self.guests = {}
        self.total_earnings = 0.0
        self.populate_sample_rooms()

    def populate_sample_rooms(self):
        self.rooms.append(Room(1, "Single", "City View", 80))
        self.rooms.append(Room(2, "Double", "Beach View", 200))
        self.rooms.append(Room(3, "Suite", "Garden View, King Bed", 120))
        self.rooms.append(Room(4, "Suite", "Mountain View, King Bed", 190))

    def display_available_rooms(self):
        print("\nAvailable Rooms:")
        found = False
        for room in self.rooms:
            if room.is_available:
                print(room)
                found = True
        if not found:
            print("No rooms available.")

    def add_room(self):
        room_id = int(input("Enter new room ID: "))
        room_type = input("Enter room type (Single/Double/Suite): ").capitalize()
        description = input("Enter room description: ")
        rate = float(input("Enter rate per night: "))
        new_room = Room(room_id, room_type, description, rate)
        self.rooms.append(new_room)
        print("Room added successfully!")

    def remove_room(self):
        room_id = int(input("Enter room ID to remove: "))
        for room in self.rooms:
            if room.room_id == room_id:
                self.rooms.remove(room)
                print("Room removed successfully!")
                return
        print("Room ID not found.")

    def rent_room(self, guest):
        if guest.booked_room is not None:
            print(f"You already have a booked room: {guest.booked_room}")
            return

        self.display_available_rooms()
        room_id = int(input("Enter room ID to book: "))

        room = None
        for r in self.rooms:
            if r.room_id == room_id:
                room = r
                break

        if room is None:
            print("Room not found.")
            return

        if not room.is_available:
            print("This room is not available.")
            return

        nights = float(input("Enter number of nights: "))
        cost = nights * room.rate_per_night
        confirm = input(f"Total cost is ${cost:.2f}. Confirm? (y/n): ").lower()

        if confirm == 'y':
            room.is_available = False
            guest.booked_room = room
            guest.stay_duration = nights
            self.total_earnings += cost
            print("Room booked successfully!")
        else:
            print("Booking cancelled.")

    def checkout_room(self, guest):
        if guest.booked_room is None:
            print("You do not have any booked room.")
            return
        print(f"Checking out from: {guest.booked_room}")
        guest.booked_room.is_available = True
        guest.booked_room = None
        guest.stay_duration = 0
        print("Checkout successful!")

    def admin_menu(self):
        while True:
            print("\n--- Admin Menu ---")
            print("1. Add room")
            print("2. Remove room")
            print("3. View total earnings")
            print("4. Back to main menu")
            choice = input("Enter choice: ")

            if choice == '1':
                self.add_room()
            elif choice == '2':
                self.remove_room()
            elif choice == '3':
                print(f"Total earnings: ${self.total_earnings:.2f}")
            elif choice == '4':
                break
            else:
                print("Invalid choice.")


def main():
    hotel = Hotel()
    print("Welcome to the Hotel Room Booking Service!")

    while True:
        print("\n--- Main Menu ---")
        print("1. Guest")
        print("2. Admin")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            email = input("Enter email: ")
            if email in hotel.guests:
                guest_obj = hotel.guests[email]
                print(f"Welcome back, {guest_obj.name}!")
            else:
                name = input("Enter your name: ")
                guest_obj = Guest(name, email)
                hotel.guests[email] = guest_obj
                print("Guest registered!")

            while True:
                print("\n--- Guest Menu ---")
                print("1. View available rooms")
                print("2. Rent a room")
                print("3. Checkout")
                print("4. Logout")
                cust_choice = input("Enter choice: ")

                if cust_choice == '1':
                    hotel.display_available_rooms()
                elif cust_choice == '2':
                    hotel.rent_room(guest_obj)
                elif cust_choice == '3':
                    hotel.checkout_room(guest_obj)
                elif cust_choice == '4':
                    print("Logging out...")
                    break
                else:
                    print("Invalid choice.")

        elif choice == '2':
            admin_pass = input("Enter admin password: ")
            if admin_pass == "admin123":
                hotel.admin_menu()
            else:
                print("Incorrect password.")

        elif choice == '3':
            print("Thank you for using our system. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
