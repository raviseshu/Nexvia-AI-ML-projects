# Model Weights

Do not commit large model files to GitHub.

Place weights here using these names:

```text
weights/
├── yolo_best.pt
├── yolo_best.onnx
├── yolo_best.engine
└── midas_small.pt
```

## Expected files

| File | Purpose |
|---|---|
| `yolo_best.pt` | Fine-tuned YOLO PyTorch checkpoint |
| `yolo_best.onnx` | ONNX-exported YOLO model |
| `yolo_best.engine` | TensorRT-optimized engine |
| `midas_small.pt` | MiDaS depth-estimation checkpoint |

## Export commands

```bash
python scripts/export_onnx.py --weights weights/yolo_best.pt --output weights/yolo_best.onnx
python scripts/build_tensorrt.py --onnx weights/yolo_best.onnx --engine weights/yolo_best.engine
```
