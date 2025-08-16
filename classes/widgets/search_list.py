import tkinter as tk

import customtkinter as ctk

from config import THEME_INDEX, APPEARENCE_MODE, DEFAULT_COLOR_THEME

class SearchList:

    PLACEHOLDER = "Search here"
    PLACEHOLDER_COLOR = "grey"
    DEFAULT_COLOR = None

    def __init__(self, master, initList=[], singleClickCallback=None, doubleClickCallback=None) -> None:
        
        # Required but idk why
        ctk.set_appearance_mode(APPEARENCE_MODE)
        ctk.set_default_color_theme(DEFAULT_COLOR_THEME)

        self.master = master

        self.frame = ctk.CTkFrame(self.master)

        self.frameForegroundColor = self.frame.fg_color[THEME_INDEX]
        self.frame.configure(
            bg_color=["#00FF00", self.frameForegroundColor],
            border_color=self.frameForegroundColor
        )

        # This doesn't work
        # self.frameBackgroundColor = self.frame.bg_color[THEME_COLOR_INDEX]

        self.dataList = initList

        self.listbox = tk.Listbox(
            self.frame,
            # justify="center",
            listvariable=tk.StringVar(value=initList),
            fg="#FFFFFF",
            bg=self.frameForegroundColor
        )
        
        self.scrollbar = tk.Scrollbar(
            self.frame,
            orient='vertical',
            command=self.listbox.yview
        )
        self.listbox['yscrollcommand'] = self.scrollbar.set

        # self.inputField = tk.Entry(self.master)
        self.inputField = ctk.CTkEntry(self.master)
        
        self.DEFAULT_COLOR = self.inputField.fg_color[THEME_INDEX]
        self.inputField.bind("<KeyRelease>", self.scanInput)

        self.inputField.bind("<FocusIn>", self.focusIn)
        self.inputField.bind("<FocusOut>", self.focusOut)

        self.singleClickCallback = singleClickCallback
        if (self.singleClickCallback != None):
            self.listbox.bind("<<ListboxSelect>>", self.singleClickCallback)

        self.doubleClickCallback = doubleClickCallback
        if (self.doubleClickCallback != None):
            self.listbox.bind("<Double-1>", self.doubleClickCallback)
        
        self.setPlaceholder()

        self.inputField.pack(fill=tk.X, expand=False)
        self.listbox.pack(fill=tk.BOTH, expand=True, pady=(5, 0))

        self.frame.pack(fill=tk.BOTH, side="right", expand=True)
    
    def setPlaceholder(self):
        self.inputField.insert(0, self.PLACEHOLDER)
        self.inputField.fg_color[THEME_INDEX] = self.PLACEHOLDER_COLOR

    def focusIn(self, *args):
        if (self.inputField.fg_color[THEME_INDEX] == self.PLACEHOLDER_COLOR):
            self.inputField.delete('0', 'end')
            self.inputField.fg_color[THEME_INDEX] = self.DEFAULT_COLOR

    def focusOut(self, *args):
        if not (self.inputField.get()):
            self.setPlaceholder()

    def updateDataList(self, newList: list):
        self.dataList = newList

    def updateList(self, newList: list):
        self.listbox.configure(listvariable=tk.StringVar(value=newList))
    
    def scanInput(self, event):
        s = event.widget.get()
        
        if (s == ""):
            data = self.dataList
        
        else:
            data = []
            for i in self.dataList:
                if (s in i):
                    data.append(i)
        
        self.updateList(data)

    def setDoubleClickCallback(self, callback):
        self.doubleClickCallback = callback
        self.listbox.bind("<Double-1>", callback)
    
    def setSingleClickCallback(self, callback):
        self.singleClickCallback = callback
        self.listbox.bind("<Double-1>", callback)