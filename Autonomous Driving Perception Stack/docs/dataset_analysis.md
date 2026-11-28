# Dataset Analysis

## Dataset choice

The project supports BDD100K or KITTI. BDD100K is recommended because it contains diverse driving scenes and annotations relevant to detection and lane analysis.

## Classes used

| Class | Purpose |
|---|---|
| Car | Primary vehicle obstacle |
| Truck | Large vehicle obstacle |
| Bus | Large vehicle obstacle |
| Motorcycle | Two-wheeled vehicle obstacle |
| Bicycle | Vulnerable road user |
| Pedestrian | Vulnerable road user |
| Lane markings | Lane-detection evaluation |

## Class balance

The dataset exploration notebook reports:

- Total images
- Total annotations
- Count per class
- Percentage per class
- Number of images containing each class
- Train/validation distribution
- Sample visualizations

## Expected findings

Driving datasets are commonly imbalanced: cars are usually much more frequent than pedestrians, bicycles, buses, and motorcycles. This imbalance can be addressed through:

- Class-weighted loss
- Careful train/validation splitting
- Data augmentation
- Per-class precision and recall reporting
- Avoiding evaluation based only on overall accuracy

## Preprocessing

- Resize images to 640 x 640 for YOLO training.
- Normalize pixel values according to the model requirements.
- Apply augmentation such as horizontal flip, HSV variation, scale variation, and mosaic augmentation.
- Keep original aspect ratio where possible.
- Validate annotation formats before training.
