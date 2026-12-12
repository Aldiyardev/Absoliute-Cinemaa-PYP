""" 
https://stackoverflow.com/questions/40640956/python-with-open-except-filenotfounderror 



"""


"""                                      REFERENCES ↑↑↑↑↑↑↑↑↑                                 """


import os
from Admin import admin_menu
""" 
from Ticketing import Ticket_menu
from Staff import staff_menu
from finance import finannce_menu
"""
from getpass import getpass 

def ReadUsersDB():
    USERS = {}
    try:
        with open("Data/users.txt", "r") as UsersFile:
            for line in UsersFile:
                username, password, role = [part.strip() for part in line.strip().split(",")]
                USERS[username] = {"password": password, "role": role}
    except FileNotFoundError:
        print("ERROR: Data/users.txt not found. Running from:", os.getcwd())
    return USERS




""" 
print("Running from:", os.getcwd())
print("File exists:", os.path.exists("Data/users.txt"))
print("Loaded:", repr(USERS))
 """

MENUS = {
    "admin": admin_menu,
    # more to come
}
def login():
    USERS = ReadUsersDB()
    username = input("Username: ").strip()
    password = getpass("Password: ", echo_char="*")

    if username in USERS and USERS[username]["password"] == password:
        print(f"Welcome, {username}!")
        return USERS[username]["role"]
            
    print("Invalid username or password.")
    return False   

def banner(text):
    print("\n================================")
    print(f"{text:^32}")          # centres the text in 32 characters
    print("================================")


def Main_Menu_La():
    banner("MOVIEMAX CINEMA")
    while input("\n1. Login\n2. Exit\nChoose one: ").strip() == "1":
        for attempt in range(3):
            role = login()
            if role:
                if role in MENUS:
                    MENUS[role]()
                else:
                    print(f"The '{role}' menu isn't built yet.")
                break
        else:
            print("Too many failed attempts.")
    print("Goodbye!")


if __name__ == "__main__":
    Main_Menu_La()
