class AppointmentController:
    def __init__(self, data_service):
        """
        Инициализация контроллера записей на прием.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def create_appointment(self, patient_id, doctor_id, date, time, status='Запланировано'):
        """
        Создает новую запись на прием.
        :param patient_id: ID пациента
        :param doctor_id: ID врача
        :param date: дата приема
        :param time: время приема
        :param status: статус записи
        :return: результат операции (успех/ошибка)
        """
        appointment = {
            'patient_id': patient_id,
            'doctor_id': doctor_id,
            'date': date,
            'time': time,
            'status': status
        }
        return self.data_service.add_appointment(appointment)

    def get_appointments(self):
        """
        Получает список всех записей на прием.
        :return: список записей
        """
        return self.data_service.get_all_appointments()

    def update_appointment(self, appointment_id, **kwargs):
        """
        Обновляет информацию о записи на прием.
        :param appointment_id: ID записи
        :param kwargs: поля для обновления (например, дата, время, статус)
        :return: результат операции
        """
        return self.data_service.update_appointment(appointment_id, **kwargs)

    def delete_appointment(self, appointment_id):
        """
        Удаляет запись на прием по ID.
        :param appointment_id: ID записи
        :return: результат операции
        """
        return self.data_service.delete_appointment(appointment_id)

    def get_appointment_by_id(self, appointment_id):
        """
        Получает конкретную запись по ID.
        :param appointment_id: ID записи
        :return: данные записи
        """
        return self.data_service.get_appointment_by_id(appointment_id)