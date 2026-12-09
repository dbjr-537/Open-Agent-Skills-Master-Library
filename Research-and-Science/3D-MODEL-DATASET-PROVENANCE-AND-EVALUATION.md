# 3D Model Dataset Provenance and Evaluation

## Dataset and benchmark discovery

| Dataset / benchmark | Scope | Upstream | Rights / caveat |
|---|---|---|---|
| Objaverse / Objaverse-XL | Large 3D object collections | https://github.com/allenai/objaverse-xl | Object-level license and provenance vary; inspect metadata and asset license individually |
| ShapeNet | 3D CAD/object shapes | https://shapenet.org/ | Access agreement and category-specific terms apply |
| ABO | Amazon Berkeley Objects dataset | https://amazon-berkeley-objects.s3.amazonaws.com/index.html | Review dataset license and underlying image/model rights |
| ModelNet40 | 3D shape classification | https://modelnet.cs.princeton.edu/ | Check terms and original source data rights |
| 3D-FUTURE | Furniture assets and annotations | https://tianchi.aliyun.com/specials/promotion/alibaba-3d-future | Review access, research and commercial terms |
| Thingi10K | 3D printing models and metadata | https://ten-thousand-models.appspot.com/ | Per-object licenses vary; verify each asset |
| ScanNet | Indoor RGB-D scans | https://www.scan-net.org/ | Access terms and privacy restrictions apply |
| ARKitScenes | Indoor scene reconstruction | https://github.com/apple/ARKitScenes | Review dataset license and privacy/source restrictions |
| DTU MVS | Multi-view stereo benchmark | https://roboimagedata.compute.dtu.dk/ | Dataset-specific terms apply |
| Tanks and Temples | 3D reconstruction benchmark | https://www.tanksandtemples.org/ | Review terms and source media rights |
| Human3.6M | Human pose/motion capture | http://vision.imar.ro/human3.6m/ | Research access conditions; biometric and consent restrictions |
| AMASS | Motion capture corpus | https://amass.is.tue.mpg.de/ | Access and use restrictions; do not redistribute raw captures without permission |

## Dataset intake checklist

- Canonical source, version and access method.
- License for each object, scan, annotation and metadata file.
- Commercial training and redistribution permissions.
- Consent, privacy, biometric and personal-data constraints.
- Required attribution, citations and notices.
- Dataset checksums, splits and duplicate/leakage checks.
- Removal requests and retention/deletion process.

## Evaluation scorecard

| Dimension | Score (1-5) | Evidence |
|---|---:|---|
| Shape fidelity | | |
| Completeness / hidden geometry | | |
| Topology and manifold quality | | |
| UV and texture quality | | |
| PBR material correctness | | |
| Scale and dimensional accuracy | | |
| Rig/deformation quality | | |
| Motion plausibility | | |
| Export/interoperability | | |
| Runtime and memory efficiency | | |
| Reproducibility and provenance | | |

## Benchmark protocol

Use a fixed set of licensed reference assets and multiple input views where permitted. Compare at matched resolution and compute budget. Record geometric metrics (e.g. Chamfer distance/F-score where ground truth exists), normal consistency, texture quality, topology defects, human ratings, latency and peak memory. Keep per-category scores; do not hide failure cases in a single average.
