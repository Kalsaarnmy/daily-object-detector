import cv2
import time
from database.database import DetectionDatabase

from detector.yolo_detector import YOLODetector



detector = YOLODetector()
database = DetectionDatabase()


camera = cv2.VideoCapture(0)



previous_time = 0



while True:


    ret, frame = camera.read()


    if not ret:
        break



    results, detections = detector.detect(frame)



    output = results[0].plot()



    # FPS calculation

    current_time = time.time()

    fps = 1 / (current_time - previous_time)

    previous_time = current_time



    cv2.putText(
        output,
        f"FPS : {int(fps)}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )



    # Display detected objects

    y = 80


    for item in detections:
        
        database.insert_detection(
        item["object"],
        item["confidence"]
)


        text = (
            f"{item['object']} "
            f"{item['confidence']:.2f}"
        )


        cv2.putText(

            output,
            text,
            (20,y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,255,255),
            2

        )


        y += 30



    cv2.imshow(
        "Daily Object Detector AI",
        output
    )



    if cv2.waitKey(1) & 0xFF == ord("q"):
        break



camera.release()
cv2.destroyAllWindows()