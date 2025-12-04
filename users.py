import hashlib

class User:
    def __init__(self, username):
        self.username = username
        self.password_hash = None
        self.login_attempts = 0
        self.locked = False
        self.permissions = ["read"]

    def set_password(self, password):
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password):
        hashed = hashlib.sha256(password.encode()).hexdigest()
        return hashed == self.password_hash

    def login(self, password):
        if self.locked:
            return "Account Locked. Too many failed attempts."

        if self.check_password(password):
            self.login_attempts = 0
            return "Logged in successfully."
        self.login_attempts += 1
        if self.login_attempts >= 5:
            self.locked = True
            return "Account Locked. Too many failed attempts."
        return "Incorrect password."

class Admin(User):
    def __init__(self, username):
        super().__init__(username)
        self.permissions = ["read", "write", "delete", "view_logs"]

