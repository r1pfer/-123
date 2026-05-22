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
    if len(password) < 6:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    return True

def format_date(date_str):
    """
    Форматирует строку даты в желаемый формат.
    :param date_str: строка даты
    :return: отформатированная дата или None при ошибке
    """
    from datetime import datetime
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        return date_obj.strftime("%d.%m.%Y")
    except ValueError:
        return None

def generate_unique_id():
    """
    Генерирует уникальный идентификатор.
    :return: строка уникального ID
    """
    import uuid
    return str(uuid.uuid4())

# Можно добавить и другие вспомогательные функции по необходимости