
import tkinter as tk
from tkinter import messagebox

from gui.home_page import HomePage
from gui.algorithm_page import AlgorithmPage


class CryptoLabApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("CryptoLab")
        self.geometry("1100x750")
        self.minsize(900, 650)
        self.configure(bg="#0D1117")

        self.current_page = None

        self.show_home()

    def clear_page(self):
        if self.current_page is not None:
            self.current_page.destroy()

    def show_home(self):
        self.clear_page()

        self.current_page = HomePage(
            self,
            open_algorithm=self.show_algorithm
        )

        self.current_page.pack(fill="both", expand=True)

    def show_algorithm(self, algorithm_name):
        print("Clicked:", algorithm_name)

        try:
            next_page = AlgorithmPage(
                self,
                algorithm_name=algorithm_name,
                go_home=self.show_home
            )
        except Exception as error:
            messagebox.showerror(
                "Unable to open algorithm",
                f"Could not open {algorithm_name}.\n\n{error}",
                parent=self
            )
            return

        previous_page = self.current_page
        if previous_page is not None:
            previous_page.destroy()

        self.current_page = next_page
        self.current_page.pack(fill="both", expand=True)