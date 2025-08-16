import tkinter as tk

import firebase_admin
from firebase_admin import credentials, db

import customtkinter as ctk

from dotenv import load_dotenv

from classes.video_capture import VideoCapture
from classes.windows import *

from config import (APPEARENCE_MODE, DEFAULT_COLOR_THEME,
                    VID_CAP_HEIGHT, VID_CAP_WIDTH, FIREBASE_DB_URL)

def main():

    load_dotenv()

    ctk.set_appearance_mode(APPEARENCE_MODE)
    ctk.set_default_color_theme(DEFAULT_COLOR_THEME)

    # Only init it once !
    cred = credentials.Certificate('./json/secrets/serviceAccountKey.json')
    firebase_admin.initialize_app(
        cred,
        {
            "databaseURL": FIREBASE_DB_URL
        }
    )

    # Custom tkinter
    root = ctk.CTk()
    MainMenuWindow(root).start()

    print("\n" + "--- End of Program ---")


if (__name__ == "__main__"):
    main()