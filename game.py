import tkinter as tk
import random


class MemoryGame:
    def __init__(self, parent, back_to_menu_callback, pairs_count=8):
        self.parent = parent
        self.back_to_menu = back_to_menu_callback
        self.pairs_count = pairs_count  # Сколько пар карточек

        self.frame = tk.Frame(self.parent)

        # Берем нужное количество эмодзи
        all_emojis = ["🍎", "🍌", "🍇", "🍓", "🍒", "🍉", "🥝", "🍍", "🍑", "🥥", "🍋", "🍊", "🍐", "🍏"]
        self.emojis = all_emojis[:self.pairs_count]

        # Перемешиваем
        self.cards = self.emojis * 2
        random.shuffle(self.cards)

        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.pairs_found = 0
        self.is_waiting = False

        self.seconds = 0
        self.timer_running = True

        self.buttons = []
        self.create_widgets()

    def create_widgets(self):
        # Верхняя панель
        self.info_label = tk.Label(self.frame, text=f"Ходы: 0 | Найдено: 0/{self.pairs_count} | Время: 00:00", font=("Arial", 14))
        self.info_label.pack(pady=10)

        # Запускаем таймер сразу после создания интерфейса
        self.update_timer()

        # Сетка для карточек
        self.grid_frame = tk.Frame(self.frame)
        self.grid_frame.pack(expand=True, fill="both")

        # Рассчитываем колонки и ряды
        # Если пар 6 -> 3x4, если 8 -> 4x4, если 10 -> 4x5
        if self.pairs_count == 6:
            rows, cols = 3, 4
        elif self.pairs_count == 10:
            rows, cols = 4, 5
        else:
            rows, cols = 4, 4

        # Настраиваем вес строк и колонок, чтобы они растягивались
        for i in range(rows):
            self.grid_frame.rowconfigure(i, weight=1)
        for j in range(cols):
            self.grid_frame.columnconfigure(j, weight=1)

        index = 0
        for r in range(rows):
            for c in range(cols):
                btn = tk.Button(
                    self.grid_frame,
                    text="?",
                    font=("Arial", 24),
                    command=lambda i=index: self.on_card_click(i)
                )
                # sticky="nsew" заставляет кнопку растягиваться на всю ячейку
                btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
                self.buttons.append(btn)
                index += 1

        self.btn_back = tk.Button(self.frame, text="В меню", command=self.back_to_menu)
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
                text=f"Ходы: {self.moves} | Найдено: {self.pairs_found}/{self.pairs_count} | Время: {time_str}")
            self.parent.after(1000, self.update_timer)
        except tk.TclError:
            self.timer_running = False

    def update_info(self):
        """Обновляет только счетчик ходов (вызывается при клике)."""
        current_text = self.info_label.cget("text")
        time_part = current_text.split(" | ")[-1]  # Берем кусок с временем
        self.info_label.config(
            text=f"Ходы: {self.moves} | Найдено: {self.pairs_found}/{self.pairs_count} | {time_part}")

    def on_card_click(self, index):
        if self.is_waiting or self.buttons[index]["text"] != "?":
            return

        self.buttons[index].config(text=self.cards[index])

        if self.first_card is None:
            self.first_card = index
        elif self.second_card is None and index != self.first_card:
            self.second_card = index
            self.moves += 1
            self.update_info()
            self.check_match()

    def check_match(self):
        self.is_waiting = True
        if self.cards[self.first_card] == self.cards[self.second_card]:
            self.pairs_found += 1
            self.update_info()
            self.buttons[self.first_card].config(state="disabled", bg="light green")
            self.buttons[self.second_card].config(state="disabled", bg="light green")
            self.reset_turn()

            if self.pairs_found == self.pairs_count:
                self.timer_running = False
                self.show_win_window()
        else:
            self.parent.after(1000, self.hide_cards)

    def hide_cards(self):
        self.buttons[self.first_card].config(text="?")
        self.buttons[self.second_card].config(text="?")
        self.reset_turn()

    def reset_turn(self):
        self.first_card = None
        self.second_card = None
        self.is_waiting = False

    def show_win_window(self):
        # Создаем дочернее окно
        win_win = tk.Toplevel(self.parent)
        win_win.title("Победа!")
        window_width = 400
        window_height = 300

        parent_x = self.parent.winfo_rootx()
        parent_y = self.parent.winfo_rooty()
        parent_width = self.parent.winfo_width()
        parent_height = self.parent.winfo_height()

        # Вычисляем, где должно появиться окно, чтобы быть по центру
        pos_x = parent_x + (parent_width // 2) - (window_width // 2)
        pos_y = parent_y + (parent_height // 2) - (window_height // 2)

        win_win.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")
        win_win.resizable(False, False)

        win_win.transient(self.parent)
        win_win.grab_set()

        tk.Label(win_win, text="🎉 ПОБЕДА! 🎉", font=("Arial", 28, "bold"), fg="green").pack(pady=30)

        # Текст со статистикой
        tk.Label(win_win, text=f"Вы нашли все пары за {self.moves} ходов!", font=("Arial", 14)).pack(pady=10)

        # Функция для закрытия окна и возврата в меню
        def close_and_return():
            win_win.destroy()
            self.back_to_menu()

        tk.Button(win_win, text="Ура!", font=("Arial", 16), width=10, command=close_and_return).pack(pady=30)

        win_win.protocol("WM_DELETE_WINDOW", close_and_return)
