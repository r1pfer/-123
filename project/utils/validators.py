import re

def validate_email(email):
    """
    Проверяет корректность email с помощью регулярного выражения.
    :param email: строка email
    :return: True, если email валиден, иначе False
    """
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """
    Проверяет сложность пароля.
    :param password: строка пароля
    :return: True, если пароль соответствует требованиям, иначе False
    """
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    if not re.search(r'[\W_]', password):  # спецсимволы
        return False
    return True

def validate_phone(phone):
    """
    Проверяет формат номера телефона.
    :param phone: строка номера телефона
    :return: True, если формат корректен
    """
    pattern = r'^\+?\d{10,15}$'  # пример: +1234567890 или 1234567890
    return re.match(pattern, phone) is not None

def validate_name(name):
    """
    Проверяет, что имя содержит только буквы и допустимые символы.
    :param name: строка имени
    :return: True, если валидно
    """
    pattern = r'^[A-Za-zА-Яа-яЁё\s-]+$'
    return re.match(pattern, name) is not None

def validate_date(date_str):
    """
    Проверяет формат даты (например, ГГГГ-ММ-ДД).
    :param date_str: строка даты
    :return: True, если формат правильный
    """
    from datetime import datetime
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

# Добавьте другие валидаторы по необходимости