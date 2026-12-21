import json

class PasswordManager:

    def __init__(self):
        self.credentials = []
        self.filename = "passwords.json"
        self.load_passwords()

    def add_password(self):
        while True:
            website = input("Enter the name of website: ").strip()
            if not website:
                print("Please enter valid input.")
            else:
                break
        while True:
            username = input("Enter the username: ").strip()
            if not username:
                print("Please enter valid input.")
            else:
                break
        while True:
            password = input("Enter the password: ")
            if not password.strip():
                print("Please enter valid input.")
            else:
                break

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

        except json.JSONDecodeError:
            print("Error: Password file is corrupted.")
            self.credentials = []

    def search_passwords(self):
        while True:
            website_name = input("Enter the name of website: ").strip()
            if not website_name:
                print("Please enter valid input.")
            else:
                break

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


    def update_password(self):
        while True:
            website_name = input("Enter the name of website: ").strip()
            if not website_name:
                print("Please enter valid input.")
            else:
                break

        while True:
            user_name = input("Enter the username: ").strip()
            if not user_name:
                print("Please enter valid input.")
            else:
                break

        found = False
        for data in self.credentials:
            if data["website"].lower() == website_name.lower() and data["username"].lower() == user_name.lower():
                found = True
                while True:
                    new_password = input("Enter the password: ")
                    if not new_password.strip():
                        print("Please enter valid input.")
                    else:
                        break

                while True:
                    new_username = input("Enter the username: ").strip()
                    if not new_username:
                        print("Please enter valid input.")
                    else:
                        break

                data["password"] = new_password
                data["username"] = new_username
                self.save_passwords()
                print("Password updated successfully!")

                break

        if not found:
            print("No match found.")


    def delete_password(self):
        while True:
            website_name = input("Enter the name of website: ").strip()
            if not website_name:
                print("Please enter valid input.")
            else:
                break
                
        while True:
            user_name = input("Enter the username: ").strip()
            if not user_name:
                print("Please enter valid input.")
            else:
                break

        found = False
        for data in self.credentials:
            if data["website"].lower() == website_name.lower() and data["username"].lower() == user_name.lower():
                found = True
                self.credentials.remove(data)
                self.save_passwords()
                print("Password deleted successfully!")
                break
        if not found:
            print("No match found.")