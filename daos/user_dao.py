from objects.user import User

class UserDAO:
    def __init__(self, db):
        self.db = db

    def load_user(self, id):
        user = self.db.execute( "SELECT id, username, icon, theme FROM users WHERE id = ?", [id]).fetchone()
        if not user:
            return None
        return User(user[0], user[1], user[2], user[3])