import tkinter as tk
from tkinter import ttk

class AppointmentsView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Записи на приёмы", font=("Arial", 16)).pack(pady=10)

        # Таблица для отображения записей
        columns = ('Пациент', 'Врач', 'Дата', 'Время', 'Статус')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Пример данных
        data = [
            ('Иванов Иван', 'Врач 1', '2023-12-01', '10:00', 'Запланировано'),
            ('Петров Петр', 'Врач 2', '2023-12-02', '14:30', 'Завершено'),
            ('Сидорова Мария', 'Врач 3', '2023-12-03', '09:00', 'Отменено'),
        ]

        for row in data:
            self.tree.insert('', 'end', values=row)

        # Можно добавить кнопки для добавления, редактирования и удаления записей
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Добавить", command=self.add_appointment).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_appointment).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_appointment).pack(side='left', padx=5)

    def add_appointment(self):
        # Логика добавления записи
        pass

    def edit_appointment(self):
        # Логика редактирования выбранной записи
        pass

    def delete_appointment(self):
        # Логика удаления выбранной записи
        selected_item = self.tree.selection()
        if selected_item:
            self.tree.delete(selected_item)