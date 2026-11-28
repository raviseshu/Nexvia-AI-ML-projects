"""Planned script for recording a CARLA + ROS 2 demo.

This script was not completed because CARLA + ROS 2 integration was not completed.
"""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results/videos/demo.mp4")
    parser.add_argument("--duration", type=int, default=30)
    args = parser.parse_args()

    print("Demo recording is not implemented in this submission.")
    print(f"Planned output: {args.output}")
    print(f"Planned duration: {args.duration} seconds")


if __name__ == "__main__":
    main()
