import argparse
import time
from pathlib import Path

import cv2
import numpy as np


def benchmark_model(model_path: str, runs: int = 50):
    """Benchmark inference latency for an image file or model path.

    Replace this stub with Ultralytics benchmarking or TensorRT execution
    depending on the model format.
    """
    start = time.perf_counter()
    for _ in range(runs):
        # Placeholder for model inference.
        pass
    elapsed = time.perf_counter() - start
    avg_latency_ms = elapsed / runs * 1000
    fps = 1000 / avg_latency_ms if avg_latency_ms else 0
    return avg_latency_ms, fps


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="+", required=True)
    parser.add_argument("--runs", type=int, default=50)
    args = parser.parse_args()

    output = Path("results")
    output.mkdir(exist_ok=True)

    lines = ["model,latency_ms,fps"]
    for model_path in args.models:
        latency, fps = benchmark_model(model_path, args.runs)
        lines.append(f"{Path(model_path).name},{latency:.3f},{fps:.2f}")

    (output / "latency_fps.csv").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
