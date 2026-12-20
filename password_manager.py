import json

class PasswordManager:

    def __init__(self):
        self.credentials = []
        self.filename = "passwords.json"
        self.load_passwords()

    def add_password(self):
        website = input("Enter the name of website: ")
        username = input("Enter the username: ")
        password = input("Enter the password: ")

        user_data = {
            "website" : website,
            "username" : username,
            "password" : password
        }

        self.credentials.append(user_data)

        self.save_passwords()

        print("Password added successfully!")

    def view_passwords(self):
        if len(self.credentials) == 0:
            print("No passwords available to display.")
        else:
            print("="*8 + " SAVED PASSWORD " + "="*8)
            print()
            for data in self.credentials:
                print("Website: ", data["website"])
                print("Username: ", data["username"])
                print("Password: ", data["password"])

    def save_passwords(self):
        with open(self.filename , "w") as file:
            json.dump(self.credentials, file, indent=4)

    def load_passwords(self):
        try:
            with open(self.filename, "r") as file:
                self.credentials = json.load(file)

        except FileNotFoundError:
            self.credentials = []

    def search_passwords(self):
        website_name = input("Enter the website name: ")
        found = False
        for data in self.credentials:
            if data["website"].lower() == website_name.lower():
                found = True
                print("="*8 + " SEARCH RESULTS " + "="*8)
                print("Website: ", data["website"])
                print("Username: ", data["username"])
                print("Password: ", data["password"])
        if not found:    
            print("No match found.")


