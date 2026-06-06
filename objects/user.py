from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, username, icon, theme):
        self.id = id
        self.username = username
        self.icon = icon
        self.theme = theme

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "icon": self.icon,
            "theme": self.theme
        }