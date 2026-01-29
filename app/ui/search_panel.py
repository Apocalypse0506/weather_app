"""
Search panel UI.
Handles city input and triggers weather search.
"""

import tkinter as tk
from tkinter import messagebox


class SearchPanel(tk.Frame):
    """
    UI panel for city search input.
    """

    def __init__(self, parent, on_search):
        """
        :param parent: parent Tk widget
        :param on_search: callback function(city_name: str)
        """
        super().__init__(parent)
        self.on_search = on_search
        self._build_widgets()

    def _build_widgets(self):
        """
        Create and arrange widgets.
        """
        self.city_label = tk.Label(self, text="Enter City:")
        self.city_label.pack(side=tk.LEFT, padx=(0, 5))

        self.city_entry = tk.Entry(self, width=30)
        self.city_entry.pack(side=tk.LEFT, padx=(0, 10))

        self.search_button = tk.Button(
            self,
            text="Get Weather",
            command=self._on_search,
        )
        self.search_button.pack(side=tk.LEFT)

        # Allow pressing Enter to search
        self.city_entry.bind("<Return>", lambda event: self._on_search())

    def _on_search(self):
        """
        Handle search button click.
        """
        city_name = self.city_entry.get().strip()

        if not city_name:
            messagebox.showwarning(
                "Input Error",
                "Please enter a city name."
            )
            return

        # Delegate work to MainWindow
        self.on_search(city_name)
