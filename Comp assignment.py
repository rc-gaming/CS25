# Hotel Management System for "Sunrise Grand Hotel"

# Storing room details using a dictionary
hotel_rooms = {
    101: {"type": "Deluxe", "price": 2000, "status": "Available", "guest": None},
    102: {"type": "Deluxe", "price": 2000, "status": "Available", "guest": None},
    201: {"type": "Super Deluxe", "price": 3500, "status": "Available", "guest": None},
    202: {"type": "Super Deluxe", "price": 3500, "status": "Available", "guest": None},
    301: {"type": "Suite", "price": 5000, "status": "Available", "guest": None},
    302: {"type": "Suite", "price": 5000, "status": "Available", "guest": None},
    401: {"type": "Presidential Suite", "price": 10000, "status": "Available", "guest": None},
    402: {"type": "Presidential Suite", "price": 10000, "status": "Available", "guest": None}
}

# Function to display all available rooms
def show_available_rooms():
    print("\n----- Available Rooms -----")
    for room, details in hotel_rooms.items():
        if details["status"] == "Available":
            print(f"Room {room} - {details['type']} - Rs {details['price']} per Day")
    print("----------------------------")

# Function to book a room
def book_room():
    print("\n----- Room Booking -----")
    room_no = int(input("Enter Room Number to Book: "))

    if room_no not in hotel_rooms:
        print("Invalid Room Number!")
        return

    if hotel_rooms[room_no]["status"] == "Booked":
        print("Room already booked! Choose another room.")
        return
    
    for room, details in hotel_rooms.items():
        if room == room_no:
            print(f"Room {room} - {details['type']} - Rs {details['price']} per Day")
    print("----------------------------")

    name = input("Enter Guest Name: ")

    try:
        contact = input("Enter Contact Number: ")
        if len(contact) != 10 :
            raise ValueError
    except ValueError :
        print("Invalid Contact Number!")
        return
    
    days = int(input("Enter Number of Days of Stay: "))

    hotel_rooms[room_no]["guest"] = {
        "name": name,
        "contact": contact,
        "days": days
    }
    hotel_rooms[room_no]["status"] = "Booked"

    print("Room booked successfully!")

# Function to cancel booking
def cancel_booking():
    print("\n----- Cancel Booking -----")
    room_no = int(input("Enter Room Number to Cancel: "))

    if room_no not in hotel_rooms:
        print("Invalid Room Number!")
        return

    if hotel_rooms[room_no]["status"] == "Available":
        print("This room is not booked!")
        return

    hotel_rooms[room_no]["status"] = "Available"
    hotel_rooms[room_no]["guest"] = None

    print("Booking cancelled successfully!")

# Function to search by room type
def search_by_type():
    print("\n----- Search Rooms by Type -----")
    room_type = input("Enter Room Type (Deluxe/Super Deluxe/Suite/Presidential Suite): ")

    print("\nRooms Matching Type:")
    found = False
    for room, details in hotel_rooms.items():
        if details["type"].lower() == room_type.lower():
            print(f"Room {room} - Rs {details['price']} - {details['status']}")
            found = True

    if not found:
        print("No rooms found for this type.")

# Function to view guest details
def view_guest_details():
    print("\n----- Guest Details -----")
    room_no = int(input("Enter Room Number: "))

    if room_no not in hotel_rooms:
        print("Invalid Room Number!")
        return

    if hotel_rooms[room_no]["status"] == "Available":
        print("Room is not booked!")
        return

    guest = hotel_rooms[room_no]["guest"]
    print("\nGuest Name:", guest["name"])
    print("Contact Number:", guest["contact"])
    print("Days of Stay:", guest["days"])

# Main menu
while True:
    print("\n===== Sunrise Grand Hotel Management System =====")
    print("1. Show Available Rooms")
    print("2. Book a Room")
    print("3. Cancel Booking")
    print("4. Search Rooms by Type")
    print("5. View Guest Details")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        show_available_rooms()
    elif choice == 2:
        book_room()
    elif choice == 3:
        cancel_booking()
    elif choice == 4:
        search_by_type()
    elif choice == 5:
        view_guest_details()
    elif choice == 6:
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid Choice! Try again.")
