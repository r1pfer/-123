from user_controller import UserController
from prescription_controller import PrescriptionController

# Предположим, что у вас есть реализованный data_service
# Например, это может быть класс, работающий с базой данных или в памяти

class DataService:
    def __init__(self):
        self.users = {}
        self.prescriptions = {}
        self.next_user_id = 1
        self.next_prescription_id = 1

    # Методы для пользователей
    def add_user(self, user):
        user_id = self.next_user_id
        self.users[user_id] = user
        self.next_user_id += 1
        return {"id": user_id, **user}

    def get_user_by_id(self, user_id):
        return self.users.get(user_id)

    def get_all_users(self):
        return [{"id": uid, **data} for uid, data in self.users.items()]

    def update_user(self, user_id, **kwargs):
        if user_id in self.users:
            self.users[user_id].update(kwargs)
            return True
        return False

    def delete_user(self, user_id):
        return self.users.pop(user_id, None) is not None

    # Методы для рецептов
    def add_prescription(self, prescription):
        prescription_id = self.next_prescription_id
        self.prescriptions[prescription_id] = prescription
        self.next_prescription_id += 1
        return {"id": prescription_id, **prescription}

    def get_prescription_by_id(self, prescription_id):
        return self.prescriptions.get(prescription_id)

    def get_all_prescriptions(self):
        return [{"id": pid, **data} for pid, data in self.prescriptions.items()]

    def update_prescription(self, prescription_id, **kwargs):
        if prescription_id in self.prescriptions:
            self.prescriptions[prescription_id].update(kwargs)
            return True
        return False

    def delete_prescription(self, prescription_id):
        return self.prescriptions.pop(prescription_id, None) is not None

# Инициализация data_service
data_service = DataService()

# Создание контроллеров
user_controller = UserController(data_service)
prescription_controller = PrescriptionController(data_service)

# Пример использования
if __name__ == "__main__":
    # Добавляем пользователя
    user = user_controller.create_user("ivanov", "pass123", "patient", contact_info="ivanov@example.com")
    print("Создан пользователь:", user)

    # Создаем рецепт
    prescription = prescription_controller.add_prescription(
        patient_id=user["id"],
        doctor_id=1,
        medicines=["Парацетамол 500 мг"],
        date_issued="2024-04-27",
        instructions="Принимать по 1 таблетке 3 раза в день"
    )
    print("Создан рецепт:", prescription)

    # Получение всех рецептов
    all_prescriptions = prescription_controller.get_all_prescriptions()
    print("Все рецепты:", all_prescriptions)