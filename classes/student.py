import numpy as np

from util.base64_utils import faceEncodingToBase64, faceEncodingFromBase64

"""
Attributes:
    - Student ID (Primary key)
    - Name
    - Face (Image? Face encoding? Face encoding in Base64?)
"""

class Student:
    def __init__(self, studentID: str, name: str, faceEncoding: np.ndarray) -> None:
        self.studentID = studentID
        self.name = name
        self.faceEncoding = faceEncoding

        self.base64FaceEncoding = faceEncodingToBase64(self.faceEncoding)
    
    @classmethod
    def fromJSON(cls, data: dict):
        id = data["studentID"]
        name = data["name"]

        b64s = data["base64FaceEncoding"]
        faceEncoding = faceEncodingFromBase64(b64s)

        return cls(id, name, faceEncoding)

    def toJSON(self) -> dict:
        return {
            "studentID": self.studentID,
            "name": self.name,
            "base64FaceEncoding": self.base64FaceEncoding
        }
    
    # -----

    def setSessionSignInDatetime(self, datetime: str):
        self.sessionSignInDatetime = datetime
    
    def getSessionSignInDatetime(self):
        return self.sessionSignInDatetime