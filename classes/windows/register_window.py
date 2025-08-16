import cv2
import PIL
import PIL.Image
import PIL.ImageTk

import tkinter as tk

import customtkinter as ctk
import face_recognition as facerec

from firebase_admin import db

from classes.base import Window
from classes.student import Student
from classes.video_capture import VideoCapture
from classes.widgets import RegisterForm, StatusBar

from util.face_utils import markFaces_NoText

from config import *

class RegisterWindow(Window):

    TITLE = "登記"
    
    # Window size
    WIDTH = VID_CAP_WIDTH + 150
    HEIGHT = VID_CAP_HEIGHT - 70

    # Face from capture
    faceEncoding = None

    afterID = None

    def __init__(self, master: tk.Tk, cap: VideoCapture) -> None:
        self.master = master

        master.title(self.TITLE)
        master.geometry(f"{self.WIDTH}x{self.HEIGHT}")

        # self.__onWindowClosing() will be executed when the window is being closed / destroyed
        # This is needed because the video capture needs to be released
        master.protocol("WM_DELETE_WINDOW", self.__onWindowClosing)

        # For displaying image from video capture
        self.imgLabel = ctk.CTkLabel(
            master,
            borderwidth=0,
            # highlightthickness=0
        )
        self.imgLabel.pack(
            side="left",
            padx=(20, 0)
        )

        # !!! DO NOT change the creating order !!!

        # Create video capture (??)
        self.cap = cap

        # This function call should be in the last line of __init__ ?
        self.__readFrame()

        # Status bar (For displaying result)
        self.statusBar = StatusBar(master, "請拍照、並輸入學號與姓名。")

        # Form
        self.regForm = RegisterForm(master)
        self.regForm.formFrame.configure(
            fg_color=self.getBackgroundColor()
        )

        self.regForm.captureButton.configure(command=self.__capture)
        self.regForm.nextStepButton.configure(command=self.__nextStep)

    def __capture(self):
        if (self.afterID == None):
            self.faceEncoding = None

            text = self.regForm.TEXT_CAPTURE
            self.regForm.captureButton.configure(text=text)
            
            self.__readFrame()
            return

        ret, frame = self.cap.readFrame()
        if not (ret):
            return
        
        # Convert the frame from BGR to RGB
        rgbFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Resize the frame (Make it smaller)
        smallFrame = cv2.resize(rgbFrame, (0, 0), fx=FX, fy=FY)

        locations = facerec.face_locations(smallFrame)
        encodings = facerec.face_encodings(smallFrame, locations)

        # No result / multiple result
        if (len(locations) != 1):
            self.faceEncoding = None
            return
        
        # Draw a box around the face (Without text)
        frame = markFaces_NoText(rgbFrame, locations, FX)

        # Cancel / remove the after() loop
        self.master.after_cancel(self.afterID)
        self.afterID = None

        # Change the button's text
        self.regForm.captureButton.configure(text=self.regForm.TEXT_RESUME)

        # Crop out the face area
        """
        # Crops from original size image
        # DON'T USE THIS
        top, right, bottom, left = locations[0]
        scale = int(1 / FX)
        
        top *= scale
        right *= scale
        bottom *= scale
        left *= scale

        self.face = rgbFrame[top : bottom, left : right]
        """

        """
        # Crops from resized (smaller) image
        # DON'T USE THIS
        top, right, bottom, left = locations[0]
        self.face = smallFrame[top : bottom, left : right]
        """

        # Use this one instead
        self.faceEncoding = encodings[0]

        # Display the frame
        frame = PIL.Image.fromarray(frame)
        self.__updateImageLabel(frame)

        # Update status bar text
        self.statusBar.setText("已偵測到您的臉")

    def __nextStep(self):
        # No face were captured
        if (type(self.faceEncoding) == type(None)):
            self.statusBar.setText("請先拍照讓系統偵測您的臉")
            return
        
        studentID = self.regForm.idInput.get()
        name = self.regForm.nameInput.get()

        # One of the input is empty
        if (studentID == "" or name == ""):
            self.statusBar.setText("請先輸入學號及姓名")
            return
        
        # Create the Student object and convert it into JSON
        # Then upload to database
        student = Student(studentID, name, self.faceEncoding)

        try:
            ref = db.reference("students")
            ref.child(studentID).set(student.toJSON())
        
        except Exception as e:
            print(repr(e))
            self.statusBar.setText("登記失敗 (發生錯誤)")

        # This will overwrite the original data
        else:
            # self.statusBar.setText("登記成功 (已上傳至資料庫)")

            self.statusBar.setText("登記成功 視窗即將關閉")
            self.master.after(3000, self.__onWindowClosing)


    def __readFrame(self):
        """
            Class function that reads frame from video capture then apply to the image label
        """
        ret, frame = self.cap.readFrame()
        if not (ret):
            return

        cv2RGB_Image = PIL.Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        self.__updateImageLabel(cv2RGB_Image)

        self.afterID = self.master.after(10, self.__readFrame)

    def __updateImageLabel(self, img):
        """
            Parameter `img` should be in RGB
        """
        tkImage = PIL.ImageTk.PhotoImage(image=img)

        self.imgLabel.imgtk = tkImage
        self.imgLabel.configure(image=tkImage)

        """
        try:
            self.imgLabel.update()
            print(f"[DEBUG] IMG LABEL HEIGHT: {self.imgLabel.winfo_height()}")
        
        except:
            pass
        """
    
    def __onWindowClosing(self):
        # self.cap.release()
        self.master.destroy()
