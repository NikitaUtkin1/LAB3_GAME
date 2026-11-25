import tkinter as tk
import random


class MemoryGame:
    def __init__(self, parent, back_to_menu_callback):
        self.parent = parent
        self.back_to_menu = back_to_menu_callback

        # Фрейм для игры
        self.frame = tk.Frame(self.parent)

        # Эмодзи для карточек (8 пар)
        self.emojis = ["🍎", "🍌", "🍇", "🍓", "🍒", "🍉", "🥝", "🍍"]

        # Перемешиваем карточки (дублируем и шаффлим)
        self.cards = self.emojis * 2
        random.shuffle(self.cards)

        # Переменные состояния игры
        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.pairs_found = 0
        self.is_waiting = False  # Блокировка кликов, пока карточки переворачиваются обратно

        self.buttons = []  # Сюда сохраним все кнопки, чтобы потом их обновлять

        self.create_widgets()

    def create_widgets(self):
        # Верхняя панель (счетчик ходов)
        self.info_label = tk.Label(self.frame, text="Ходы: 0 | Найдено пар: 0/8", font=("Arial", 14))
        self.info_label.pack(pady=10)

        # Сетка для карточек
        self.grid_frame = tk.Frame(self.frame)
        self.grid_frame.pack()

        # Создаем кнопки 4x4
        index = 0
        for row in range(4):
            for col in range(4):
                btn = tk.Button(
                    self.grid_frame,
                    text="?",
                    font=("Arial", 24),
                    width=4,
                    height=2,
                    command=lambda i=index: self.on_card_click(i)
                )
                btn.grid(row=row, column=col, padx=5, pady=5)
                self.buttons.append(btn)
                index += 1

        # Кнопка "Назад в меню"
        self.btn_back = tk.Button(self.frame, text="В меню", command=self.back_to_menu)
        self.btn_back.pack(pady=20)

    def on_card_click(self, index):
        # Если идет задержка или карточка уже открыта/найдена - игнорируем клик
        if self.is_waiting or self.buttons[index]["text"] != "?":
            return

        # Открываем карточку
        self.buttons[index].config(text=self.cards[index])

        # Логика проверки совпадений
        if self.first_card is None:
            self.first_card = index
        elif not self.second_card and index != self.first_card:
            self.second_card = index
            self.moves += 1
            self.update_info()
            self.check_match()

    def check_match(self):
        self.is_waiting = True
        # Если эмодзи совпали
        if self.cards[self.first_card] == self.cards[self.second_card]:
            self.pairs_found += 1
            self.update_info()
            # Делаем кнопки неактивными (или убираем)
            self.buttons[self.first_card].config(state="disabled", bg="light green")
            self.buttons[self.second_card].config(state="disabled", bg="light green")
            self.reset_turn()

            # Проверка на победу
            if self.pairs_found == 8:
                self.info_label.config(text="ПОБЕДА! Вы нашли все пары!")
        else:
            # Если не совпали - ждем 1 секунду и переворачиваем обратно
            self.parent.after(1000, self.hide_cards)

    def hide_cards(self):
        self.buttons[self.first_card].config(text="?")
        self.buttons[self.second_card].config(text="?")
        self.reset_turn()

    def reset_turn(self):
        self.first_card = None
        self.second_card = None
        self.is_waiting = False

    def update_info(self):
        self.info_label.config(text=f"Ходы: {self.moves} | Найдено пар: {self.pairs_found}/8")