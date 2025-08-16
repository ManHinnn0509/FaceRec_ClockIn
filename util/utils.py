from typing import Dict
from datetime import datetime

from classes.student import Student
from classes.session import Session

from util.base64_utils import faceEncodingFromBase64

def extractSessionID(lineText: str):
    lineText = lineText.replace("(", "").replace(")", "")
    sessionID = lineText.split(" ")[-1]

    return sessionID

def extractStudentID(lineText: str, fromSession=True):
    if (fromSession):
        return lineText.split("] ")[-1].split(" ")[0]
    else:
        return lineText.split("] ")[0][1::]

def covertJSON_toStudents(students: dict) -> Dict[str, Student]:
    """
        Converts JSON data from Database into Student object

        ```
        dict[str, dict] -> dict[str, Student]
        ```
    """
    
    d = {}
    for studentID, data in students.items():
        name = data["name"]
        faceEncoding = faceEncodingFromBase64(data["base64FaceEncoding"])

        s = Student(studentID, name, faceEncoding)
        d[studentID] = s
    
    return d

def formatStudentList(students: dict):
    dataList = []

    for k in sorted(students):
        student = Student.fromJSON(students[k])

        id = student.studentID
        name = student.name

        line = f"[{id}] {name}"
        dataList.append(line)
    
    return dataList

def formatSessionList(data: dict):
    dataList = []
    
    for k in sorted(data):
        sessionID = k
        sessionInfo = data[k]

        line = f"{sessionInfo['start_datetime']} ({sessionID})"
        dataList.append(line)
    
    return dataList

def formatSessionStudentList(students: dict, session: Session, studentIDs: list):
    """
        Student list from session
    """
    dataList = []

    for k in sorted(studentIDs):
        
        # Most likely deleted record
        if (k not in students):
            continue

        t = session.getAttendees()[k]
        t = datetime.fromtimestamp(t)

        line = f"[{t}] {k} {students[k]['name']}"
        dataList.append(line)
    
    return dataList