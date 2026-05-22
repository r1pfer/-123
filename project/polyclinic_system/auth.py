from utils.logger import log_action

class Auth:
    def __init__(self, db):
        self.db = db
    
    def login(self, username, password):
        from models.user import User
        user_obj = User(self.db)
        user = user_obj.get_user(username)
        if user and user_obj.verify_password(password, user['password']):
            log_action(user['id'], 'Успешный вход')
            return user
        return None