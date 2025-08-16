
import tkinter as tk
from datetime import timedelta

import customtkinter as ctk
from firebase_admin import db

from classes.base import Window
from classes.session import Session
from classes.student import Student
from classes.widgets import SearchList

from util.utils import formatSessionStudentList, extractStudentID

"""
    Displays the info of specific session
"""

class SessionInfoWindow(Window):

    WIDTH = 500
    HEIGHT = 300

    def __init__(self, master, session: Session):
        super().__init__(master)

        self.session = session

        title = f"Session Info: {session.getSessionID()}"
        master.title(title)
    
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")

        # Info label first (LEFT)
        self.infoText = ""
        self.__updateInfoText()
        self.__initInfoLabel()

        self.dataList = formatSessionStudentList(
            self.students,
            self.session,
            list(self.session.getAttendees().keys())
        )

        # Then search list (RIGHT)
        self.searchList = SearchList(
            master, self.dataList,
            None, self.__onStudentListDoubleClick
        )

        # Fix text alignment problem 
        justify = "left"
        self.searchList.listbox.configure(
            # justify="center"
            justify=justify
        )
        

    def __onStudentListDoubleClick(self, event):
        index = event.widget.curselection()[0]
        lineText = self.dataList[index]

        studentID = extractStudentID(lineText)
        student = Student.fromJSON(self.students[studentID])

        from classes.windows import StudentInfoWindow
        StudentInfoWindow(
            ctk.CTkToplevel(self.master), student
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
        session = self.session
        duration = session.getSessionEndTimestamp() - session.getSessionStartTimestamp()

        self.infoText = f"""
        Session ID: {session.getSessionStartTimestamp()}
        
        Started at: {session.getSessionStartDatetime()}
        Ended at: {session.getSessionEndDatetime()}
        Duration: {timedelta(seconds=duration)}

        Attendance: {session.getAttendance()}
        """

        if (configLabel):
            self.label.configure(text=self.infoText)