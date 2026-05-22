class AnalyticsController:
    def __init__(self, data_service):
        """
        Инициализация контроллера аналитики.
        :param data_service: объект для получения данных (например, из базы данных)
        """
        self.data_service = data_service

    def get_patient_statistics(self):
        """
        Получение статистики по пациентам.
        :return: словарь или список с аналитическими данными
        """
        patients = self.data_service.get_all_patients()
        total_patients = len(patients)
        # Можно добавить более сложную аналитику, например, по возрасту, полу и т.д.
        return {
            'total_patients': total_patients,
            # Дополнительные аналитические показатели
        }

    def get_appointments_statistics(self):
        """
        Получение статистики по записям на прием.
        :return: аналитические данные
        """
        appointments = self.data_service.get_all_appointments()
        total_appointments = len(appointments)
        completed = sum(1 for a in appointments if a['status'] == 'Завершено')
        canceled = sum(1 for a in appointments if a['status'] == 'Отменено')
        scheduled = total_appointments - completed - canceled
        return {
            'total': total_appointments,
            'completed': completed,
            'canceled': canceled,
            'scheduled': scheduled
        }

    def get_doctor_load(self):
        """
        Аналитика по загрузке врачей.
        :return: список с данными по каждому врачу
        """
        appointments = self.data_service.get_all_appointments()
        doctor_load = {}
        for a in appointments:
            doctor = a['doctor']
            doctor_load[doctor] = doctor_load.get(doctor, 0) + 1
        return doctor_load

    def generate_report(self):
        """
        Объединяет все аналитические данные в один отчет.
        :return: словарь с полной аналитикой
        """
        report = {
            'patient_stats': self.get_patient_statistics(),
            'appointments_stats': self.get_appointments_statistics(),
            'doctor_load': self.get_doctor_load(),
        }
        return report