import random
import tkinter as tk
from tkinter import messagebox

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("猜數字遊戲")
        self.root.geometry("400x480")
        self.root.configure(bg="#2b2b2b")
        self.root.resizable(False, False)

        self.target = random.randint(1, 100)
        self.low = 1
        self.high = 100
        self.attempts = 0

        self.colors = {
            "bg": "#2b2b2b",
            "fg": "#f0f0f0",
            "accent": "#ff6b6b",
            "success": "#51cf66",
            "info": "#74c0fc",
            "warning": "#ffd43b",
            "card": "#3d3d3d",
        }

        self.root.configure(bg=self.colors["bg"])

        tk.Label(
            root, text="🎯 猜數字遊戲", font=("Arial", 22, "bold"),
            bg=self.colors["bg"], fg=self.colors["accent"]
        ).pack(pady=(25, 5))

        tk.Label(
            root, text="範圍縮小版", font=("Arial", 12),
            bg=self.colors["bg"], fg=self.colors["info"]
        ).pack(pady=(0, 15))

        card = tk.Frame(root, bg=self.colors["card"], padx=20, pady=20, relief="flat", bd=0)
        card.pack(pady=10, padx=30, fill="x")
        card.configure(highlightbackground="#555", highlightthickness=1, highlightcolor="#555")

        self.range_label = tk.Label(
            card, text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字",
            font=("Arial", 13), bg=self.colors["card"], fg=self.colors["fg"]
        )
        self.range_label.pack(pady=(0, 12))

        self.entry = tk.Entry(
            card, font=("Arial", 18), width=8, justify="center",
            bg="#555", fg=self.colors["fg"], relief="flat", bd=5
        )
        self.entry.pack(pady=(0, 12), ipady=5)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        self.btn = tk.Button(
            card, text="猜 測", font=("Arial", 14, "bold"), width=10,
            bg=self.colors["accent"], fg="white", activebackground="#ff5252",
            activeforeground="white", relief="flat", bd=0, cursor="hand2",
            command=self.check_guess
        )
        self.btn.pack(pady=(0, 5), ipady=3)

        self.result_label = tk.Label(
            root, text="", font=("Arial", 13), bg=self.colors["bg"], fg=self.colors["fg"]
        )
        self.result_label.pack(pady=(15, 5))

        self.attempt_label = tk.Label(
            root, text="", font=("Arial", 11), bg=self.colors["bg"], fg="#aaa"
        )
        self.attempt_label.pack(pady=(0, 10))

        self.reset_btn = tk.Button(
            root, text="🔄 重新開始", font=("Arial", 12),
            bg=self.colors["card"], fg=self.colors["info"], activebackground="#555",
            activeforeground=self.colors["info"], relief="flat", bd=0, cursor="hand2",
            command=self.reset_game
        )
        self.reset_btn.pack(pady=(5, 20), ipady=2)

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
            messagebox.showinfo("🎉 恭喜", f"你猜中了！答案就是 {self.target}\n總共猜了 {self.attempts} 次")
            self.result_label.config(
                text=f"🎉 猜中了！答案：{self.target}",
                fg=self.colors["success"], font=("Arial", 16, "bold")
            )
            self.attempt_label.config(text=f"總共猜了 {self.attempts} 次", fg=self.colors["success"])
            self.entry.config(state="disabled", bg="#444")
            self.btn.config(state="disabled", bg="#555")
        elif guess < self.target:
            self.low = guess + 1
            self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
            self.result_label.config(text=f"⬆️ 太小了！範圍縮小為 {self.low} ~ {self.high}", fg=self.colors["warning"])
            self.attempt_label.config(text=f"第 {self.attempts} 次猜測", fg="#aaa")
        else:
            self.high = guess - 1
            self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
            self.result_label.config(text=f"⬇️ 太大了！範圍縮小為 {self.low} ~ {self.high}", fg=self.colors["warning"])
            self.attempt_label.config(text=f"第 {self.attempts} 次猜測", fg="#aaa")

        self.entry.delete(0, tk.END)

    def reset_game(self):
        self.target = random.randint(1, 100)
        self.low = 1
        self.high = 100
        self.attempts = 0
        self.range_label.config(text=f"請猜一個介於 {self.low} ~ {self.high} 之間的數字")
        self.result_label.config(text="", font=("Arial", 13))
        self.attempt_label.config(text="")
        self.entry.config(state="normal", bg="#555")
        self.btn.config(state="normal", bg=self.colors["accent"])
        self.entry.delete(0, tk.END)
        self.entry.focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGame(root)
    root.mainloop()
