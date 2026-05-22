class DoctorController:
    def __init__(self, data_service):
        """
        Инициализация контроллера врачей.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def add_doctor(self, name, specialization, contact_info, schedule=None):
        """
        Добавляет нового врача.
        :param name: имя врача
        :param specialization: специальность
        :param contact_info: контактная информация
        :param schedule: график работы (опционально)
        :return: результат операции
        """
        doctor = {
            'name': name,
            'specialization': specialization,
            'contact_info': contact_info,
            'schedule': schedule or []
        }
        return self.data_service.add_doctor(doctor)

    def get_all_doctors(self):
        """
        Получает список всех врачей.
        :return: список врачей
        """
        return self.data_service.get_all_doctors()

    def get_doctor_by_id(self, doctor_id):
        """
        Получает информацию о враче по ID.
        :param doctor_id: ID врача
        :return: данные врача
        """
        return self.data_service.get_doctor_by_id(doctor_id)

    def update_doctor(self, doctor_id, **kwargs):
        """
        Обновляет информацию о враче.
        :param doctor_id: ID врача
        :param kwargs: поля для обновления (например, имя, специализация, контакт)
        :return: результат операции
        """
        return self.data_service.update_doctor(doctor_id, **kwargs)

    def delete_doctor(self, doctor_id):
        """
        Удаляет врача по ID.
        :param doctor_id: ID врача
        :return: результат операции
        """
        return self.data_service.delete_doctor(doctor_id)