import tkinter as tk
from tkinter import ttk

class PatientsView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Список пациентов", font=("Arial", 16)).pack(pady=10)

        # Таблица для отображения пациентов
        columns = ('ID', 'Фамилия', 'Имя', 'Отчество', 'Дата рождения', 'Телефон')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Пример данных
        data = [
            (1, 'Иванов', 'Иван', 'Иванович', '1980-05-12', '+7-900-123-45-67'),
            (2, 'Петрова', 'Мария', 'Александровна', '1990-08-23', '+7-901-234-56-78'),
            (3, 'Смирнов', 'Алексей', 'Петрович', '1975-11-05', '+7-902-345-67-89'),
        ]

        for row in data:
            self.tree.insert('', 'end', values=row)

        # Кнопки для управления
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Добавить", command=self.add_patient).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_patient).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_patient).pack(side='left', padx=5)

    def add_patient(self):
        # Логика добавления пациента
        pass

    def edit_patient(self):
        # Логика редактирования выбранного пациента
        pass

    def delete_patient(self):
        # Удаление выбранного пациента
        selected_item = self.tree.selection()
        if selected_item:
            self.tree.delete(selected_item)