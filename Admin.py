#function to manage movies
def manage_movies():
    while True:
        print("\n================================")
        print("          MANAGE MOVIES")
        print("================================")
        print("Movie Management Menu")
        print("1. Add Movie")
        print("2. Update Movie")
        print("3. Delete Movie")
        print("0. Back to Admin Menu")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_movie()

        elif choice == "2":
            update_movie()

        elif choice == "3":
            delete_movie()

        elif choice == "0":
            print("Returning to Admin Menu...")
            return

        else:
            print("Invalid choice. Please try again.")

#function to add a movie
def add_movie():
    print("\n================================")
    print("          ADD MOVIE")
    print("================================")
    title = input("Enter movie title: ").strip()
    genre = input("Enter movie genre: ").strip()
    #duration = int(input("Duration (minutes): "))
    #to make sure duration is a valid integer.
    while True:
        try:
            duration = int(input("Enter movie duration (in minutes): "))
            if duration <= 0:
                print("Duration must be greater than 0. Please try again.")
            else:
                break

        except ValueError:
            print("Please enter a valid number for duration.")
    
    rating = input("Enter movie rating: ").strip()
    language = input("Enter movie language: ").strip()

    if not title or not genre or not rating or not language:
        print("All movie details are required. Movie failed to be added.")
        return

    print(f"Movie '{title}' added successfully!")

#attempt to generate a unique movie ID based on existing records
    movie_id = "M001"

    try:
        with open("Data/Movies.txt", "r") as file:
            movie_records = file.readlines()

        highest_id = 0

        for line in movie_records:
            details = line.strip().split("|")

            if details[0].startswith("M"):
                number = int(details[0][1:])
                highest_id = max(highest_id, number)
#add to the existing numbers of movie id
        movie_id = f"M{highest_id + 1:03d}"

    except FileNotFoundError:
        pass

    # Save movie into Movies.txt
    with open("Data/Movies.txt", "a") as file:
        file.write(
            f"{movie_id}|{title}|{genre}|{duration}|{rating}|{language}\n"
        )

    print("\nMovie added successfully!")
    print("Movie ID:", movie_id)

#function to manage cinema halls
def manage_cinema_halls():
    while True:
        print("\n================================")
        print("      MANAGE CINEMA HALLS")
        print("================================")
        print("Cinema Hall Management Menu")
        print("1. Add Cinema Hall")
        print("2. Update Cinema Hall")
        print("3. Delete Cinema Hall")
        print("0. Back to Admin Menu")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Add Cinema Hall")

        elif choice == "2":
            print("Update Cinema Hall")

        elif choice == "3":
            print("Delete Cinema Hall")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")


#function to manage showtimes
def manage_showtimes():
    while True:
        print("\n================================")
        print("        MANAGE SHOWTIMES")
        print("================================")
        print("Showtime Management Menu")
        print("1. Add Showtime")
        print("2. Update Showtime")
        print("3. Delete Showtime")
        print("0. Back to Admin Menu")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Add Showtime")

        elif choice == "2":
            print("Update Showtime")

        elif choice == "3":
            print("Delete Showtime")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")


#function to view ticket bookings 
def view_ticket_bookings():
    print("\n================================")
    print("      TICKET BOOKING RECORDS")
    print("================================")
    print("Displaying Ticket Booking Records...")


#function to view payment records
def view_payment_records():
    print("\n================================")
    print("        PAYMENT RECORDS")
    print("================================")
    print("Displaying Payment Records...")


#function to generate/view cinema report
def cinema_report():
    print("\n================================")
    print("          CINEMA REPORT")
    print("================================")
    print("Generating Cinema Report...")

#main admin menu function
def admin_menu():

    while True:

        print("\n================================")
        print("       ABSOLUTE CINEMA")
        print("     CINEMA ADMINISTRATOR")
        print("================================")

        print("1. Manage Movies")
        print("2. Manage Cinema Halls")
        print("3. Manage Showtimes")
        print("4. View Ticket Bookings")
        print("5. View Payment Records")
        print("6. Cinema Report")
        print("0. Logout")

        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            manage_movies()

        elif choice == "2":
            manage_cinema_halls()

        elif choice == "3":
            manage_showtimes()

        elif choice == "4":
            view_ticket_bookings()

        elif choice == "5":
            view_payment_records()

        elif choice == "6":
            cinema_report()

        elif choice == "0":
            print("Logging out...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    admin_menu()
