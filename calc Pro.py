import tkinter as tk


class CalculatorGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("DHS Calculator - Tkinter")
        self.root.geometry("340x460")
        self.root.minsize(300, 400)
        self.root.configure(bg="#14171d")

        self.expression = ""
        self._build_ui()
        self._bind_keys()

    def _build_ui(self) -> None:
        display_frame = tk.Frame(self.root, bg="#14171d", padx=12, pady=14)
        display_frame.pack(fill="x")

        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Consolas", 26, "bold"),
            bg="#1e242d",
            fg="#f1f5f9",
            bd=0,
            justify="right",
            insertbackground="#38bdf8",
        )
        display.pack(fill="x", ipady=14, padx=4)

        grid_frame = tk.Frame(self.root, bg="#14171d", padx=10, pady=6)
        grid_frame.pack(fill="both", expand=True)

        buttons = [
            [("C", "#991b1b", "#fee2e2"), ("⌫", "#334155", "#f8fafc"), ("%", "#334155", "#f8fafc"), ("/", "#0284c7", "#ffffff")],
            [("7", "#1e293b", "#f8fafc"), ("8", "#1e293b", "#f8fafc"), ("9", "#1e293b", "#f8fafc"), ("*", "#0284c7", "#ffffff")],
            [("4", "#1e293b", "#f8fafc"), ("5", "#1e293b", "#f8fafc"), ("6", "#1e293b", "#f8fafc"), ("-", "#0284c7", "#ffffff")],
            [("1", "#1e293b", "#f8fafc"), ("2", "#1e293b", "#f8fafc"), ("3", "#1e293b", "#f8fafc"), ("+", "#0284c7", "#ffffff")],
            [("0", "#1e293b", "#f8fafc"), (".", "#1e293b", "#f8fafc"), ("**", "#334155", "#f8fafc"), ("=", "#16a34a", "#ffffff")],
        ]

        for r_idx, row in enumerate(buttons):
            grid_frame.rowconfigure(r_idx, weight=1)
            for c_idx, (label, bg, fg) in enumerate(row):
                grid_frame.columnconfigure(c_idx, weight=1)
                btn = tk.Button(
                    grid_frame,
                    text=label,
                    font=("Consolas", 15, "bold"),
                    bg=bg,
                    fg=fg,
                    activebackground="#475569",
                    activeforeground="#ffffff",
                    bd=0,
                    relief="flat",
                    cursor="hand2",
                    command=lambda val=label: self._on_button_click(val),
                )
                btn.grid(row=r_idx, column=c_idx, sticky="nsew", padx=4, pady=4)

    def _bind_keys(self) -> None:
        self.root.bind("<Key>", self._on_key_press)
        self.root.bind("<Return>", lambda _e: self._evaluate())
        self.root.bind("<BackSpace>", lambda _e: self._backspace())
        self.root.bind("<Escape>", lambda _e: self._clear())

    def _on_key_press(self, event: tk.Event) -> None:
        char = event.char
        if char in "0123456789+-*/.%":
            self._append(char)

    def _on_button_click(self, val: str) -> None:
        if val == "C":
            self._clear()
        elif val == "⌫":
            self._backspace()
        elif val == "=":
            self._evaluate()
        else:
            self._append(val)

    def _clear(self) -> None:
        self.expression = ""
        self.display_var.set("0")

    def _backspace(self) -> None:
        if not self.expression:
            return
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression if self.expression else "0")

    def _append(self, token: str) -> None:
        operators = {"+", "-", "*", "/", "%", "**"}
        if self.expression and self.expression[-1] in {"+", "-", "*", "/", "%"} and token in operators:
            if not (token == "-" and self.expression[-1] != "-"):
                return
        self.expression += token
        self.display_var.set(self.expression)

    def _evaluate(self) -> None:
        if not self.expression:
            return
        try:
            # تقييم تعبير حسابي محدود على الأرقام والرموز الحسابية فقط
            allowed = set("0123456789+-*/.%() ")
            if not set(self.expression).issubset(allowed):
                raise ValueError("Invalid characters")

            result = eval(self.expression, {"__builtins__": None}, {})
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 8)
            self.expression = str(result)
            self.display_var.set(self.expression)
        except ZeroDivisionError:
            self.expression = ""
            self.display_var.set("Div by 0")
        except Exception:
            self.expression = ""
            self.display_var.set("Error")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()
