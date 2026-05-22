class PatientController:
    def __init__(self, data_service):
        """
        Инициализация контроллера пациентов.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def add_patient(self, name, date_of_birth, contact_info, medical_history=None):
        """
        Добавляет нового пациента.
        :param name: имя пациента
        :param date_of_birth: дата рождения
        :param contact_info: контактная информация
        :param medical_history: история заболеваний (опционально)
        :return: результат операции
        """
        patient = {
            'name': name,
            'date_of_birth': date_of_birth,
            'contact_info': contact_info,
            'medical_history': medical_history or []
        }
        return self.data_service.add_patient(patient)

    def get_all_patients(self):
        """
        Получает список всех пациентов.
        :return: список пациентов
        """
        return self.data_service.get_all_patients()

    def get_patient_by_id(self, patient_id):
        """
        Получает информацию о пациенте по ID.
        :param patient_id: ID пациента
        :return: данные пациента
        """
        return self.data_service.get_patient_by_id(patient_id)

    def update_patient(self, patient_id, **kwargs):
        """
        Обновляет информацию о пациенте.
        :param patient_id: ID пациента
        :param kwargs: поля для обновления (например, имя, дата рождения, контакт)
        :return: результат операции
        """
        return self.data_service.update_patient(patient_id, **kwargs)

    def delete_patient(self, patient_id):
        """
        Удаляет пациента по ID.
        :param patient_id: ID пациента
        :return: результат операции
        """
        return self.data_service.delete_patient(patient_id)