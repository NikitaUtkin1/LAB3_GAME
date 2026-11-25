import tkinter as tk
from app import MemoryApp
from exceptions import GameError

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = MemoryApp(root)
        root.mainloop()
    except GameError as e:
        print(f"Ошибка игры: {e}")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")
    finally:
        print("Игра завершена. До свидания!")