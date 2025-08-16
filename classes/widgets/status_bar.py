import tkinter as tk

import customtkinter as ctk

class StatusBar:
    
    def __init__(self, master, initText="", side=tk.BOTTOM) -> None:
        self.master = master

        # Status bar
        text = tk.StringVar()
        text.set(initText)
        self.text = text

        statusBar = ctk.CTkLabel(
            self.master,
            textvariable=self.text,
            relief=tk.SUNKEN
        )
        self.statusBar = statusBar

        self.statusBar.pack(side=side, fill=tk.X)
    
    def setText(self, newText: str):
        self.text.set(newText)