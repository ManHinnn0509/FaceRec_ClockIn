import tkinter as tk
from tkinter import messagebox
from os import getenv

import customtkinter as ctk

from classes.base import Window

class PasswordWindow(Window):

    TITLE = "請輸入密碼"
    WIDTH = 400
    HEIGHT = 200

    # Size of a button
    BUTTON_WIDTH = 130
    BUTTON_HEIGHT = 60

    # Space between buttons
    BUTTON_PAD_X = 15
    BUTTON_PAD_Y = int(BUTTON_PAD_X / 2)

    def __init__(self, master):
        super().__init__(master)

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        self.label = ctk.CTkLabel(
            self.master, text="請輸入管理員密碼",
            text_font=("Arial", 20)
        )

        self.entry = ctk.CTkEntry(
            self.master,
            placeholder_text="在這裡輸入密碼",
            width=250,
            show="*"
        )

        self.btnFrame = ctk.CTkFrame(
            self.master,
            fg_color=self.getBackgroundColor()
        )

        self.confirmButton = ctk.CTkButton(
            self.btnFrame,
            text="確認",
            command=self.__confirm
        )

        self.cancelButton = ctk.CTkButton(
            self.btnFrame,
            text="取消",
            command=self.__exit
        )

        self.label.pack(pady=(15, 0))
        self.entry.pack(pady=(15, 0))

        self.confirmButton.grid(
            row=0, column=0,
            padx=(0, 10)
        )

        self.cancelButton.grid(
            row=0, column=1,
            padx=(10, 0)
        )

        self.btnFrame.pack(pady=(20, 0))
    
    def __confirm(self, event=None):
        s = self.entry.get()
        adminPW = getenv("ADMIN_PASSWORD")

        if (s != adminPW):
            messagebox.showerror("Error", "密碼錯誤")
            self.master.focus_force()

        else:
            self.master.withdraw()

            from classes.windows.admin.admin_menu_window import AdminMenuWindow
            AdminMenuWindow(ctk.CTkToplevel(self.master)).start()
    
    def __exit(self, event=None):
        self.master.destroy()
    
    def __focusIn(self, event=None):
        self.entry.configure(show="")
    
    def __focusOut(self, event=None):
        self.entry.configure(show="*")