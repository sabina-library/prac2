class User:
    def __init__(self, name, email, role):
        self.name = name
        self.email = email
        self.role = role

    def __str__(self):
        return f"{self.name} | {self.email} | {self.role}"


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        print(f"Қосылды: {user}")

    def remove_user(self, email):
        user = self._find_user_by_email(email)
        if user:
            self.users.remove(user)
            print(f"Өшірілді: {user}")
        else:
            print("Қолданушы табылмады")

    def update_user(self, email, name=None, role=None):
        user = self._find_user_by_email(email)
        if user:
            if name:
                user.name = name
            if role:
                user.role = role
            print(f"Жаңартылды: {user}")
        else:
            print("Қолданушы табылмады")

    def _find_user_by_email(self, email):
        for user in self.users:
            if user.email == email:
                return user
        return None

    def show_users(self):
        print("\nҚолданушылар тізімі:")
        for user in self.users:
            print(user)



manager = UserManager()

user1 = User("Ali", "ali@mail.com", "Admin")
user2 = User("Aruzhan", "aru@mail.com", "User")

manager.add_user(user1)
manager.add_user(user2)

manager.update_user("aru@mail.com", role="Admin")
manager.remove_user("ali@mail.com")

manager.show_users()
