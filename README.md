# FaceRec_ClockIn

畢業專題 - 人臉辨識打卡機

> [!NOTE]  
> This is from 05/2022 and it was closed source, I made this new repo to make it open source.

- **The UI might be broken if camera is not found**

## Setup

Create a `.env` file (Use any password value you want):

```
ADMIN_PASSWORD=admin123
```

And add the Firebase secrets JSON files to `json/secrets`, Firebase database url to `config.py`

## Requirements

See [requirements.txt](./requirements.txt)

* **There might be some required lib(s) that aren't included / listed in `requirements.txt`.**

Core libs:
- [dlib](https://github.com/davisking/dlib)
- [face_recognition](https://github.com/ageitgey/face_recognition)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter/)

## To-do

- [ ] [~~Anti-spoofing~~](#Anti-spoofing)

### Supervisor (Admin?) windows

#### Students

- [x] Students list window
- [x] Student info window
- [x] Press **F5** to refresh data (Fetch again from database)

#### Sessions

- [x] Sessions list window
- [x] Session info window
- [x] Press **F5** to refresh data (Fetch again from database)

### Main menu window

- [x] Title (Header?)
- [x] Create button for Register window
- [x] Create button for Sign in window

### Register window

- [x] Basic window setting / layout
- [x] Input fields (Student ID & name)
- [x] Video stream from cam
- [x] Take snapshot with button
- [x] Face detection with taken snapshot (Limit: 1 face only)
- [x] Format data & upload to database

### Sign in window

- [x] Video stream from cam
- [x] Basic window setting / layout
- [x] Session list (Display signed in students)
- [x] Save session data to database on exit
- [x] Press **F5** to refresh students data (Fetch again from database)

## Anti-spoofing

* Anti face spoofing, or face liveness detection. Is to avoid false facial verification by using photo, video, mask or a different substitute from an authorized person's face.

### Notes / References

[github.com - juan-csv/face_liveness_detection-Anti-spoofing](https://github.com/juan-csv/face_liveness_detection-Anti-spoofing)

[pyimagesearch.com - Liveness Detection with OpenCV](https://pyimagesearch.com/2019/03/11/liveness-detection-with-opencv/)

[medium.com - Face Spoofing Detection in Python](https://medium.com/visionwizard/face-spoofing-detection-in-python-e46761fe5947)

[paperswithcode.com - Face Anti-Spoofing](https://paperswithcode.com/task/face-anti-spoofing)

## Firebase

"Nodes" in database:

* students
* sessions

### Operations

* Adding a student to Firebase

```python
from firebase_admin import db

studentID = ...
name = ...
faceEncoding = ...

student = Student(studentID, name, faceEncoding)

ref = db.reference("students")
ref.child(studentID).set(student.toJSON())
```

* Deleting a student with specific Student ID

```python
from firebase_admin import db

studentID = ...

ref = db.reference("students")
ref.child(studentID).delete()
```

### Notes / References

#### Stack Overflow
* [upload .json file to firebase database using python](https://stackoverflow.com/questions/63267487/upload-json-file-to-firebase-database-using-python)

#### Firebase Doc
* [Saving Data](https://firebase.google.com/docs/database/admin/save-data)
