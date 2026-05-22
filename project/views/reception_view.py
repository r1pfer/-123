import tkinter as tk
from tkinter import ttk

class ReceptionView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Записи на приём", font=("Arial", 16)).pack(pady=10)

        # Таблица для отображения записей
        columns = ('ID', 'Пациент', 'Врач', 'Дата', 'Время', 'Статус')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Пример данных
        data = [
            (1, 'Иванов Иван Иванович', 'Петров Петр Петрович', '2023-12-01', '10:00', 'Запланировано'),
            (2, 'Петрова Мария Александровна', 'Сидоров Алексей Дмитриевич', '2023-12-02', '11:30', 'Завершено'),
            (3, 'Смирнов Алексей Петрович', 'Иванова Елена Сергеевна', '2023-12-03', '09:15', 'Отменено'),
        ]

        for row in data:
            self.tree.insert('', 'end', values=row)

        # Кнопки для управления записями
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Добавить", command=self.add_record).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_record).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_record).pack(side='left', padx=5)

    def add_record(self):
        # Логика добавления записи
        pass

    def edit_record(self):
        # Логика редактирования выбранной записи
        pass

    def delete_record(self):
        # Удаление выбранной записи
        selected_item = self.tree.selection()
        if selected_item:
            self.tree.delete(selected_item)