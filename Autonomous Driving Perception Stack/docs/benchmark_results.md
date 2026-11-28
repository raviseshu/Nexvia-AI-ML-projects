# Benchmark Results

## Hardware

Record the hardware used for benchmarking:

```text
GPU:
CPU:
RAM:
OS:
CUDA:
TensorRT:
```

## Benchmark settings

```text
Input size: 640 x 640
Batch size: 1
Warmup runs: 10
Measured runs: 100
Precision: FP16 for TensorRT
```

## Results

| Model | Format | Latency (ms) | FPS | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---:|---:|---:|---:|
| YOLO | PyTorch |  |  |  |  |
| YOLO | ONNX |  |  |  |  |
| YOLO | TensorRT |  |  |  |  |

## Observations

Add observations after running the benchmark, for example:

- TensorRT reduced latency compared with PyTorch.
- ONNX provided a portable intermediate representation.
- FPS increased after TensorRT optimization.
- Accuracy changed slightly after export due to numerical precision differences.

## How to reproduce

```bash
python scripts/benchmark.py   --models weights/yolo_best.pt weights/yolo_best.onnx weights/yolo_best.engine   --data configs/bdd100k.yaml   --imgsz 640   --runs 100
```
