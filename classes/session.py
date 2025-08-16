from datetime import datetime

from firebase_admin import db

from util.time_utils import getTimestampNow

from classes.student import Student

class Session:

    def __init__(self, data=None) -> None:

        # Init it as None first
        self.sessionData = None

        # Creating object from JSON data
        if (data != None):
            self.sessionData = data
        
        else:
            self.__createSession()

    # Creating Session object from JSON
    # --------------------------------------------------

    # Repeated function name
    """
    def getAttendance(self) -> int:
        return self.sessionData["attendance"]
    """

    def getAttendees(self, toStudentObject=False) -> dict:

        # If attendance == 0
        try:
            d = self.sessionData["attendees"]
        
        except KeyError:
            return {}

        if not (toStudentObject):
            return d
        
        d2 = {}
        students = db.reference("students").get()

        for studentID in sorted(d):
            timestamp = d[studentID]
            datetimeStr = datetime.fromtimestamp(timestamp)

            studentData = students[studentID]
            student = Student.fromJSON(studentData)

            student.setSessionSignInDatetime(datetimeStr)

            d2[studentID] = student
        
        return d2

    
    def getSessionEndDatetime(self) -> str:
        return self.sessionData["end_datetime"]
    
    def getSessionEndTimestamp(self) -> int:
        return self.sessionData["end_timestamp"]
    
    def getSessionStartDatetime(self) -> str:
        return self.sessionData["start_datetime"]
    
    def getSessionStartTimestamp(self) -> int:
        return self.sessionData["start_timestamp"]
    
    def getSessionID(self) -> int:
        """
            The session ID is the start timestamp of the session
        """
        return self.sessionData["start_timestamp"]

    # Creating Session object WITHOUT JSON (Create new session from sign in window)
    # --------------------------------------------------

    def __createSession(self):
        self.startTimestamp = getTimestampNow()
        self.endTimestamp = -1

        self.attendee = {}
    
    def setEndTimestamp(self):
        self.endTimestamp = getTimestampNow()

    def addStudent(self, studentID):
        self.attendee[studentID] = getTimestampNow()
    
    def getAttendance(self) -> int:
        return len(self.attendee) if (self.sessionData == None) else self.sessionData["attendance"]

    def toJSON(self):

        if (self.sessionData != None):
            return self.sessionData

        if (self.endTimestamp == -1):
            self.setEndTimestamp()
        
        d = {
            "start_timestamp": self.startTimestamp,
            "end_timestamp": self.endTimestamp,

            "start_datetime": str(datetime.fromtimestamp(self.startTimestamp)),
            "end_datetime": str(datetime.fromtimestamp(self.endTimestamp)),

            "attendance": len(self.attendee),
            "attendees": self.attendee
        }

        return d
    
    def toSessionStudentList(self, data: dict) -> list:
        """
            Generate a list object for SessionStudentList to display all the attendees

            The parameter `data` means the "students" JSON from database
        """
        newList = []

        for k, v in self.attendee.items():
            name = data[k]["name"]
            s = f"[{datetime.fromtimestamp(v)}] {name} ({k})"
            newList.append(s)
        
        return newList