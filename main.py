from password_manager import PasswordManager

manager = PasswordManager()

def display_menu():
    print("="*20)
    print("PASSWORD MANAGER")
    print("="*20)
    print()
    print("1.Add Password")
    print("2.View All Passwords")
    print("3.Search Password")
    print("4.Update Password")
    print("5.Delete Password")
    print("6.Exit")
    print()
    while True:
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 1 <= choice <= 6:
            break
        else:
            print("Invalid input.")

    return choice

while True:
    choice = display_menu()
    if choice == 1:
        manager.add_password()
    elif choice == 2:
        manager.view_passwords()
    elif choice == 3:
        manager.search_passwords()
    elif choice == 4:
        manager.update_password()
    elif choice == 5:
        manager.delete_password()
    elif choice == 6:
        print("Exited Password Manager successfully!")
        break