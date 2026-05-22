class PrescriptionController:
    def __init__(self, data_service):
        """
        Инициализация контроллера рецептов.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def add_prescription(self, patient_id, doctor_id, medicines, date_issued, instructions=None):
        """
        Добавляет новый рецепт.
        :param patient_id: ID пациента
        :param doctor_id: ID врача
        :param medicines: список лекарств с дозировками
        :param date_issued: дата выписки
        :param instructions: инструкции по приему (опционально)
        :return: результат операции
        """
        prescription = {
            'patient_id': patient_id,
            'doctor_id': doctor_id,
            'medicines': medicines,
            'date_issued': date_issued,
            'instructions': instructions
        }
        return self.data_service.add_prescription(prescription)

    def get_all_prescriptions(self):
        """
        Получает список всех рецептов.
        :return: список рецептов
        """
        return self.data_service.get_all_prescriptions()

    def get_prescription_by_id(self, prescription_id):
        """
        Получает информацию о рецепте по ID.
        :param prescription_id: ID рецепта
        :return: данные рецепта
        """
        return self.data_service.get_prescription_by_id(prescription_id)

    def update_prescription(self, prescription_id, **kwargs):
        """
        Обновляет информацию о рецепте.
        :param prescription_id: ID рецепта
        :param kwargs: поля для обновления
        :return: результат операции
        """
        return self.data_service.update_prescription(prescription_id, **kwargs)

    def delete_prescription(self, prescription_id):
        """
        Удаляет рецепт по ID.
        :param prescription_id: ID рецепта
        :return: результат операции
        """
        return self.data_service.delete_prescription(prescription_id)