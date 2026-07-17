import tkinter as tk


class MiniCalculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculatrice de Poche")
        master.configure(bg="#263238")

        self.screen = tk.Entry(
            master, width=16, font=("Consolas", 22),
            justify="right", bd=0, relief="flat",
            bg="#1e1e1e", fg="#00e676", insertbackground="white"
        )
        self.screen.grid(row=0, column=0, columnspan=4, padx=14, pady=(14, 18), ipady=12, sticky="we")

        for i in range(4):
            master.grid_columnconfigure(i, weight=1, uniform="col")

        op_row = ["/", "*", "-", "+"]
        for c, symbol in enumerate(op_row):
            self._build_key(symbol, row=1, col=c)

        digit_pad = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
        ]
        for r, row_values in enumerate(digit_pad, start=2):
            for c, symbol in enumerate(row_values):
                self._build_key(symbol, row=r, col=c)

        self._build_key("C", row=5, col=0, is_clear=True)
        self._build_key("0", row=5, col=1)
        self._build_key(".", row=5, col=2)
        self._build_key("=", row=5, col=3)

    def _build_key(self, symbol, row, col, is_clear=False):
        if is_clear:
            action = self.reset_screen
            bg, fg = "#d32f2f", "white"
        elif symbol == "=":
            action = self.evaluate_expression
            bg, fg = "#00c853", "white"
        elif symbol in {"/", "*", "-", "+"}:
            action = lambda s=symbol: self.push_char(s)
            bg, fg = "#ff9800", "white"
        else:
            action = lambda s=symbol: self.push_char(s)
            bg, fg = "#37474f", "white"

        key = tk.Button(
            self.master, text=symbol, font=("Segoe UI", 14, "bold"),
            bd=0, relief="flat", bg=bg, fg=fg,
            activebackground="#546e7a", cursor="hand2",
            command=action
        )
        key.grid(row=row, column=col, padx=8, pady=8, ipadx=10, ipady=14, sticky="nsew")

    def push_char(self, char):
        self.screen.insert(tk.END, char)

    def reset_screen(self):
        self.screen.delete(0, tk.END)

    def evaluate_expression(self):
        expression = self.screen.get()
        try:
            outcome = eval(expression)
            self._show(outcome)
        except ZeroDivisionError:
            self._show("Division par 0")
        except (SyntaxError, NameError, TypeError):
            self._show("Entrée invalide")

    def _show(self, value):
        self.screen.delete(0, tk.END)
        self.screen.insert(tk.END, str(value))


def main():
    root = tk.Tk()
    MiniCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()