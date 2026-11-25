import tkinter as tk
from game import MemoryGame


class MemoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Найди пару (Мемори)")
        self.root.geometry("700x700")
        self.root.resizable(True, True)

        self.current_game = None
        self.menu_frame = None
        self.difficulty = 8  # По умолчанию средняя сложность (8 пар)

        self.show_menu()

    def show_menu(self):
        if self.current_game:
            self.current_game.frame.pack_forget()
            self.current_game = None

        if self.menu_frame:
            self.menu_frame.pack_forget()

        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(expand=True, fill="both")

        tk.Label(self.menu_frame, text="Найди пару", font=("Arial", 32, "bold")).pack(pady=30)

        tk.Button(self.menu_frame, text="Играть", font=("Arial", 16), width=20, command=self.start_game).pack(pady=10)
        tk.Button(self.menu_frame, text="Настройки", font=("Arial", 16), width=20, command=self.show_settings).pack(
            pady=10)
        tk.Button(self.menu_frame, text="Выход", font=("Arial", 16), width=20, command=self.root.quit).pack(pady=10)

    def show_settings(self):
        self.menu_frame.pack_forget()

        settings_frame = tk.Frame(self.root)
        settings_frame.pack(expand=True, fill="both")

        tk.Label(settings_frame, text="Выберите сложность:", font=("Arial", 20)).pack(pady=20)

        # Функция для сохранения выбора и возврата в меню
        def set_difficulty(val):
            self.difficulty = val
            settings_frame.destroy()
            self.show_menu()

        tk.Button(settings_frame, text="Легко (6 пар)", font=("Arial", 14), command=lambda: set_difficulty(6)).pack(
            pady=5)
        tk.Button(settings_frame, text="Средне (8 пар)", font=("Arial", 14), command=lambda: set_difficulty(8)).pack(
            pady=5)
        tk.Button(settings_frame, text="Сложно (10 пар)", font=("Arial", 14), command=lambda: set_difficulty(10)).pack(
            pady=5)

        tk.Button(settings_frame, text="Назад", font=("Arial", 12),
                  command=lambda: [settings_frame.destroy(), self.show_menu()]).pack(pady=20)

    def start_game(self):
        self.menu_frame.pack_forget()
        # Передаем выбранную сложность в игру
        self.current_game = MemoryGame(self.root, self.show_menu, self.difficulty)
        self.current_game.frame.pack(expand=True, fill="both")