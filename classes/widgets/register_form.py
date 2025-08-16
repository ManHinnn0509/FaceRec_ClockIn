import tkinter as tk

import customtkinter as ctk

class RegisterForm:
    
    # Size of a button
    BUTTON_HEIGHT = 30

    TEXT_CAPTURE = "拍照"
    TEXT_RESUME = "再拍一次"

    TEXT_NEXT_STEP = "登記"

    def __init__(self, master) -> None:
        self.master = master

        # Frame
        self.formFrame = ctk.CTkFrame(
            self.master,
            width=150
        )
        
        # Input (Student ID)
        self.idHint = ctk.CTkLabel(
            self.formFrame, text="Student ID: ",
            width=50
        )
        self.idInput = ctk.CTkEntry(
            self.formFrame
        )

        self.idHint.grid(column=0, row=0)
        self.idInput.grid(column=1, row=0)

        # Input (Name)
        self.nameHint = ctk.CTkLabel(
            self.formFrame, text="Name: ",
            width=50
        )
        self.nameInput = ctk.CTkEntry(
            self.formFrame
        )

        self.nameHint.grid(column=0, row=1)
        self.nameInput.grid(column=1, row=1)

        # Buttons
        fillX = "ew"

        self.captureButton = ctk.CTkButton(
            self.formFrame, text=self.TEXT_CAPTURE,
            height=self.BUTTON_HEIGHT
        )

        self.nextStepButton = ctk.CTkButton(
            self.formFrame, text=self.TEXT_NEXT_STEP,
           height=self.BUTTON_HEIGHT
        )

        self.captureButton.grid(column=0, row=2, pady=(5, 0), sticky=fillX, columnspan=2)
        self.nextStepButton.grid(column=0, row=3, pady=(5, 0), sticky=fillX, columnspan=2)

        self.formFrame.pack(
            fill=tk.Y,
            pady=(150, 0)
            # side="right",
            # padx=(0, 5),
            # ipady=10
        )