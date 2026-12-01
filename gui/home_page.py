
import tkinter as tk


class HomePage(tk.Frame):
    def __init__(self, parent, open_algorithm):
        super().__init__(parent, bg="#0D1117")

        self.open_algorithm = open_algorithm

        algorithms = [
            ("Caesar Cipher", "Classical"),
            ("Multiplicative Cipher", "Classical"),
            ("Affine Cipher", "Classical"),
            ("Playfair Cipher", "Classical"),
            ("Hill Cipher", "Classical"),
            ("Vigenere Cipher", "Classical"),
            ("Autokey Cipher", "Classical"),
            ("Vernam Cipher", "Classical"),
            ("Rail Fence Cipher", "Transposition"),
            ("Columnar Transposition", "Transposition"),
            ("Double Columnar", "Transposition"),
            ("RSA", "Modern"),
            ("DNA Encryption", "Special")
        ]

        header = tk.Frame(self, bg="#0D1117")
        header.pack(fill="x", padx=40, pady=(35, 20))

        tk.Label(
            header,
            text="CryptoLab",
            font=("Arial", 30, "bold"),
            fg="#00C8FB",
            bg="#0D1117"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Explore the world of cryptography",
            font=("Arial", 13),
            fg="#AAB4C3",
            bg="#0D1117"
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            self,
            text="Encryption Algorithms",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#0D1117"
        ).pack(anchor="w", padx=40, pady=(15, 20))

        container = tk.Frame(self, bg="#0D1117")
        container.pack(fill="both", expand=True, padx=40, pady=(0, 30))

        for index, (name, category) in enumerate(algorithms):
            row = index // 3
            column = index % 3

            card = tk.Frame(
                container,
                bg="#161B22",
                highlightbackground="#30363D",
                highlightthickness=1
            )

            card.grid(
                row=row,
                column=column,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            tk.Button(
                card,
                text=name,
                font=("Arial", 12, "bold"),
                fg="white",
                bg="#161B22",
                activebackground="#161B22",
                activeforeground="#00C8FB",
                relief="flat",
                bd=0,
                anchor="w",
                wraplength=200,
                cursor="hand2",
                command=lambda algorithm=name: self.open_algorithm(algorithm)
            ).pack(anchor="w", fill="x", padx=15, pady=(18, 5))

            tk.Label(
                card,
                text=category,
                font=("Arial", 9),
                fg="#00C8FB",
                bg="#161B22"
            ).pack(anchor="w", padx=15)

            tk.Button(
                card,
                text="Open Algorithm",
                font=("Arial", 10, "bold"),
                bg="#00C8FB",
                fg="#0D1117",
                activebackground="#009FC8",
                relief="flat",
                cursor="hand2",
               command= lambda algorithm=name: self.open_algorithm(algorithm)
            ).pack(fill="x", padx=15, pady=15)

        for column in range(3):
            container.grid_columnconfigure(column, weight=1)

        for row in range(5):
            container.grid_rowconfigure(row, weight=1)
