import tkinter as tk
from tkinter import messagebox

from gui.algorithm_adapters import get_algorithm_spec, run_algorithm


class AlgorithmPage(tk.Frame):
    def __init__(self, parent, algorithm_name, go_home):
        super().__init__(parent, bg="#0D1117")

        self.algorithm_name = algorithm_name
        self.go_home = go_home
        self.spec = get_algorithm_spec(algorithm_name)
        self.key_entries = {}

        self.create_widgets()

    def create_widgets(self):
        header = tk.Frame(self, bg="#0D1117")
        header.pack(fill="x", padx=40, pady=(24, 10))

        tk.Button(
            header,
            text="< Back to Home",
            command=self.go_home,
            bg="#21262D",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w")

        tk.Label(
            header,
            text=self.algorithm_name,
            font=("Arial", 25, "bold"),
            fg="#00C8FB",
            bg="#0D1117"
        ).pack(anchor="w", pady=(16, 3))

        tk.Label(
            header,
            text=f"{self.spec.category}  |  Encrypt and decrypt your message",
            font=("Arial", 12),
            fg="#AAB4C3",
            bg="#0D1117"
        ).pack(anchor="w")

        form = tk.Frame(self, bg="#161B22")
        form.pack(fill="both", expand=True, padx=40, pady=(10, 25))

        tk.Label(
            form,
            text="Input Text",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#161B22"
        ).pack(anchor="w", padx=20, pady=(16, 6))

        self.input_text = tk.Text(
            form,
            height=4,
            font=("Arial", 12),
            bg="#0D1117",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.input_text.pack(fill="x", padx=20)

        for field in self.spec.fields:
            tk.Label(
                form,
                text=field.label,
                font=("Arial", 11, "bold"),
                fg="white",
                bg="#161B22"
            ).pack(anchor="w", padx=20, pady=(10, 5))

            entry = tk.Entry(
                form,
                font=("Arial", 12),
                bg="#0D1117",
                fg="white",
                insertbackground="white",
                relief="flat"
            )
            entry.insert(0, field.default)
            entry.pack(fill="x", padx=20, ipady=7)
            self.key_entries[field.name] = entry

        if self.spec.note:
            tk.Label(
                form,
                text=self.spec.note,
                font=("Arial", 9),
                fg="#AAB4C3",
                bg="#161B22",
                wraplength=950,
                justify="left"
            ).pack(anchor="w", padx=20, pady=(8, 0))

        buttons = tk.Frame(form, bg="#161B22")
        buttons.pack(pady=(15, 12))

        tk.Button(
            buttons,
            text="Encrypt",
            width=13,
            bg="#00C8FB",
            fg="#0D1117",
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            command=lambda: self.run_operation("encrypt")
        ).pack(side="left", padx=8)

        tk.Button(
            buttons,
            text="Decrypt",
            width=13,
            bg="#A855F7",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            command=lambda: self.run_operation("decrypt")
        ).pack(side="left", padx=8)

        tk.Button(
            buttons,
            text="Copy Result",
            width=13,
            bg="#21262D",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.copy_result
        ).pack(side="left", padx=8)

        tk.Button(
            buttons,
            text="Clear",
            width=10,
            bg="#21262D",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.clear
        ).pack(side="left", padx=8)

        tk.Label(
            form,
            text="Result",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#161B22"
        ).pack(anchor="w", padx=20, pady=(0, 6))

        self.result_text = tk.Text(
            form,
            height=4,
            font=("Arial", 12),
            bg="#0D1117",
            fg="#00C8FB",
            relief="flat",
            state="disabled"
        )
        self.result_text.pack(fill="both", expand=True, padx=20, pady=(0, 16))

    def show_result(self, result):
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", str(result))
        self.result_text.config(state="disabled")

    def run_operation(self, operation):
        text = self.input_text.get("1.0", "end-1c")
        values = {name: entry.get() for name, entry in self.key_entries.items()}
        try:
            result = run_algorithm(self.algorithm_name, operation, text, values)
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error), parent=self)
            return
        self.show_result(result)

    def copy_result(self):
        result = self.result_text.get("1.0", "end-1c")
        if not result:
            messagebox.showerror("Nothing to copy", "There is no result to copy.", parent=self)
            return
        self.clipboard_clear()
        self.clipboard_append(result)

    def clear(self):
        self.input_text.delete("1.0", "end")
        self.show_result("")
        if self.key_entries:
            next(iter(self.key_entries.values())).focus_set()
