import tkinter as tk

import customtkinter as ctk

from config import APPEARENCE_MODE, DEFAULT_COLOR_THEME, LISTBOX_BACKGROUND_COLOR

"""
    A widget class for displaying signed in students in a session (SignInWindow)
"""

class SessionStudentList:

    def __init__(self, master, initList=[]) -> None:

        # Required but idk why
        ctk.set_appearance_mode(APPEARENCE_MODE)
        ctk.set_default_color_theme(DEFAULT_COLOR_THEME)

        self.master = master

        self.frame = ctk.CTkFrame(self.master)

        self.listbox = tk.Listbox(
            self.frame,
            justify="center",
            listvariable=tk.StringVar(value=initList),
            bg=LISTBOX_BACKGROUND_COLOR,
            fg="#ffffff"
        )
        
        self.scrollbar = tk.Scrollbar(
            self.frame,
            orient='vertical',
            command=self.listbox.yview
        )
        self.listbox['yscrollcommand'] = self.scrollbar.set

        self.listbox.pack(fill=tk.BOTH, expand=True)
        self.frame.pack(fill=tk.BOTH, side="right", expand=True)

    def updateList(self, newList: list):
        self.listbox.configure(listvariable=tk.StringVar(value=newList))