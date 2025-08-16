import platform

import cv2

class VideoCapture:

    def __init__(self, width, height, videoSource=0) -> None:
        self.videoSource = videoSource

        # Issue #1
        self.param = cv2.CAP_DSHOW if (platform.system() == "Windows") else cv2.CAP_AVFOUNDATION

        self.cap = cv2.VideoCapture(
            self.videoSource,
            
            # From: https://stackoverflow.com/questions/60007427/cv2-warn0-global-cap-msmf-cpp-674-sourcereadercbsourcereadercb-termina
            # Since this project uses v4.5.1.48
            self.param
        )

        # Set resoultion of the camera
        self.setResolution(width, height)

        if not (self.cap.isOpened()):
            raise Exception(f"Unable to open video source: {self.videoSource}")
    
    def readFrame(self, resizeFrame=True):
        """
            Read frame from video source, returning image is in BGR

            - resizeFrame: For avoiding the frame to get returned with original size
        """
        ret, frame = self.cap.read()
        frame = cv2.flip(frame, 1)
        if (resizeFrame):
            frame = cv2.resize(frame, (self.width, self.height))

        return ret, frame

    def release(self):
        if (self.cap.isOpened()):
            self.cap.release()
            cv2.destroyAllWindows()
    
    def setResolution(self, width, height):
        # Set resoultion of the camera
        self.width = width
        self.height = height

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

    def __del__(self):
        self.release()