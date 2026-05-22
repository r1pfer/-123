import tkinter as tk
from tkinter import ttk

class AnalyticsView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        self.pack(fill='both', expand=True)
        tk.Label(self, text="Аналитика и отчёты", font=("Arial", 16)).pack(pady=10)

        # Пример графика или таблицы - можно подключить matplotlib или другие библиотеки
        # Для простоты добавим таблицу с примерными данными
        columns = ('Медицинский сотрудник', 'Количество приёмов', 'Среднее время приёма')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Заполнение примерными данными
        data = [
            ('Врач 1', 30, '15 мин'),
            ('Врач 2', 25, '20 мин'),
            ('Врач 3', 40, '10 мин'),
        ]

        for row in data:
            self.tree.insert('', 'end', values=row)