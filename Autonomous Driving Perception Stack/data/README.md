# Data

This folder is intentionally empty in the repository.

Place downloaded BDD100K or KITTI files here:

```text
data/raw/
├── images/
└── labels/
```

Large datasets, videos, and model weights must not be committed to GitHub.

## Recommended dataset

Use BDD100K for driving-scene object detection and lane-related labels.

Suggested folder structure:

```text
data/raw/bdd100k/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

## Dataset exploration

Run:

```bash
jupyter notebook notebooks/dataset_exploration.ipynb
```

The notebook should report:

- Number of images and annotations
- Class distribution for vehicles and pedestrians
- Image resolution and aspect-ratio distribution
- Sample annotated images
- Missing or invalid labels
- Train/validation split
