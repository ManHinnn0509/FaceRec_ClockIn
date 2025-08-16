from config import DARK_THEME_INDEX, LIGHT_THEME_INDEX, LIGHT_THEME

class Window:
    def __init__(self, master):
        self.master = master

        # https://github.com/TomSchimansky/CustomTkinter/issues/469
        # master.resizable(False, False)
    
    def start(self):
        self.master.mainloop()

    def getBackgroundColor(self):
        """
            Get background color depends on current theme color
        """
        colors = self.master.fg_color
        return colors[DARK_THEME_INDEX] if not (LIGHT_THEME) else colors[LIGHT_THEME_INDEX]
    
    def pickBackgroundColor(self, dark=True):
        """
            Choose to get the light / dark theme background color
        """
        colors = self.master.fg_color
        return colors[DARK_THEME_INDEX] if (dark) else colors[LIGHT_THEME_INDEX]