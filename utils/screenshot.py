import cv2
import os
from datetime import datetime


def save_detection_image(frame, object_name):


    folder = "screenshots"


    if not os.path.exists(folder):

        os.makedirs(folder)



    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


    filename = (
        f"{object_name}_{timestamp}.jpg"
    )


    path = os.path.join(
        folder,
        filename
    )


    cv2.imwrite(
        path,
        frame
    )


    print(
        "Saved:",
        path
    )


    return path