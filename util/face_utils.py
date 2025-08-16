import cv2
import numpy as np

from PIL import Image, ImageDraw, ImageFont

def markFaces_NoText(frame, locations, scale):
    """
        Color: (R, G, B)
    """
    scale = scale if (scale >= 1) else int(1 / scale)
    
    boxColor = (0, 255, 0)

    for (top, right, bottom, left) in locations:
        top *= scale
        right *= scale
        bottom *= scale
        left *= scale

        # Draw a box around the face
        cv2.rectangle(frame, (left, top), (right, bottom), boxColor, 2)

    return frame

def markFaces_Unicode(frame, locations, names, scale, boxColors, fontSize=32):
    """
        Mark faces and draw text below it (For Unicode)

        Color: (R, G, B)
    """
    scale = scale if (scale >= 1) else int(1 / scale)
    
    boxColor = (0, 255, 0)

    # 微軟正黑體
    fontPath = "./fonts/msjh.ttf"
    font = ImageFont.truetype(fontPath, fontSize)

    imgPIL = Image.fromarray(frame)
    draw = ImageDraw.Draw(imgPIL)

    for i, ((top, right, bottom, left), name) in enumerate(zip(locations, names)):
        top *= scale
        right *= scale
        bottom *= scale
        left *= scale

        boxColor = boxColors[i]

        # Draw a box around the face
        cv2.rectangle(frame, (left, top), (right, bottom), boxColor, 2)

        # Draw label, name below the face
        cv2.rectangle(frame, (left, bottom - 35), (right, bottom), boxColor, cv2.FILLED)
        
        # Draw text
        draw.text((left + 6, bottom - 6 * 6), name, font=font, fill=(255, 255, 255, 1))
    
    frame = np.array(imgPIL)
    return frame

def markFaces_ASCII(frame, locations, names, scale, boxColors):
    """
        Mark faces and draw text below them, ASCII only

        Color: (R, G, B)
    """
    scale = scale if (scale >= 1) else int(1 / scale)
    
    boxColor = (0, 255, 0)
    font = cv2.FONT_HERSHEY_DUPLEX

    for i, ((top, right, bottom, left), name) in enumerate(zip(locations, names)):
        top *= scale
        right *= scale
        bottom *= scale
        left *= scale

        boxColor = boxColors[i]

        # Draw a box around the face
        cv2.rectangle(frame, (left, top), (right, bottom), boxColor, 2)

        # Draw label, name below the face
        cv2.rectangle(frame, (left, bottom - 35), (right, bottom), boxColor, cv2.FILLED)    
        cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)

    return frame