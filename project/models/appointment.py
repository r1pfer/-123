class AppointmentController:
    def __init__(self, data_service):
        """
        Инициализация контроллера записей.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def create_appointment(self, patient_id, doctor_id, date_time, reason=None):
        """
        Создает новую запись на приём.
        :param patient_id: ID пациента
        :param doctor_id: ID врача
        :param date_time: дата и время приёма
        :param reason: причина обращения (опционально)
        :return: результат операции
        """
        appointment = {
            'patient_id': patient_id,
            'doctor_id': doctor_id,
            'date_time': date_time,
            'reason': reason
        }
        return self.data_service.add_appointment(appointment)

    def get_all_appointments(self):
        """
        Получает список всех записей.
        :return: список записей
        """
        return self.data_service.get_all_appointments()

    def get_appointment_by_id(self, appointment_id):
        """
        Получает информацию о записи по ID.
        :param appointment_id: ID записи
        :return: данные записи
        """
        return self.data_service.get_appointment_by_id(appointment_id)

    def update_appointment(self, appointment_id, **kwargs):
        """
        Обновляет информацию о записи.
        :param appointment_id: ID записи
        :param kwargs: поля для обновления (например, дата, причина)
        :return: результат операции
        """
        return self.data_service.update_appointment(appointment_id, **kwargs)

    def delete_appointment(self, appointment_id):
        """
        Удаляет запись по ID.
        :param appointment_id: ID записи
        :return: результат операции
        """
        return self.data_service.delete_appointment(appointment_id)