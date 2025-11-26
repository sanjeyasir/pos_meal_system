class AuthController:
    def login(self, username, password):
        return username == "admin" and password == "admin123"