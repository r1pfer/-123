import tkinter as tk
from tkinter import messagebox
from auth import Auth

class LoginWindow(tk.Tk):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.title("Вход")
        self.geometry("400x200")
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text="Логин").grid(row=0, column=0)
        self.entry_login = tk.Entry(self)
        self.entry_login.grid(row=0, column=1)

        tk.Label(self, text="Пароль").grid(row=1, column=0)
        self.entry_password = tk.Entry(self, show='*')
        self.entry_password.grid(row=1, column=1)

        btn = tk.Button(self, text="Войти", command=self.login)
        btn.grid(row=2, column=1)

    def login(self):
        username = self.entry_login.get()
        password = self.entry_password.get()
        auth = Auth(self.db)
        user = auth.login(username, password)
        if user:
            messagebox.showinfo("Успех", f"Добро пожаловать, {user['full_name']}")
            # Передача управления главному окну с ролью
            # например, открыть main_window.py
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль")