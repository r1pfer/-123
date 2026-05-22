import tkinter as tk

class MainWindow(tk.Tk):
    def __init__(self, user_role):
        super().__init__()
        self.title("Поликлиника")
        self.geometry("1024x768")
        self.role = user_role
        self.create_menu()

    def create_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        if self.role in ['admin', 'registrar']:
            patients_menu = tk.Menu(menubar, tearoff=0)
            patients_menu.add_command(label="Пациенты", command=self.open_patients)
            menubar.add_cascade(label="Пациенты", menu=patients_menu)

        if self.role == 'admin':
            admin_menu = tk.Menu(menubar, tearoff=0)
            admin_menu.add_command(label="Врачи", command=self.open_doctors)
            admin_menu.add_command(label="Отчёты", command=self.open_reports)
            admin_menu.add_command(label="Логи", command=self.open_logs)
            menubar.add_cascade(label="Администрирование", menu=admin_menu)

        if self.role in ['doctor']:
            reception_menu = tk.Menu(menubar, tearoff=0)
            reception_menu.add_command(label="Приём", command=self.open_reception)
            menubar.add_cascade(label="Приём", menu=reception_menu)

        if self.role == 'admin':
            analytics_menu = tk.Menu(menubar, tearoff=0)
            analytics_menu.add_command(label="Аналитика", command=self.open_analytics)
            menubar.add_cascade(label="Аналитика", menu=analytics_menu)

    def open_patients(self):
        # открыть окно пациентов
        pass

    def open_doctors(self):
        # окно врачей
        pass

    def open_reports(self):
        pass

    def open_logs(self):
        pass

    def open_reception(self):
        pass

    def open_analytics(self):
        pass