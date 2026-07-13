import random
import tkinter as tk
from tkinter import messagebox

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("猜數字遊戲（範圍縮小版）")
        self.root.resizable(False, False)

        self.target = random.randint(1, 100)
        self.low = 1
        self.high = 100
        self.attempts = 0

        tk.Label(root, text="猜數字遊戲（範圍縮小版）", font=("Arial", 16)).pack(pady=10)

        self.range_label = tk.Label(root, text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字", font=("Arial", 12))
        self.range_label.pack(pady=5)

        self.entry = tk.Entry(root, font=("Arial", 14), width=15, justify="center")
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        self.btn = tk.Button(root, text="猜測", font=("Arial", 12), command=self.check_guess)
        self.btn.pack(pady=5)

        self.result_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
        self.result_label.pack(pady=10)

        self.reset_btn = tk.Button(root, text="重新開始", font=("Arial", 12), command=self.reset_game)
        self.reset_btn.pack(pady=5)

        self.entry.focus()

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            messagebox.showwarning("輸入錯誤", "請輸入有效數字")
            self.entry.delete(0, tk.END)
            return

        if guess < self.low or guess > self.high:
            messagebox.showwarning("超出範圍", f"請輸入 {self.low} ~ {self.high} 之間的數字")
            self.entry.delete(0, tk.END)
            return

        self.attempts += 1

        if guess == self.target:
            messagebox.showinfo("恭喜", f"🎉 你猜中了！答案就是 {self.target}\n你總共猜了 {self.attempts} 次")
            self.result_label.config(text=f"🎉 猜中了！答案：{self.target}，共 {self.attempts} 次", fg="green")
            self.entry.config(state="disabled")
            self.btn.config(state="disabled")
        elif guess < self.target:
            self.low = guess + 1
            self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
            self.result_label.config(text=f"太小了！範圍縮小為 {self.low} ~ {self.high}", fg="red")
        else:
            self.high = guess - 1
            self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
            self.result_label.config(text=f"太大了！範圍縮小為 {self.low} ~ {self.high}", fg="red")

        self.entry.delete(0, tk.END)

    def reset_game(self):
        self.target = random.randint(1, 100)
        self.low = 1
        self.high = 100
        self.attempts = 0
        self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
        self.result_label.config(text="", fg="blue")
        self.entry.config(state="normal")
        self.btn.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGame(root)
    root.mainloop()
