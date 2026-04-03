from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from calculator_engine import evaluate_expression


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x560")
        self.root.minsize(380, 520)
        self.root.configure(bg="#b0bec5")

        self.colors = {
            "bg": "#b0bec5",
            "panel": "#e8ecef",
            "shadow": "#7b8b99",
            "display": "#f8fbff",
            "number": "#f5f6fa",
            "operator": "#74b9ff",
            "equals": "#00b894",
            "clear": "#ff7675",
            "utility": "#dfe6e9",
            "text": "#1f2933",
        }

        self.expression_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Type an expression like 1+2 and press Enter or =")

        self._build_ui()

    def _build_ui(self) -> None:
        shadow_frame = tk.Frame(self.root, bg=self.colors["shadow"])
        shadow_frame.pack(fill="both", expand=True, padx=14, pady=14)

        main_frame = tk.Frame(shadow_frame, bg=self.colors["panel"], bd=4, relief="ridge")
        main_frame.pack(fill="both", expand=True, padx=(0, 4), pady=(0, 4))

        tk.Label(
            main_frame,
            text="3D Python Calculator",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w", padx=12, pady=(12, 4))

        tk.Label(
            main_frame,
            text="Expression",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", padx=12)

        display_shell = tk.Frame(main_frame, bg="#90a4ae", bd=4, relief="sunken")
        display_shell.pack(fill="x", padx=12, pady=(4, 10))

        entry = tk.Entry(
            display_shell,
            textvariable=self.expression_var,
            font=("Segoe UI", 18, "bold"),
            justify="right",
            bd=0,
            relief="flat",
            bg=self.colors["display"],
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
        )
        entry.pack(fill="x", ipadx=8, ipady=12)
        entry.focus()
        entry.bind("<Return>", self._evaluate_event)

        tk.Label(
            main_frame,
            textvariable=self.status_var,
            bg=self.colors["panel"],
            fg="#1f4e79",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=12, pady=(0, 10))

        buttons_frame = tk.Frame(main_frame, bg=self.colors["panel"])
        buttons_frame.pack(fill="x", padx=8)

        button_rows = [
            [("7", "number"), ("8", "number"), ("9", "number"), ("/", "operator")],
            [("4", "number"), ("5", "number"), ("6", "number"), ("*", "operator")],
            [("1", "number"), ("2", "number"), ("3", "number"), ("-", "operator")],
            [("0", "number"), (".", "number"), ("(", "utility"), (")", "utility")],
        ]

        for row_index, row in enumerate(button_rows):
            for col_index, (value, role) in enumerate(row):
                self._create_button(
                    buttons_frame,
                    text=value,
                    command=lambda item=value: self._append_text(item),
                    bg=self.colors[role],
                ).grid(row=row_index, column=col_index, sticky="nsew", padx=5, pady=5)

        action_row = len(button_rows)
        self._create_button(
            buttons_frame,
            text="+",
            command=lambda: self._append_text("+"),
            bg=self.colors["operator"],
        ).grid(row=action_row, column=0, sticky="nsew", padx=5, pady=5)
        self._create_button(
            buttons_frame,
            text="⌫",
            command=self._backspace,
            bg=self.colors["utility"],
        ).grid(row=action_row, column=1, sticky="nsew", padx=5, pady=5)
        self._create_button(
            buttons_frame,
            text="Clear",
            command=self._clear_input,
            bg=self.colors["clear"],
            fg="white",
        ).grid(row=action_row, column=2, sticky="nsew", padx=5, pady=5)
        self._create_button(
            buttons_frame,
            text="=",
            command=self._evaluate,
            bg=self.colors["equals"],
            fg="white",
        ).grid(row=action_row, column=3, sticky="nsew", padx=5, pady=5)

        for index in range(4):
            buttons_frame.columnconfigure(index, weight=1)
        for index in range(action_row + 1):
            buttons_frame.rowconfigure(index, weight=1)

        history_frame = tk.Frame(main_frame, bg=self.colors["panel"], bd=3, relief="groove")
        history_frame.pack(fill="both", expand=True, padx=12, pady=(14, 12))

        history_header = tk.Frame(history_frame, bg=self.colors["panel"])
        history_header.pack(fill="x", padx=8, pady=(8, 4))
        tk.Label(
            history_header,
            text="History",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")
        self._create_button(
            history_header,
            text="Clear History",
            command=self._clear_history,
            bg=self.colors["utility"],
        ).pack(side="right")

        list_shell = tk.Frame(history_frame, bg="#90a4ae", bd=3, relief="sunken")
        list_shell.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        self.history_list = tk.Listbox(
            list_shell,
            height=10,
            font=("Consolas", 11),
            bd=0,
            relief="flat",
            bg="#f7fbff",
            fg=self.colors["text"],
            selectbackground="#b2bec3",
        )
        self.history_list.pack(fill="both", expand=True, padx=2, pady=2)

    def _create_button(
        self,
        parent: tk.Misc,
        text: str,
        command,
        *,
        bg: str,
        fg: str | None = None,
    ) -> tk.Button:
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg or self.colors["text"],
            activebackground=self._darken_color(bg),
            activeforeground=fg or self.colors["text"],
            relief="raised",
            bd=4,
            font=("Segoe UI", 11, "bold"),
            padx=6,
            pady=10,
            cursor="hand2",
        )
        button.bind("<ButtonPress-1>", lambda _event, btn=button: btn.config(relief="sunken"))
        button.bind("<ButtonRelease-1>", lambda _event, btn=button: btn.config(relief="raised"))
        return button

    @staticmethod
    def _darken_color(color: str, factor: float = 0.88) -> str:
        color = color.lstrip("#")
        if len(color) != 6:
            return f"#{color}"

        channels = [int(color[index:index + 2], 16) for index in (0, 2, 4)]
        darker = [max(0, min(255, int(channel * factor))) for channel in channels]
        return "#" + "".join(f"{value:02x}" for value in darker)

    def _append_text(self, value: str) -> None:
        self.expression_var.set(self.expression_var.get() + value)

    def _backspace(self) -> None:
        current = self.expression_var.get()
        self.expression_var.set(current[:-1])

    def _clear_input(self) -> None:
        self.expression_var.set("")
        self.status_var.set("Input cleared.")

    def _clear_history(self) -> None:
        self.history_list.delete(0, tk.END)
        self.status_var.set("History cleared.")

    def _evaluate_event(self, _event: tk.Event) -> None:
        self._evaluate()

    def _evaluate(self) -> None:
        expression = self.expression_var.get()

        try:
            result = evaluate_expression(expression)
        except ZeroDivisionError:
            self.status_var.set("Cannot divide by zero.")
            messagebox.showerror("Math error", "Cannot divide by zero.")
            return
        except ValueError as exc:
            self.status_var.set(str(exc))
            messagebox.showerror("Invalid input", str(exc))
            return

        history_entry = f"{expression.strip()} = {result}"
        self.history_list.insert(0, history_entry)
        self.expression_var.set(str(result))
        self.status_var.set("Calculation complete.")


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
