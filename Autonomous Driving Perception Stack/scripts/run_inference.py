import argparse
from pathlib import Path

import cv2

from src.detection.yolo_detector import YoloDetector
from src.tracking.tracker import SimpleIoUTracker
from src.utils.visualization import draw_detections


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--weights", default="weights/yolo_best.pt")
    parser.add_argument("--output", default="results/outputs")
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    detector = YoloDetector(args.weights)
    tracker = SimpleIoUTracker()

    image_paths = sorted(
        p for p in Path(args.source).iterdir()
        if p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )

    for image_path in image_paths:
        frame = cv2.imread(str(image_path))
        if frame is None:
            continue

        results = detector.predict(frame)
        detections = detector.to_detections(
            results[0],
            results[0].names,
        )

        tracked = tracker.update(
            [
                {
                    "bbox": [d.x1, d.y1, d.x2, d.y2],
                    "confidence": d.confidence,
                    "class_name": d.class_name,
                }
                for d in detections
            ]
        )

        annotated = draw_detections(frame, tracked)
        cv2.imwrite(str(output_dir / image_path.name), annotated)


if __name__ == "__main__":
    main()
