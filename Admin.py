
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
            print("Add Movie")

        elif choice == "2":
            print("Update Movie")

        elif choice == "3":
            print("Delete Movie")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")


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


def view_ticket_bookings():
    print("\n================================")
    print("      TICKET BOOKING RECORDS")
    print("================================")
    print("Displaying Ticket Booking Records...")


def view_payment_records():
    print("\n================================")
    print("        PAYMENT RECORDS")
    print("================================")
    print("Displaying Payment Records...")


def cinema_report():
    print("\n================================")
    print("          CINEMA REPORT")
    print("================================")
    print("Generating Cinema Report...")


def admin_menu():

    while True:

        print("\n================================")
        print("       MOVIEMAX CINEMA")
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
