import tkinter as tk
from tkinter import ttk

class LogsView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Журналы действий", font=("Arial", 16)).pack(pady=10)

        # Таблица для отображения логов
        columns = ('Дата и время', 'Пользователь', 'Действие', 'Описание')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Пример данных логов
        logs = [
            ('2023-12-01 10:15', 'admin', 'Добавление', 'Добавлен новый врач'),
            ('2023-12-01 11:00', 'user1', 'Редактирование', 'Обновлены данные записи'),
            ('2023-12-02 09:30', 'admin', 'Удаление', 'Удалена запись о приёме'),
        ]

        for log in logs:
            self.tree.insert('', 'end', values=log)

        # Возможно, добавить кнопку для обновления логов
        refresh_button = tk.Button(self, text="Обновить", command=self.refresh_logs)
        refresh_button.pack(pady=10)

    def refresh_logs(self):
        # Логика обновления логов, например, из файла или базы данных
        pass