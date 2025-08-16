# This class is for displaying a student's info

import tkinter as tk

import customtkinter as ctk
from firebase_admin import db

from classes.base import Window
from classes.student import Student
from classes.session import Session
from classes.widgets import SearchList

from util.utils import formatSessionList, extractSessionID

"""
    Displays the info of specific student
"""

class StudentInfoWindow(Window):

    WIDTH = 500
    HEIGHT = 300

    def __init__(self, master, student: Student):
        
        super().__init__(master)

        self.student = student

        title = f"Student Info: {student.studentID} {student.name}"
        master.title(title)

        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        # Fetch sessions from database
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")
        
        self.attendedSessions = {}
        for id, session in self.sessions.items():
            if (student.studentID in Session(session).getAttendees()):
                self.attendedSessions[id] = session
        
        self.dataList = formatSessionList(self.attendedSessions)

        # Info label first (LEFT)
        self.infoText = ""
        self.__updateInfoText()
        self.__initInfoLabel()

        # Then search list (RIGHT)
        self.searchList = SearchList(
            master, self.dataList,
            None, self.__onSessionListDoubleClick
        )
        self.searchList.listbox.configure(justify="center")

    # --------------------------------------------------

    def __onSessionListDoubleClick(self, event):
        index = event.widget.curselection()[0]
        lineText = self.dataList[index]

        sessionID = extractSessionID(lineText)
        sessionInfo = self.sessions[sessionID]

        session = Session(sessionInfo)

        # For debugging
        # print(sessionInfo)
        # print(sessionID)

        # Create window with given session
        from classes.windows import SessionInfoWindow
        SessionInfoWindow(
            ctk.CTkToplevel(self.master), session
        ).start()

    # --------------------------------------------------
    
    def __initInfoLabel(self):
        self.labelFrame = ctk.CTkFrame(
            self.master,
            # width=int(self.WIDTH * 0.2)
        )

        self.label = ctk.CTkLabel(
            self.labelFrame,
            text=self.infoText,
            justify="left",
        )

        self.label.pack(
            fill=tk.Y,
            expand=True
        )

        self.labelFrame.pack(
            fill=tk.BOTH,
            expand=True,
            side="left",
            # padx=50
        )
    
    def __updateInfoText(self, configLabel=False):

        self.infoText = f"""
        學號: {self.student.studentID}
        姓名: {self.student.name}

        出席次數: {len(self.attendedSessions)} / {len(self.sessions)}
        出席率: {100 * (len(self.attendedSessions) / len(self.sessions)):.0f} %
        """

        if (configLabel):
            self.label.configure(text=self.infoText)