import tkinter as tk

import customtkinter as ctk

from classes.base import Window
from classes.video_capture import VideoCapture

from config import VID_CAP_WIDTH, VID_CAP_HEIGHT

class MainMenuWindow(Window):

    TITLE = "主選單"
    WIDTH = 400
    HEIGHT = 230

    # Size of a button
    BUTTON_WIDTH = 130
    BUTTON_HEIGHT = 60

    # Space between buttons
    BUTTON_PAD_X = 15
    BUTTON_PAD_Y = int(BUTTON_PAD_X / 2)

    # Space between the bottom & the buttons
    BUTTON_PAD_Y = 10

    def __init__(self, master: tk.Tk) -> None:
        self.master = master

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        # self.__onWindowClosing() will be executed when the window is being closed / destroyed
        # This is needed because the video capture needs to be released
        master.protocol("WM_DELETE_WINDOW", self.__onWindowClosing)

        # Create it when launching the project
        # Avoid multiple creation (Waste of time)
        self.cap = VideoCapture(VID_CAP_WIDTH, VID_CAP_HEIGHT)

        self.label = ctk.CTkLabel(
            self.master, text="人臉辨識打卡系統",
            text_font=("Arial", 25)
        )
        self.label.pack(pady=(20, 0))

        self.__initButtons()
    
    def __initButtons(self):
        self.menuFrame = ctk.CTkFrame(
            self.master,
            fg_color=self.getBackgroundColor()
        )

        self.regWindowButton = ctk.CTkButton(
            self.menuFrame, text="登記",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__createRegisterWindow,
            text_font=("Arial", 15)
        )

        self.signInButton = ctk.CTkButton(
            self.menuFrame, text="打卡",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__createSignInWindow,
            text_font=("Arial", 15)
        )

        # Left side
        self.regWindowButton.grid(
            row=1, column=0,
            padx=(0, self.BUTTON_PAD_X),
            pady=(0, self.BUTTON_PAD_Y)
        )

        # Right side
        self.signInButton.grid(
            row=1, column=1,
            padx=(self.BUTTON_PAD_X, 0),
            pady=(0, self.BUTTON_PAD_Y)
        )

        # ----- Line 2

        self.adminWindowButton = ctk.CTkButton(
            self.menuFrame, text="Admin",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__createAdminMenuWindow,
            text_font=("Arial", 15)
        )

        self.exitButton = ctk.CTkButton(
            self.menuFrame, text="Exit",
            width=self.BUTTON_WIDTH, height=self.BUTTON_HEIGHT,
            command=self.__onExitButtonClicked,
            text_font=("Arial", 15)
        )

        self.adminWindowButton.grid(
            row=2, column=0,
            padx=(0, self.BUTTON_PAD_X)
        )

        self.exitButton.grid(
            row=2, column=1,
            padx=(self.BUTTON_PAD_X, 0)
        )

        self.menuFrame.pack(side=tk.BOTTOM, pady=self.BUTTON_PAD_Y)
    
    def __createAdminMenuWindow(self):
        
        # from classes.windows.admin import AdminMenuWindow
        # AdminMenuWindow(ctk.CTkToplevel(self.master)).start()

        from classes.windows.admin import PasswordWindow
        PasswordWindow(ctk.CTkToplevel(self.master)).start()

        # from classes.windows.admin import SessionsWindow
        # SessionsWindow(ctk.CTkToplevel(self.master)).start()
    
    def __onExitButtonClicked(self):
        self.__onWindowClosing()

    def __createRegisterWindow(self):
        from classes.windows import RegisterWindow
        RegisterWindow(ctk.CTkToplevel(self.master), self.cap).start()

    def __createSignInWindow(self):
        from classes.windows import SignInWindow
        SignInWindow(ctk.CTkToplevel(self.master), self.cap).start()
    
    def __onWindowClosing(self):
        # Release cap
        self.cap.release()

        # Destroy window
        self.master.destroy()