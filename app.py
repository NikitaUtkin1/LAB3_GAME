import tkinter as tk
from game import MemoryGame


class MemoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Найди пару (Мемори)")
        self.root.geometry("700x700")
        self.root.resizable(True, True)

        # Синий фон для меню
        self.bg_color = "#1e3a8a"
        self.root.config(bg=self.bg_color)

        self.current_game = None
        self.menu_frame = None
        self.difficulty = 8

        self.show_menu()

    def show_menu(self):
        if self.current_game:
            self.current_game.frame.pack_forget()
            self.current_game = None

        if self.menu_frame:
            self.menu_frame.pack_forget()

        self.menu_frame = tk.Frame(self.root, bg=self.bg_color)
        self.menu_frame.pack(expand=True, fill="both")

        # Заголовок (белый)
        tk.Label(
            self.menu_frame,
            text="Найди пару",
            font=("Arial", 36, "bold"),
            bg=self.bg_color,
            fg="white"
        ).pack(pady=50)

        # Кнопки меню (светло-серые с темным текстом)
        btn_style = {
            "font": ("Arial", 16, "bold"),
            "width": 20,
            "bg": "#e2e8f0",
            "fg": "#1e3a8a",
            "activebackground": "#cbd5e1",
            "cursor": "hand2"
        }

        tk.Button(self.menu_frame, text="Играть", command=self.start_game, **btn_style).pack(pady=10)
        tk.Button(self.menu_frame, text="Настройки", command=self.show_settings, **btn_style).pack(pady=10)
        tk.Button(self.menu_frame, text="Выход", command=self.root.quit, **btn_style).pack(pady=10)

    def show_settings(self):
        self.menu_frame.pack_forget()

        settings_frame = tk.Frame(self.root, bg=self.bg_color)
        settings_frame.pack(expand=True, fill="both")

        tk.Label(
            settings_frame,
            text="Выберите сложность:",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg="white"
        ).pack(pady=30)

        def set_difficulty(val):
            self.difficulty = val
            settings_frame.destroy()
            self.show_menu()

        # Кнопки сложности (тоже светло-серые)
        btn_style = {
            "font": ("Arial", 14),
            "width": 20,
            "bg": "#e2e8f0",
            "fg": "#1e3a8a",
            "activebackground": "#cbd5e1",
            "cursor": "hand2"
        }

        tk.Button(settings_frame, text="Легко (6 пар)", command=lambda: set_difficulty(6), **btn_style).pack(pady=10)
        tk.Button(settings_frame, text="Средне (8 пар)", command=lambda: set_difficulty(8), **btn_style).pack(pady=10)
        tk.Button(settings_frame, text="Сложно (10 пар)", command=lambda: set_difficulty(10), **btn_style).pack(pady=10)

        tk.Button(
            settings_frame,
            text="Назад",
            command=lambda: [settings_frame.destroy(), self.show_menu()],
            font=("Arial", 12),
            bg="#ef4444",
            fg="white",
            cursor="hand2"
        ).pack(pady=30)

    def start_game(self):
        self.menu_frame.pack_forget()
        self.current_game = MemoryGame(self.root, self.show_menu, self.difficulty, self.bg_color)
        self.current_game.frame.pack(expand=True, fill="both")