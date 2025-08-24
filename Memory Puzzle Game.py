import tkinter as tk
import random
from tkinter import messagebox

CARD_VALUES = list("AABBCCDDEEFFGGHH")  
TIMER_LIMIT = 60  

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")
        self.buttons = []
        self.first_card = None
        self.second_card = None
        self.revealed = {}
        self.timer = TIMER_LIMIT
        self.timer_label = tk.Label(root, text=f"Time left: {self.timer}s", font=("Helvetica", 14))
        self.timer_label.grid(row=0, column=0, columnspan=4, pady=10)
        self.create_board()
        self.update_timer()

    def create_board(self):
        random.shuffle(CARD_VALUES)
        self.cards = CARD_VALUES.copy()
        for index, value in enumerate(self.cards):
            btn = tk.Button(self.root, text=" ", width=8, height=4,
                            command=lambda idx=index: self.reveal_card(idx))
            btn.grid(row=(index // 4) + 1, column=index % 4, padx=5, pady=5)
            self.buttons.append(btn)

    def reveal_card(self, index):
        if index in self.revealed:
            return
        btn = self.buttons[index]
        btn.config(text=self.cards[index], state="disabled")

        if self.first_card is None:
            self.first_card = index
        elif self.second_card is None:
            self.second_card = index
            self.root.after(500, self.check_match)

    def check_match(self):
        i, j = self.first_card, self.second_card
        if self.cards[i] == self.cards[j]:
            self.revealed[i] = True
            self.revealed[j] = True
        else:
            self.buttons[i].config(text=" ", state="normal")
            self.buttons[j].config(text=" ", state="normal")
        self.first_card = None
        self.second_card = None
        if len(self.revealed) == len(self.cards):
            self.end_game(win=True)

    def update_timer(self):
        self.timer -= 1
        self.timer_label.config(text=f"Time left: {self.timer}s")
        if self.timer > 0:
            self.root.after(1000, self.update_timer)
        else:
            self.end_game(win=False)

    def end_game(self, win):
        for btn in self.buttons:
            btn.config(state="disabled")
        msg = "Congratulations! You won!" if win else "Time's up! You lost!"
        messagebox.showinfo("Game Over", msg)


if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()
