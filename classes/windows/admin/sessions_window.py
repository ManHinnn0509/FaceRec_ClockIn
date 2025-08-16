import tkinter as tk

from datetime import timedelta

import customtkinter as ctk
from firebase_admin import db

from classes.base import Window
from classes.widgets import SearchList
from classes.session import Session
from classes.student import Student

from classes.windows.admin.student_info_window import StudentInfoWindow

from util.utils import extractSessionID, formatSessionList, formatSessionStudentList, extractStudentID

"""
    The code in this class is a mess...

    A window with a list of all sessions
"""

class SessionsWindow(Window):

    TITLE = "[Admin] Sessions"

    WIDTH = 800
    HEIGHT = 400

    SEARCH_LIST_PAD_X = 10
    SEARCH_LIST_PAD_Y = 10

    def __init__(self, master):
        super().__init__(master)

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")

        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")

        self.sessionsDataList = formatSessionList(self.sessions)
        
        # Init as empty first
        self.studentsDataList = []
        self.infoText = ""

        self.__initSearchList_Sessions()
        self.__initInfoLabel()
        self.__initSearchList_Students()

        try:
            sessionInfo = list(self.sessions.values())[0]
            self.__updateSessionInfoLabel(Session(sessionInfo))
        except IndexError:
            raise IndexError("No sessions found")

        self.master.bind("<F5>", self.__updateData)

    def __updateData(self, event=None):
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")

        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")
        
        self.sessionsDataList = formatSessionList(self.sessions)
        self.searchListSessions.updateDataList(self.sessionsDataList)
        self.searchListSessions.updateList(self.sessionsDataList)

        # There might be more in the function & bugs might exists in this function

    # --------------------------------------------------

    def __onSessionListClicked(self, event):
        index = event.widget.curselection()[0]
        lineText = self.sessionsDataList[index]

        sessionID = extractSessionID(lineText)
        sessionInfo = self.sessions[sessionID]

        session = Session(sessionInfo)

        # Update text label, display session info
        self.__updateSessionInfoLabel(session)

        self.studentsDataList = formatSessionStudentList(
            self.students,
            session,
            list(session.getAttendees().keys())
        )

        self.searchListStudents.updateDataList(self.studentsDataList)
        self.searchListStudents.updateList(self.studentsDataList)

    def __onStudentListClicked(self, event):
        index = event.widget.curselection()[0]
        lineText = self.studentsDataList[index]

        studentID = extractStudentID(lineText)
        studentInfo = self.students[studentID]

        student = Student.fromJSON(studentInfo)

        # Create window
        StudentInfoWindow(
            ctk.CTkToplevel(self.master), student
        ).start()
    
    # --------------------------------------------------

    def __initSearchList_Sessions(self):
        self.listFrame_Left = ctk.CTkFrame(
            self.master,
            # width=int(self.WIDTH * 0.3)
        )

        self.searchListSessions = SearchList(
            self.listFrame_Left, self.sessionsDataList,
            None, self.__onSessionListClicked
        )

        self.searchListSessions.listbox.config(justify="center")

        self.listFrame_Left.pack(
            fill=tk.BOTH,
            expand=True,
            side="left",
            padx=(self.SEARCH_LIST_PAD_X, 0),
            pady=self.SEARCH_LIST_PAD_Y
        )

    def __initSearchList_Students(self):
        self.listFrame_Right = ctk.CTkFrame(
            self.master,
            # width=int(self.WIDTH * 0.3)
        )

        self.searchListStudents = SearchList(
            self.listFrame_Right, self.studentsDataList,
            None, self.__onStudentListClicked
        )

        self.listFrame_Right.pack(
            fill=tk.BOTH,
            expand=True,
            side="right",
            padx=(0, self.SEARCH_LIST_PAD_X),
            pady=self.SEARCH_LIST_PAD_Y
        )

    def __initInfoLabel(self):

        self.labelFrame = ctk.CTkFrame(
            self.master,
            width=int(self.WIDTH * 0.4),
            bg_color=self.getBackgroundColor(),
            fg_color=self.getBackgroundColor()
        )

        self.label = ctk.CTkLabel(
            self.labelFrame,
            text=self.infoText,
            justify="left",
            fg="#FFFFFF",
            bg_color=self.getBackgroundColor()
        )

        self.delButton = ctk.CTkButton(
            self.labelFrame,
            text="Delete",
            bg_color=self.getBackgroundColor(),
            command=self.__onDeletionButtonClicked
        )

        self.label.pack(
            fill=tk.Y,
            expand=True
        )

        self.delButton.pack(
            pady=(0, 20)
        )
        
        self.labelFrame.pack(
            fill=tk.Y,
            expand=True,
            side="left",
            # ipadx=100
        )
    
    # --------------------------------------------------

    def __onDeletionButtonClicked(self, *args):
        selection = self.searchListSessions.listbox.curselection()
        if (len(selection) == 0):
            return

        index = selection[0]
        lineText = self.sessionsDataList[index]

        sessionID = extractSessionID(lineText)
        
        ref = db.reference("sessions")
        ref.child(sessionID).delete()

        # Fetch the data again from db
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")

        self.sessionsDataList = formatSessionList(self.sessions)

        self.searchListSessions.updateDataList(self.sessionsDataList)
        self.searchListSessions.updateList(self.sessionsDataList)

    def __updateSessionInfoLabel(self, session: Session):
        duration = session.getSessionEndTimestamp() - session.getSessionStartTimestamp()

        self.infoText = f"""
        Session ID: {session.getSessionStartTimestamp()}
        
        Started at: {session.getSessionStartDatetime()}
        Ended at: {session.getSessionEndDatetime()}
        Duration: {timedelta(seconds=duration)}

        Attendance: {session.getAttendance()}
        """

        # self.label.config(text=self.infoText)
        self.label.configure(text=self.infoText)