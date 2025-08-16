import cv2
import PIL
import PIL.Image
import PIL.ImageTk

import numpy as np
import tkinter as tk

import customtkinter as ctk
import face_recognition as facerec

from firebase_admin import db

from classes.base import Window
from classes.session import Session
from classes.video_capture import VideoCapture
from classes.widgets import SessionStudentList, StatusBar

from util.base64_utils import faceEncodingFromBase64
from util.face_utils import markFaces_ASCII, markFaces_NoText

from config import *

class SignInWindow(Window):
    
    TITLE = "打卡"
    
    # Window size
    WIDTH = 720
    HEIGHT = VID_CAP_HEIGHT - 60

    # Unknown
    UNKNOWN_NAME = "UNKNOWN"
    UNKNOWN_ID = "?"
    UNKNOWN_BOX_COLOR = (255, 0, 0)

    KNOWN_BOX_COLOR = (0, 255, 0)

    processThisFrame = False

    def __init__(self, master: ctk.CTk, cap: VideoCapture) -> None:
        self.master = master

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        # self.__onWindowClosing() will be executed when the window is being closed / destroyed
        # This is needed because the video capture needs to be released
        master.protocol("WM_DELETE_WINDOW", self.__onWindowClose)

        self.session = Session()

        # For displaying image from video capture
        self.imgLabel = ctk.CTkLabel(
            master,
            borderwidth=0,
            # highlightthickness=0
        )
        self.imgLabel.pack(side="left")
    
        # Create video capture (??)
        self.cap = cap
        self.__readFrame()

        # Create bar, list etc
        self.headerBar = StatusBar(self.master, "[日期時間] 姓名 (學號)", tk.TOP)
        self.infoBar = StatusBar(self.master, f"已出席人數: {self.session.getAttendance()}", tk.BOTTOM)

        self.sessionList = SessionStudentList(self.master)

        # Init students info
        data = db.reference("students").get()
        if (type(data) != dict):
            raise Exception("Unable to fetch data from database")
        
        self.data = data

        self.studentIDs = []
        self.names = []
        self.faceEncodings = []

        self.__initLists()

        # Press F5 to refresh
        # Can be improved to auto-refresh in future?
        self.master.bind("<F5>", self.__updateData)


    def __readFrame(self, ids=[], names=[], locations=[], encodings=[], colors=[]):
        """
            Class function that reads frame from video capture then process and apply to the image label
        """
        ret, frame = self.cap.readFrame()
        if not (ret):
            return
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        if (self.processThisFrame):
            smallFrame = cv2.resize(frame, (0, 0), fx=FX, fy=FY)

            locations = facerec.face_locations(smallFrame)
            encodings = facerec.face_encodings(smallFrame, locations)

            ids = []
            names = []
            colors=[]

            for encoding in encodings:
                id = self.UNKNOWN_ID
                name = self.UNKNOWN_NAME

                # Box color, in RGB
                # Default: RED (No match result)
                color = self.UNKNOWN_BOX_COLOR

                matches = facerec.compare_faces(
                    self.faceEncodings, encoding,

                    # https://blog.csdn.net/allway2/article/details/120711636
                    tolerance=TOLERANCE
                )
                if (True in matches):
                    index = matches.index(True)

                    name = self.names[index]
                    id = self.studentIDs[index]
                    color = self.KNOWN_BOX_COLOR
                
                else:
                    if (ENABLE_BEST_MATCH):
                        distances = facerec.face_distance(self.faceEncodings, encoding)
                        bestMatchIndex = np.argmin(distances)

                        if (matches[bestMatchIndex]):
                            name = self.names[bestMatchIndex]
                            id = self.studentIDs[bestMatchIndex]
                            color = self.KNOWN_BOX_COLOR
                
                names.append(name)
                ids.append(id)
                colors.append(color)

                if ((id != self.UNKNOWN_ID) and id not in self.session.attendee):
                    self.session.addStudent(id)
                    self.__updateAttendeeList()

        self.processThisFrame = not self.processThisFrame
        frame = markFaces_ASCII(frame, locations, ids, FX, colors)

        cv2RGB_Image = PIL.Image.fromarray(frame)
        self.__updateImageLabel(cv2RGB_Image)

        self.afterID = self.master.after(
            10,
            lambda: self.__readFrame(ids, names, locations, encodings, colors)
        )

    def __updateImageLabel(self, img):
        """
            Parameter `img` should be in RGB
        """
        tkImage = PIL.ImageTk.PhotoImage(image=img)

        self.imgLabel.imgtk = tkImage
        self.imgLabel.configure(image=tkImage)
    
    def __onWindowClose(self):
        # Destroy the window
        self.master.destroy()

        self.session.setEndTimestamp()

        # Save the session data to database
        ref = db.reference("sessions")
        ref.child(str(self.session.startTimestamp)).set(self.session.toJSON())
    
    def __updateAttendeeList(self):
        """
            Updates the list on the right side
        """
        self.sessionList.updateList(self.session.toSessionStudentList(self.data))
        self.infoBar.setText(f"已出席人數: {self.session.getAttendance()}")

    def __updateData(self, event=None):
        """
            Fetch "students" JSON from database and "refresh" local lists

            The parameter `event` can be ignored
        """
        self.data = db.reference("students").get()
        self.__initLists()

    def __initLists(self):
        studentIDs = []
        names = []
        faceEncodings = []

        for studentID, info in self.data.items():
            studentIDs.append(studentID)
            names.append(info["name"])
            faceEncodings.append(faceEncodingFromBase64(info["base64FaceEncoding"]))
        
        self.studentIDs = studentIDs
        self.names = names
        self.faceEncodings = faceEncodings