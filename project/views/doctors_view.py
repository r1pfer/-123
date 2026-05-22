import tkinter as tk
from tkinter import ttk

class DoctorsView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Список медицинских сотрудников", font=("Arial", 16)).pack(pady=10)

        # Таблица для отображения врачей
        columns = ('Фамилия', 'Имя', 'Отчество', 'Должность', 'Специализация')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Пример данных
        data = [
            ('Иванов', 'Иван', 'Иванович', 'Врач-терапевт', 'Терапия'),
            ('Петров', 'Петр', 'Петрович', 'Врач-офтальмолог', 'Офтальмология'),
            ('Сидорова', 'Мария', 'Александровна', 'Врач-стоматолог', 'Стоматология'),
        ]

        for row in data:
            self.tree.insert('', 'end', values=row)

        # Кнопки для управления
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Добавить", command=self.add_doctor).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_doctor).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_doctor).pack(side='left', padx=5)

    def add_doctor(self):
        # Логика добавления врача
        pass

    def edit_doctor(self):
        # Логика редактирования выбранного врача
        pass

    def delete_doctor(self):
        # Удаление выбранного врача
        selected_item = self.tree.selection()
        if selected_item:
            self.tree.delete(selected_item)