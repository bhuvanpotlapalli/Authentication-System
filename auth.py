from users import User, Admin

class Auth:
    def __init__(self):
        self.users = {}
    def register(self, username, password, is_admin=False):
        if username in self.users:
            return "User already exists"
        if is_admin:
            user = Admin(username)
        else:
            user = User(username)
        user.set_password(password)
        self.users[username] = user
        return "User registered."
    def login(self, username, password):
        if username not in self.users:
            return None
        user = self.users[username]
        if user.locked:
            print("Account locked. Contact admin.")
            return None
        result = user.login(password)
        print(result)
        if result == "Logged in successfully.":
            return user
        return None
    def get_perms(self, username):
        if username not in self.users:
            return None
        return self.users[username].permissions


