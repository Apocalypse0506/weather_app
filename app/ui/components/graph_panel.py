# app/ui/components/graph_panel.py

from tkinter import ttk
from typing import List

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class GraphPanel(ttk.Frame):
    """
    Reusable graph panel for displaying weather trends.
    """

    def __init__(self, parent, title: str, ylabel: str, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.title = title
        self.ylabel = ylabel

        # Create matplotlib figure
        self.figure = Figure(figsize=(7, 3), dpi=100)
        self.ax = self.figure.add_subplot(111)

        self.ax.set_title(self.title)
        self.ax.set_ylabel(self.ylabel)
        self.ax.set_xlabel("Date")

        # Canvas for Tkinter
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def plot(self, dates: List[str], values: List[float]):
        """
        Plot the trend graph.
        """
        self.ax.clear()
        self.ax.plot(dates, values, marker="o")

        self.ax.set_title(self.title)
        self.ax.set_ylabel(self.ylabel)
        self.ax.set_xlabel("Date")

        self.ax.tick_params(axis="x", rotation=45)
        self.figure.tight_layout()

        self.canvas.draw()

    def clear(self):
        """
        Clear the graph.
        """
        self.ax.clear()
        self.canvas.draw()
