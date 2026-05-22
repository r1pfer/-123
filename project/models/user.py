class UserController:
    def __init__(self, data_service):
        """
        Инициализация контроллера пользователей.
        :param data_service: объект для работы с данными пользователей
        """
        self.data_service = data_service

    def create_user(self, username, password, role, contact_info=None):
        """
        Создает нового пользователя.
        :param username: имя пользователя
        :param password: пароль
        :param role: роль пользователя (например, врач, админ, пациент)
        :param contact_info: контактная информация (опционально)
        :return: результат операции
        """
        user = {
            'username': username,
            'password': password,
            'role': role,
            'contact_info': contact_info
        }
        return self.data_service.add_user(user)

    def get_user_by_id(self, user_id):
        """
        Получает информацию о пользователе по ID.
        :param user_id: ID пользователя
        :return: данные пользователя
        """
        return self.data_service.get_user_by_id(user_id)

    def get_all_users(self):
        """
        Получает список всех пользователей.
        :return: список пользователей
        """
        return self.data_service.get_all_users()

    def update_user(self, user_id, **kwargs):
        """
        Обновляет информацию о пользователе.
        :param user_id: ID пользователя
        :param kwargs: поля для обновления
        :return: результат операции
        """
        return self.data_service.update_user(user_id, **kwargs)

    def delete_user(self, user_id):
        """
        Удаляет пользователя по ID.
        :param user_id: ID пользователя
        :return: результат операции
        """
        return self.data_service.delete_user(user_id)