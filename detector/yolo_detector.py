from ultralytics import YOLO

from detector.object_filter import (
    is_allowed_object,
    CONFIDENCE_THRESHOLD
)



class YOLODetector:


    def __init__(self):

        self.model = YOLO("yolov8n.pt")



    def detect(self, frame):

        results = self.model(frame)


        detections = []


        for result in results:


            boxes = result.boxes


            for box in boxes:


                confidence = float(
                    box.conf[0]
                )


                class_id = int(
                    box.cls[0]
                )


                object_name = (
                    self.model.names[class_id]
                )



                if confidence >= CONFIDENCE_THRESHOLD:


                    if is_allowed_object(object_name):


                        detections.append({

                            "object":
                            object_name,


                            "confidence":
                            confidence

                        })


        return results, detections