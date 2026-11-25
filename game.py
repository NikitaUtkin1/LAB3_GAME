import tkinter as tk
import random
import os
from PIL import Image, ImageTk


class MemoryGame:
    def __init__(self, parent, back_to_menu_callback, pairs_count=8, bg_color="#1e3a8a"):
        self.parent = parent
        self.back_to_menu = back_to_menu_callback
        self.pairs_count = pairs_count
        self.bg_color = bg_color

        self.frame = tk.Frame(self.parent, bg=self.bg_color)

        # Эмодзи и имена их файлов
        self.emojis = ["🍎", "🍌", "🍇", "🍓", "🍒", "🍉", "🥝", "🍍", "🍑", "🥥"]
        self.image_names = ["apple", "banana", "grape", "strawberry", "cherry", "watermelon", "kiwi", "pineapple",
                            "peach", "coconut"]

        self.current_emojis = self.emojis[:self.pairs_count]
        self.current_images = self.image_names[:self.pairs_count]

        # Формируем пары и перемешиваем
        self.cards = self.current_emojis * 2
        self.image_cards = self.current_images * 2

        combined = list(zip(self.cards, self.image_cards))
        random.shuffle(combined)
        self.cards, self.image_cards = zip(*combined)

        # Переменные
        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.pairs_found = 0
        self.is_waiting = False
        self.seconds = 0
        self.timer_running = True

        self.buttons = []
        self.images_cache = {}  # Кэш картинок, чтобы не грузить их каждый раз заново

        self.create_widgets()
        self.update_timer()

    def load_image(self, name):
        """Загружает картинку из папки images."""
        path = os.path.join("images", f"{name}.png")
        if not os.path.exists(path):
            return None

        if name not in self.images_cache:
            try:
                img = Image.open(path)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)  # Подгоняем размер под кнопку
                self.images_cache[name] = ImageTk.PhotoImage(img)
            except Exception:
                return None

        return self.images_cache[name]

    def create_widgets(self):
        # Верхняя панель
        self.info_label = tk.Label(
            self.frame,
            text=f"Ходы: 0 | Найдено: 0/{self.pairs_count} | Время: 00:00",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg="white"
        )
        self.info_label.pack(pady=20)

        self.grid_frame = tk.Frame(self.frame, bg=self.bg_color)
        self.grid_frame.pack(expand=True, fill="both", padx=20, pady=10)

        if self.pairs_count == 6:
            rows, cols = 3, 4
        elif self.pairs_count == 10:
            rows, cols = 4, 5
        else:
            rows, cols = 4, 4

        for i in range(rows):
            self.grid_frame.rowconfigure(i, weight=1)
        for j in range(cols):
            self.grid_frame.columnconfigure(j, weight=1)

        index = 0
        for r in range(rows):
            for c in range(cols):
                btn = tk.Button(
                    self.grid_frame,
                    text="❓",
                    font=("Arial", 24, "bold"),
                    width = 4,
                    height = 2,
                    bg="#e2e8f0",
                    fg="#1e3a8a",
                    activebackground="#cbd5e1",
                    cursor="hand2",
                    command=lambda i=index: self.on_card_click(i)
                )
                btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
                self.buttons.append(btn)
                index += 1

        self.btn_back = tk.Button(
            self.frame,
            text="В меню",
            font=("Arial", 12),
            bg="#ef4444",
            fg="white",
            cursor="hand2",
            command=self.back_to_menu
        )
        self.btn_back.pack(pady=10)

    def update_timer(self):
        if not self.timer_running:
            return
        try:
            self.seconds += 1
            minutes = self.seconds // 60
            secs = self.seconds % 60
            time_str = f"{minutes:02d}:{secs:02d}"

            self.info_label.config(
                text=f"Ходы: {self.moves} | Найдено: {self.pairs_found}/{self.pairs_count} | Время: {time_str}"
            )
            self.parent.after(1000, self.update_timer)
        except tk.TclError:
            self.timer_running = False

    def on_card_click(self, index):
        if self.is_waiting or self.buttons[index]["text"] not in ["❓", ""] or self.buttons[index][
            "state"] == "disabled":
            return

        # Пытаемся загрузить картинку
        img = self.load_image(self.image_cards[index])

        if img:
            # Если картинка есть, показываем её (и убираем текст)
            self.buttons[index].config(image=img, text="", bg="white")
        else:
            # Если картинки нет, показываем обычный эмодзи
            self.buttons[index].config(text=self.cards[index], bg="white", fg="black")

        if self.first_card is None:
            self.first_card = index
        elif self.second_card is None and index != self.first_card:
            self.second_card = index
            self.moves += 1
            self.check_match()

    def check_match(self):
        self.is_waiting = True

        if self.cards[self.first_card] == self.cards[self.second_card]:
            self.pairs_found += 1
            self.buttons[self.first_card].config(state="disabled", bg="#4CAF50")
            self.buttons[self.second_card].config(state="disabled", bg="#4CAF50")
            self.reset_turn()

            if self.pairs_found == self.pairs_count:
                self.timer_running = False
                self.show_win_window()
        else:
            self.parent.after(1000, self.hide_cards)

    def hide_cards(self):
        # Возвращаем карточки в исходное состояние (убираем картинку, ставим вопрос)
        self.buttons[self.first_card].config(text="❓", image="", bg="#e2e8f0", fg="#1e3a8a")
        self.buttons[self.second_card].config(text="❓", image="", bg="#e2e8f0", fg="#1e3a8a")
        self.reset_turn()

    def reset_turn(self):
        self.first_card = None
        self.second_card = None
        self.is_waiting = False

    def show_win_window(self):
        win_win = tk.Toplevel(self.parent)
        win_win.title("Победа!")

        window_width = 400
        window_height = 300
        parent_x = self.parent.winfo_rootx()
        parent_y = self.parent.winfo_rooty()
        parent_width = self.parent.winfo_width()
        parent_height = self.parent.winfo_height()

        pos_x = parent_x + (parent_width // 2) - (window_width // 2)
        pos_y = parent_y + (parent_height // 2) - (window_height // 2)

        win_win.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")
        win_win.resizable(False, False)
        win_win.transient(self.parent)
        win_win.grab_set()
        win_win.config(bg=self.bg_color)

        tk.Label(win_win, text="🎉 ПОБЕДА! 🎉", font=("Arial", 28, "bold"), bg=self.bg_color, fg="white").pack(pady=30)
        tk.Label(win_win, text=f"Вы нашли все пары за {self.moves} ходов!", font=("Arial", 14), bg=self.bg_color,
                 fg="white").pack(pady=10)

        def close_and_return():
            win_win.destroy()
            self.back_to_menu()

        tk.Button(
            win_win,
            text="Ура!",
            font=("Arial", 16, "bold"),
            width=10,
            bg="#4CAF50",
            fg="white",
            cursor="hand2",
            command=close_and_return
        ).pack(pady=30)

        win_win.protocol("WM_DELETE_WINDOW", close_and_return)