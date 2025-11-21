class Room:
    def __init__(self, room_id, room_type, description, rate_per_night, is_available=True):
        """
        Initialize a room object.
        :param room_id: Unique ID of the room.
        :param room_type: Type of room (e.g., "Single", "Double", "Suite").
        :param description: Description of the room (e.g., "Beach View", "King Bed").
        :param rate_per_night: Price per night.
        :param is_available: Availability status (default True).
        """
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
        """
        Initialize a Guest.
        :param name: Name of the Guest.
        :param email: Email of the Guest (used as unique identifier).
        """
        self.name = name
        self.email = email
        self.booked_room = None      # Reference to a room if one is booked
        self.stay_duration = 0       # Duration of the stay (in nights)

    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"


class Hotel:
    def __init__(self):
        """
        Initialize the Hotel with sample rooms, an empty Guest list,
        and total earnings set to zero.
        """
        self.rooms = []
        self.guests = {}  # Dictionary keyed by email
        self.total_earnings = 0.0
        self.populate_sample_rooms()

    def populate_sample_rooms(self):
        """Populate the service with some sample rooms."""
        self.rooms.append(Room(room_id=1, room_type="Single", description="City View", rate_per_night=80))
        self.rooms.append(Room(room_id=2, room_type="Double", description="Beach View", rate_per_night=200))
        self.rooms.append(Room(room_id=3, room_type="Suite", description="Garden View, King Bed", rate_per_night=120))
        self.rooms.append(Room(room_id=4, room_type="Suite", description="Mountain View, King Bed", rate_per_night=190))

    def display_available_rooms(self):
        """Print all rooms that are available for booking."""
        print("\nAvailable Rooms:")
        found = False
        for room in self.rooms:
            if room.is_available:
                print(room)
                found = True
        if not found:
            print("No rooms are available at the moment.")

    def add_room(self):
        """Admin function to add a new room to the Hotel."""
        try:
            room_id = int(input("Enter new room ID: "))
            room_type = input("Enter room type (Single/Double/Suite): ").capitalize()
            description = input("Enter room description: ")
            rate = float(input("Enter rate per night: "))
            new_room = Room(room_id, room_type, description, rate)
            self.rooms.append(new_room)
            print("Room added successfully!")
        except Exception as e:
            print("Error adding room:", e)

    def remove_room(self):
        """Admin function to remove a room from the hotel."""
        try:
            room_id = int(input("Enter room ID to remove: "))
            for room in self.rooms:
                if room.room_id == room_id:
                    self.rooms.remove(room)
                    print("Room removed successfully!")
                    return
            print("Room ID not found.")
        except Exception as e:
            print("Error removing room:", e)

    def rent_room(self, guest):
        """Allow a Guest to book a room."""
        # Optional: prevent double booking
        if guest.booked_room is not None:
            print(f"You already have a room booked: {guest.booked_room}")
            return

        self.display_available_rooms()
        try:
            room_id = int(input("Enter the ID of the room you want to book: "))
            room = None
            for r in self.rooms:
                if r.room_id == room_id:
                    room = r
                    break
            if not room:
                print("Room not found.")
                return
            if not room.is_available:
                print("Sorry, this room is not available.")
                return

            nights = float(input("Enter number of nights: "))
            cost = nights * room.rate_per_night
            confirm = input(f"The total cost is ${cost:.2f}. Confirm booking? (y/n): ").lower()
            if confirm == 'y':
                room.is_available = False
                guest.booked_room = room
                guest.stay_duration = nights
                self.total_earnings += cost
                print("Room booked successfully!")
            else:
                print("Booking cancelled.")
        except Exception as e:
            print("Error during booking:", e)

    def checkout_room(self, guest):
        """Allow a Guest to checkout."""
        if guest.booked_room is None:
            print("You have not booked any room.")
            return
        print(f"Checking out from room: {guest.booked_room}")
        guest.booked_room.is_available = True
        guest.booked_room = None
        guest.stay_duration = 0
        print("Checkout successful! Thank you for your stay with us.")

    def admin_menu(self):
        """Admin menu for managing rooms and viewing earnings."""
        while True:
            print("\n--- Admin Menu ---")
            print("1. Add room")
            print("2. Remove room")
            print("3. View Total Earnings")
            print("4. Back to Main Menu")
            choice = input("Enter your choice: ")
            if choice == '1':
                self.add_room()
            elif choice == '2':
                self.remove_room()
            elif choice == '3':
                print(f"Total earnings: ${self.total_earnings:.2f}")
            elif choice == '4':
                break
            else:
                print("Invalid choice, try again.")


def main():
    hotel = Hotel()
    print("Welcome to the Hotel Room Booking Service!")
    while True:
        print("\n--- Main Menu ---")
        print("1. Guest")
        print("2. Admin")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            # Guest section
            email = input("Enter your email: ")
            if email in hotel.guests:
                guest_obj = hotel.guests[email]
                print(f"Welcome back, {guest_obj.name}!")
            else:
                name = input("Enter your name: ")
                guest_obj = Guest(name, email)
                hotel.guests[email] = guest_obj
                print("Guest registered successfully!")

            while True:
                print("\n--- Guest Menu ---")
                print("1. View Available rooms")
                print("2. Rent a room")
                print("3. Checkout")
                print("4. Logout")
                cust_choice = input("Enter your choice: ")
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
                    print("Invalid choice, try again.")
        elif choice == '2':
            # Admin section
            admin_pass = input("Enter admin password: ")
            # For demonstration, the admin password is "admin123"
            if admin_pass == "admin123":
                hotel.admin_menu()
            else:
                print("Incorrect password.")
        elif choice == '3':
            print("Thank you for using our service. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
