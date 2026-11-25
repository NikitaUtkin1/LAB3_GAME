import tkinter as tk
from game import MemoryGame


class MemoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Найди пару (Мемори)")
        self.root.geometry("600x700")
        self.root.resizable(True, True)

        self.current_game = None
        self.menu_frame = None

        self.show_menu()

    def show_menu(self):
        # Очищаем окно от игры, если она была
        if self.current_game:
            self.current_game.frame.pack_forget()
            self.current_game = None

        if self.menu_frame:
            self.menu_frame.pack_forget()

        # Создаем меню заново
        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(expand=True, fill="both")

        title = tk.Label(self.menu_frame, text="Найди пару", font=("Arial", 32, "bold"))
        title.pack(pady=40)

        btn_play = tk.Button(self.menu_frame, text="Играть", font=("Arial", 16), width=20, command=self.start_game)
        btn_play.pack(pady=10)

        btn_exit = tk.Button(self.menu_frame, text="Выход", font=("Arial", 16), width=20, command=self.root.quit)
        btn_exit.pack(pady=10)

    def start_game(self):
        self.menu_frame.pack_forget()

        # Запускаем игру, передавая функцию возврата в меню
        self.current_game = MemoryGame(self.root, self.show_menu)
        self.current_game.frame.pack(expand=True, fill="both")