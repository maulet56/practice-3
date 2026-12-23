import tkinter as tk
from tkinter import messagebox
from scoreboard import Scoreboard


class ScoreboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ойын ұпайлары")
        self.root.geometry("460x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.board = Scoreboard()
        self.board.add_points("Ali", 120)
        self.board.add_points("Dana", 250)
        self.board.add_points("Arman", -30)
        self.board.add_points("Aruzhan", 180)
        self.board.add_points("Timur", 250)

        self.build_ui()
        self.refresh_list()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="Ойын ұпайларының рейтингі",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title.pack(pady=(18, 12))

        form = tk.Frame(self.root, bg="#1e1e2e")
        form.pack(pady=6, padx=24, fill="x")

        tk.Label(
            form,
            text="Ойыншы аты:",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#bac2de",
        ).grid(row=0, column=0, sticky="w", pady=4)

        self.name_entry = tk.Entry(
            form,
            font=("Segoe UI", 11),
            bg="#313244",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            relief="flat",
        )
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=4, ipady=4)

        tk.Label(
            form,
            text="Ұпай саны:",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#bac2de",
        ).grid(row=1, column=0, sticky="w", pady=4)

        self.points_entry = tk.Entry(
            form,
            font=("Segoe UI", 11),
            bg="#313244",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            relief="flat",
        )
        self.points_entry.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4, ipady=4)

        form.columnconfigure(1, weight=1)

        buttons = tk.Frame(self.root, bg="#1e1e2e")
        buttons.pack(pady=14)

        tk.Button(
            buttons,
            text="Ұпай қосу",
            font=("Segoe UI", 10, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            activebackground="#b4befe",
            relief="flat",
            padx=16,
            pady=7,
            cursor="hand2",
            command=self.on_add,
        ).grid(row=0, column=0, padx=6)

        tk.Button(
            buttons,
            text="Тазалау",
            font=("Segoe UI", 10, "bold"),
            bg="#f38ba8",
            fg="#11111b",
            activebackground="#eba0ac",
            relief="flat",
            padx=16,
            pady=7,
            cursor="hand2",
            command=self.on_clear,
        ).grid(row=0, column=1, padx=6)

        self.listbox = tk.Listbox(
            self.root,
            font=("Consolas", 12),
            bg="#181825",
            fg="#a6e3a1",
            selectbackground="#45475a",
            selectforeground="#cdd6f4",
            relief="flat",
            highlightthickness=0,
            bd=0,
            height=11,
        )
        self.listbox.pack(padx=24, pady=(4, 10), fill="both", expand=True)

        self.status_label = tk.Label(
            self.root,
            text="Теріс ұпай автоматты түрде 0-ге теңестіріледі",
            font=("Segoe UI", 9),
            bg="#1e1e2e",
            fg="#6c7086",
        )
        self.status_label.pack(pady=(0, 12))

    def on_add(self):
        name = self.name_entry.get().strip()
        raw_points = self.points_entry.get().strip()

        if not name:
            messagebox.showwarning("Қате", "Ойыншы атын енгізіңіз.")
            return

        try:
            points = int(raw_points)
        except ValueError:
            messagebox.showwarning("Қате", "Ұпай саны бүтін сан болуы керек.")
            return

        self.board.add_points(name, points)
        self.name_entry.delete(0, tk.END)
        self.points_entry.delete(0, tk.END)
        self.refresh_list()

    def on_clear(self):
        self.board.players.clear()
        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for place, (name, score) in enumerate(self.board.top_players(10), start=1):
            self.listbox.insert(tk.END, f" {place}. {name:<15} {score}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ScoreboardApp(root)
    root.mainloop()
