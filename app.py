import tkinter as tk
from tkinter import messagebox


class MemoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Найди пару (Мемори)")
        self.root.geometry("800x600")  # Начальный размер окна

        # Делаем окно изменяемым (настройка размеров)
        self.root.resizable(True, True)

        # Фрейм для главного меню
        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(expand=True, fill="both")

        # Заголовок
        self.title_label = tk.Label(
            self.menu_frame,
            text="Найди пару",
            font=("Arial", 32, "bold")
        )
        self.title_label.pack(pady=40)

        # Кнопки меню
        self.btn_play = tk.Button(
            self.menu_frame,
            text="Играть",
            font=("Arial", 16),
            width=20,
            command=self.start_game
        )
        self.btn_play.pack(pady=10)

        self.btn_exit = tk.Button(
            self.menu_frame,
            text="Выход",
            font=("Arial", 16),
            width=20,
            command=self.root.quit
        )
        self.btn_exit.pack(pady=10)

    def start_game(self):
        messagebox.showinfo("Memory", "Игра пока недоступна((")