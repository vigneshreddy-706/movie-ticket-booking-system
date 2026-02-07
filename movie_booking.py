class Movie:
    def __init__(self, name, total_seats):
        self.name = name
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seats(self, count):
        if self.available_seats() >= count:
            self.booked_seats += count
            return True
        return False
class BookingSystem:
    def __init__(self):
        self.movies = [
            Movie("saalar", 50),
            Movie("rajasaab", 40),
            Movie("kalki, 60)
        ]
        self.bookings_file = "bookings.txt"
    def display_movies(self):
        print("\nAvailable Movies:")
        for i, movie in enumerate(self.movies, start=1):
            print(f"{i}. {movie.name} - Seats Available: {movie.available_seats()}")
    def book_ticket(self):
        try:
            name = input("Enter your name: ")
            self.display_movies()

            choice = int(input("Select movie number: ")) - 1
            seats = int(input("Number of seats: "))

            movie = self.movies[choice]

            if movie.book_seats(seats):
                self.save_booking(name, movie.name, seats)
                print("✅ Ticket booked successfully!")
            else:
                print("❌ Not enough seats available!")

        except (ValueError, IndexError):
            print("❌ Invalid input! Try again.")
    def save_booking(self, name, movie, seats):
        with open(self.bookings_file, "a") as file:
            file.write(f"{name},{movie},{seats}\n")
    def view_bookings(self):
        try:
            with open(self.bookings_file, "r") as file:
                print("\nPrevious Bookings:")
                for line in file:
                    name, movie, seats = line.strip().split(",")
                    print(f"Name: {name}, Movie: {movie}, Seats: {seats}")
        except FileNotFoundError:
            print("No bookings found!")
system = BookingSystem()

while True:
    print("\n===== Movie Ticket Booking System =====")
    print("1. View Movies")
    print("2. Book Ticket")
    print("3. View Bookings")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.display_movies()
    elif choice == "2":
        system.book_ticket()
    elif choice == "3":
        system.view_bookings()
    elif choice == "4":
        print("Thank you! Visit again 🎬")
        break
    else:
        print("Invalid option. Try again.")
