from auth import Auth

def can(user, action):
    return action in user.permissions

def show_menu(user):
    print("\n--- MENU ---")

    if can(user, "read"):
        print("1. Read file")
    if can(user, "write"):
        print("2. Write file")
    if can(user, "delete"):
        print("3. Delete file")
    if can(user, "view_logs"):
        print("4. View security logs (admin only)")

    print("0. Logout")

def main():
    auth = Auth()
    while True:
        print("\n--- AUTH SYSTEM ---")
        choice = input("1 = Register | 2 = Login | 0 = Exit: ")

        if choice == "1":
            username = input("New username: ")
            password = input("New password: ")
            is_admin = input("Admin? (y/n): ").lower() == "y"
            result = auth.register(username, password, is_admin)
            print(result)

        elif choice == "2":
            username = input("Username: ")
            if username not in auth.users:
                print("User does not exist.")
                continue

            user_obj = auth.users[username]

            while not user_obj.locked:
                password = input("Password: ")
                result = user_obj.login(password)
                print(result)
                if result == "Logged in successfully.":
                    user = user_obj
                    break
                elif "locked" in result:
                    user = None
                    break
            else:
                user = None

            if user:
                print(f"Welcome, {user.username}!")
                while True:
                    show_menu(user)
                    action = input("Choose: ")
                    if action == "0":
                        print("Logging out...")
                        break
                    elif action == "1" and can(user, "read"):
                        print("[READ] You read a file.")
                    elif action == "2" and can(user, "write"):
                        print("[WRITE] You wrote to a file.")
                    elif action == "3" and can(user, "delete"):
                        print("[DELETE] You deleted a file.")
                    elif action == "4" and can(user, "view_logs"):
                        print("[LOGS] Displaying admin logs...")
                    else:
                        print("Permission denied.")
            else:
                print("Login failed.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
