from collections import Counter

from utils.counter import count_objects


def test_count_objects_groups_by_name():
    detections = [
        {"object": "person", "confidence": 0.91},
        {"object": "person", "confidence": 0.84},
        {"object": "cup", "confidence": 0.80},
    ]
    assert count_objects(detections) == Counter({"person": 2, "cup": 1})


def test_count_objects_empty_input():
    assert count_objects([]) == Counter()
