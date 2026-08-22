from collections import Counter



def count_objects(detections):

    objects = []


    for item in detections:

        objects.append(
            item["object"]
        )


    return Counter(objects)