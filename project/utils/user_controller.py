
from models import User  # импорт модели пользователя
from database import session  # импорт сессии базы данных
from validators import validate_email, validate_password
import hashlib

# Функция для хэширования пароля
def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

# Регистрация нового пользователя
def register_user(email, password, name):
    if not validate_email(email):
        return {'success': False, 'message': 'Некорректный email'}
    if not validate_password(password):
        return {'success': False, 'message': 'Пароль слишком простой'}
    existing_user = session.query(User).filter_by(email=email).first()
    if existing_user:
        return {'success': False, 'message': 'Пользователь с этим email уже существует'}
    hashed_password = hash_password(password)
    new_user = User(email=email, password=hashed_password, name=name)
    session.add(new_user)
    session.commit()
    return {'success': True, 'message': 'Пользователь зарегистрирован'}

# Вход пользователя
def login_user(email, password):
    user = session.query(User).filter_by(email=email).first()
    if not user:
        return {'success': False, 'message': 'Пользователь не найден'}
    if user.password != hash_password(password):
        return {'success': False, 'message': 'Неверный пароль'}
    # Тут можно реализовать генерацию токена или сессии
    return {'success': True, 'message': 'Успешный вход', 'user_id': user.id}

# Получение информации о пользователе
def get_user_info(user_id):
    user = session.query(User).get(user_id)
    if not user:
        return {'success': False, 'message': 'Пользователь не найден'}
    return {
        'success': True,
        'data': {
            'id': user.id,
            'email': user.email,
            'name': user.name,
            # добавьте другие поля по необходимости
        }
    }

# Обновление данных пользователя
def update_user_info(user_id, **kwargs):
    user = session.query(User).get(user_id)
    if not user:
        return {'success': False, 'message': 'Пользователь не найден'}
    for key, value in kwargs.items():
        if hasattr(user, key):
            setattr(user, key, value)
    session.commit()
    return {'success': True, 'message': 'Данные обновлены'}

# Удаление пользователя
def delete_user(user_id):
    user = session.query(User).get(user_id)
    if not user:
        return {'success': False, 'message': 'Пользователь не найден'}
    session.delete(user)
    session.commit()
    return {'success': True, 'message': 'Пользователь удален'}