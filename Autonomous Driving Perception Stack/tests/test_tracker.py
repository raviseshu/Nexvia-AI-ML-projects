from src.tracking.tracker import SimpleIoUTracker


def test_iou_identical_boxes():
    tracker = SimpleIoUTracker()
    box = [10, 10, 50, 50]
    assert tracker.iou(box, box) == 1.0


def test_iou_disjoint_boxes():
    tracker = SimpleIoUTracker()
    assert tracker.iou([0, 0, 10, 10], [20, 20, 30, 30]) == 0.0


def test_tracker_assigns_new_id():
    tracker = SimpleIoUTracker()
    detections = [{"bbox": [10, 10, 50, 50]}]
    result = tracker.update(detections)
    assert result[0]["track_id"] == 1


def test_tracker_maintains_id():
    tracker = SimpleIoUTracker()
    first = tracker.update([{"bbox": [10, 10, 50, 50]}])
    second = tracker.update([{"bbox": [12, 12, 52, 52]}])
    assert first[0]["track_id"] == second[0]["track_id"]
