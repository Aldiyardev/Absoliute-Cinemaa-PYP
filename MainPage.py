""" 
https://stackoverflow.com/questions/40640956/python-with-open-except-filenotfounderror 



"""


"""                                      REFERENCES ↑↑↑↑↑↑↑↑↑                                 """


import getpass

def ReadUsersDB():
    users = {}
    try:
        with open("Data/users.txt", "r") as UsersFile:
            for line in UsersFile:
                username, password = line.strip().split(",", 1)
                users[username] = password.strip()
    except FileNotFoundError:
        pass
    return users

USERS = ReadUsersDB()


def login():
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ", echo_char="*")

    if username in USERS and USERS[username] == password:
        print(f"Welcome, {username}!")
        return True
    
    print("Invalid username or password.")
    return False   

print(login())


def Main_Menu_La():
    
    return