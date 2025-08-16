import tkinter as tk

import customtkinter as ctk

from classes.base import Window

"""
    Might re-visit this class
    Currently not in use
"""

class AdminMenuWindow(Window):

    TITLE = "管理員選單"
    WIDTH = 400
    HEIGHT = 200

    # Size of a button
    BUTTON_WIDTH = 130
    BUTTON_HEIGHT = 60

    # Space between buttons
    BUTTON_PAD_X = 15
    BUTTON_PAD_Y = int(BUTTON_PAD_X / 2)

    def __init__(self, master):
        self.master = master
        super().__init__(master)

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")
    
        self.label = ctk.CTkLabel(
            self.master, text=self.TITLE,
            text_font=("Arial", 25)
        )
        self.label.pack(pady=(20, 0))

        self.__initButtons()

    def __initButtons(self):
        self.menuFrame = ctk.CTkFrame(
            self.master,
            fg_color=self.getBackgroundColor()
        )

        self.sessionsWindowButton = ctk.CTkButton(
            self.menuFrame, text="Sessions\nlist",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__createSessionsWindow,
            text_font=("Arial", 15)
        )

        self.studentsWindowButton = ctk.CTkButton(
            self.menuFrame, text="Students\nlist",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__createStudnetsWindow,
            text_font=("Arial", 15)
        )

        # Left side
        self.sessionsWindowButton.grid(
            row=1, column=0,
            padx=(0, self.BUTTON_PAD_X),
            pady=(0, self.BUTTON_PAD_Y)
        )

        # Right side
        self.studentsWindowButton.grid(
            row=1, column=1,
            padx=(self.BUTTON_PAD_X, 0),
            pady=(0, self.BUTTON_PAD_Y)
        )

        self.menuFrame.pack(side=tk.BOTTOM, pady=self.BUTTON_PAD_Y)
    
    def __createSessionsWindow(self):
        from classes.windows.admin import SessionsWindow
        SessionsWindow(ctk.CTkToplevel(self.master)).start()

    def __createStudnetsWindow(self):
        from classes.windows.admin import StudentsWindow
        StudentsWindow(ctk.CTkToplevel(self.master)).start()