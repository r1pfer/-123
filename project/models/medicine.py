class MedicineController:
    def __init__(self, data_service):
        """
        Инициализация контроллера лекарств.
        :param data_service: объект для работы с данными (например, из базы данных)
        """
        self.data_service = data_service

    def add_medicine(self, name, description=None, dosage=None, manufacturer=None):
        """
        Добавляет новое лекарство.
        :param name: название лекарства
        :param description: описание
        :param dosage: дозировка
        :param manufacturer: производитель
        :return: результат операции
        """
        medicine = {
            'name': name,
            'description': description,
            'dosage': dosage,
            'manufacturer': manufacturer
        }
        return self.data_service.add_medicine(medicine)

    def get_all_medicines(self):
        """
        Получает список всех лекарств.
        :return: список лекарств
        """
        return self.data_service.get_all_medicines()

    def get_medicine_by_id(self, medicine_id):
        """
        Получает информацию о лекарстве по ID.
        :param medicine_id: ID лекарства
        :return: данные лекарства
        """
        return self.data_service.get_medicine_by_id(medicine_id)

    def update_medicine(self, medicine_id, **kwargs):
        """
        Обновляет информацию о лекарстве.
        :param medicine_id: ID лекарства
        :param kwargs: поля для обновления (например, название, описание, дозировка)
        :return: результат операции
        """
        return self.data_service.update_medicine(medicine_id, **kwargs)

    def delete_medicine(self, medicine_id):
        """
        Удаляет лекарство по ID.
        :param medicine_id: ID лекарства
        :return: результат операции
        """
        return self.data_service.delete_medicine(medicine_id)