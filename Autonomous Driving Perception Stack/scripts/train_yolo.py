import argparse
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/yolov8.yaml")
    parser.add_argument("--weights", default="yolov8n.pt")
    args = parser.parse_args()

    model = YOLO(args.weights)
    model.train(data=args.config)


if __name__ == "__main__":
    main()
