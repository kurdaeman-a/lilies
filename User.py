
class User:
    """A registered user of the shop."""

    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def login(self, username, password):
        """Check the user's login details."""
        if self.username == username and self.password == password:
            return True
        return False

    def logout(self):
        """Log the user out."""
        return "User logged out successfully."

    def get_username(self):
        """Return the username."""
        return self.username

# Create a user
user1 = User("zhala", "12345", "zhala@example.com")

# Test login
print(user1.login("zhala", "12345"))
print(user1.logout())
