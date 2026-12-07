from detector.object_filter import (
    CONFIDENCE_THRESHOLD,
    TARGET_OBJECTS,
    is_allowed_object,
)


def test_target_objects_are_allowed():
    for name in TARGET_OBJECTS:
        assert is_allowed_object(name)


def test_non_target_objects_are_rejected():
    assert not is_allowed_object("tv")
    assert not is_allowed_object("giraffe")
    assert not is_allowed_object("")


def test_target_list_has_no_duplicates():
    assert len(TARGET_OBJECTS) == len(set(TARGET_OBJECTS))


def test_confidence_threshold_is_a_valid_probability():
    assert 0.0 < CONFIDENCE_THRESHOLD < 1.0
