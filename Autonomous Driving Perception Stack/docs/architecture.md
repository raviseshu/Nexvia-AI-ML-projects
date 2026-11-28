# Architecture

## Implemented offline pipeline

The implemented pipeline processes image frames from BDD100K or KITTI without requiring CARLA.

1. **Dataset loader** reads images and annotations.
2. **YOLO detector** identifies vehicles, pedestrians, and related objects.
3. **Tracker** assigns persistent IDs to detections across frames.
4. **Lane module** detects lane boundaries using OpenCV and compares them with segmentation output.
5. **MiDaS module** estimates relative depth from a single RGB frame.
6. **Distance estimator** combines bounding-box geometry and depth output to approximate object distance.
7. **Visualization module** overlays boxes, IDs, lanes, and depth information.
8. **Benchmark module** measures latency and FPS for PyTorch, ONNX, and TensorRT models.

## Planned CARLA + ROS 2 pipeline

The planned runtime architecture uses CARLA as the source of camera frames.

```text
CARLA Simulator
      |
      v
Ego-vehicle RGB camera
      |
      v
CARLA ROS 2 Bridge
      |
      v
ROS 2 image topic
      |
      v
Perception node
      |-- YOLO detection
      |-- ByteTrack / DeepSORT
      |-- Lane detection
      |-- MiDaS depth
      |
      v
Obstacle / distance / lane topics
      |
      v
Control node
      |
      v
Vehicle response in CARLA
```

## ROS 2 topics

| Topic | Message type | Purpose |
|---|---|---|
| `/carla/ego_vehicle/rgb_front/image` | `sensor_msgs/msg/Image` | Camera frames from CARLA |
| `/perception/detections` | Custom detection message | YOLO detections |
| `/perception/tracks` | Custom track message | Persistent object IDs |
| `/perception/lane_mask` | `sensor_msgs/msg/Image` | Lane mask or overlay |
| `/perception/depth` | `sensor_msgs/msg/Image` | MiDaS depth map |
| `/perception/object_distances` | Custom distance message | Estimated object distances |
| `/vehicle/control_cmd` | `geometry_msgs/msg/Twist` | Planned vehicle-control command |

## Design decisions

- **YOLO** is used for real-time object detection.
- **ByteTrack/DeepSORT** maintains object identity across frames.
- **OpenCV lane detection** provides a lightweight baseline.
- **Segmentation** provides a more robust lane-detection comparison.
- **MiDaS** supplies relative depth without stereo cameras.
- **ONNX and TensorRT** improve deployment portability and inference performance.
- **W&B** tracks training metrics, configurations, and experiment comparisons.

## Known limitation

The CARLA + ROS 2 integration and obstacle-response demo were not completed. The repository focuses on the offline perception pipeline, reproducible training/inference code, benchmarking, and documentation.
