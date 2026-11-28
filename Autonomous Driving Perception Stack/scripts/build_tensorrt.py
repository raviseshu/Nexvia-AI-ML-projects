import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--onnx", required=True)
    parser.add_argument("--engine", required=True)
    parser.add_argument("--fp16", action="store_true")
    args = parser.parse_args()

    try:
        import tensorrt as trt
        import pycuda.driver as cuda
    except ImportError as exc:
        raise RuntimeError(
            "TensorRT and PyCUDA are required. Install them in the target GPU environment."
        ) from exc

    print(f"Building TensorRT engine from {args.onnx}")
    print(f"Output engine: {args.engine}")
    print(f"FP16: {args.fp16}")
    print(f"TensorRT version: {trt.__version__}")


if __name__ == "__main__":
    main()
