import tkinter as tk

import customtkinter as ctk
from firebase_admin import db

from classes.base import Window
from classes.widgets import SearchList
from classes.student import Student
from classes.session import Session

from util.utils import extractSessionID, extractStudentID, formatSessionList, formatStudentList

"""
    Basically the same concept as SessionsWindow
    Might gonna rework this & SessionsWindow class in the future
"""

class StudentsWindow(Window):

    TITLE = "[Admin] Students"

    WIDTH = 800
    HEIGHT = 400

    SEARCH_LIST_PAD_X = 10
    SEARCH_LIST_PAD_Y = 10

    def __init__(self, master):
        self.master = master
        super().__init__(master)

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")

        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")

        self.studentDataList = formatStudentList(self.students)

        self.student = None
        self.attendedSessions = {}

        self.sessionDataList = []
        self.infoText = ""

        self.__initSearchList_Students()
        self.__initInfoLabel()
        self.__initSearchList_Sessions()

        self.master.bind("<F5>", self.__updateData)

    def __updateData(self, event=None):
        self.sessions = db.reference("sessions").get()
        if (type(self.sessions) != dict):
            raise Exception("Unable to fetch sessions data from database")

        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")
        
        self.studentDataList = formatStudentList(self.students)
        self.searchListStudents.updateDataList(self.studentDataList)
        self.searchListStudents.updateList(self.studentDataList)

        # There might be more in the function & bugs might exists in this function

    # ----- Callback

    def __onStudentListDoubleClicked(self, event):
        index = event.widget.curselection()[0]
        lineText = self.studentDataList[index]

        studentID = extractStudentID(lineText, False)
        student = Student.fromJSON(self.students[studentID])
        self.student = student

        self.attendedSessions = {}
        for id, session in self.sessions.items():
            if (student.studentID in Session(session).getAttendees()):
                self.attendedSessions[id] = session

        self.__updateStudentInfoLabel(True)

        self.sessionDataList = formatSessionList(self.attendedSessions)

        self.searchListSessions.updateDataList(self.sessionDataList)
        self.searchListSessions.updateList(self.sessionDataList)
    
    def __onSessionListDoubleClicked(self, event):
        index = event.widget.curselection()[0]
        lineText = self.sessionDataList[index]

        sessionID = extractSessionID(lineText)
        session = Session(self.sessions[sessionID])

        from classes.windows.admin import SessionInfoWindow
        SessionInfoWindow(
            ctk.CTkToplevel(self.master),
            session
        ).start()

    # ----- Update label

    def __updateStudentInfoLabel(self, configLabel=False):
        self.infoText = f"""
        學號: {self.student.studentID}
        姓名: {self.student.name}

        出席次數: {len(self.attendedSessions)} / {len(self.sessions)}
        出席率: {100 * (len(self.attendedSessions) / len(self.sessions)):.0f} %
        """

        if (configLabel):
            self.label.configure(text=self.infoText)

    # ----- Init

    def __initSearchList_Students(self):
        self.listFrame_Student = ctk.CTkFrame(
            self.master,
            # width=int(self.WIDTH * 0.3)
        )

        self.searchListStudents = SearchList(
            self.listFrame_Student, self.studentDataList,
            None, self.__onStudentListDoubleClicked
        )

        self.listFrame_Student.pack(
            fill=tk.BOTH,
            expand=True,
            side="left",
            padx=(0, self.SEARCH_LIST_PAD_X),
            pady=self.SEARCH_LIST_PAD_Y
        )

    def __initSearchList_Sessions(self):
        self.listFrame_Session = ctk.CTkFrame(
            self.master,
            # width=int(self.WIDTH * 0.3)
        )

        self.searchListSessions = SearchList(
            self.listFrame_Session, self.sessionDataList,
            None, self.__onSessionListDoubleClicked
        )

        self.searchListSessions.listbox.config(justify="center")

        self.listFrame_Session.pack(
            fill=tk.BOTH,
            expand=True,
            side="right",
            padx=(self.SEARCH_LIST_PAD_X, 0),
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
            fill=tk.Y, expand=True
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
    
    def __onDeletionButtonClicked(self, *args):
        selection = self.searchListStudents.listbox.curselection()
        if (len(selection) == 0):
            return

        index = selection[0]
        lineText = self.studentDataList[index]

        studentID = extractStudentID(lineText, False)

        ref = db.reference("students")
        ref.child(studentID).delete()

        # Fetch the data again from db
        self.students = db.reference("students").get()
        if (type(self.students) != dict):
            raise Exception("Unable to fetch students data from database")
        
        self.studentDataList = formatStudentList(self.students)
    
        self.searchListStudents.updateDataList(self.studentDataList)
        self.searchListStudents.updateList(self.studentDataList)