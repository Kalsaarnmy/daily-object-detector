# Object classes that we want to detect

TARGET_OBJECTS = [

    "person",
    "laptop",
    "cell phone",
    "bottle",
    "backpack",
    "keyboard",
    "mouse",
    "chair",
    "cup",
    "handbag"

]


CONFIDENCE_THRESHOLD = 0.5



def is_allowed_object(object_name):

    return object_name in TARGET_OBJECTS