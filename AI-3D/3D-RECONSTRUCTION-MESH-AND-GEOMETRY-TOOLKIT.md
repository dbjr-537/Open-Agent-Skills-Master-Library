# 3D Reconstruction, Mesh and Geometry Toolkit

## Reconstruction and geometry libraries

| Project | Purpose | Upstream | Rights review |
|---|---|---|---|
| Open3D | 3D data processing, point clouds, registration, reconstruction | https://github.com/isl-org/Open3D | Apache-2.0 project; inspect optional dependencies and model/data assets |
| COLMAP | Structure-from-motion and multi-view stereo | https://github.com/colmap/colmap | BSD-style project terms; inspect bundled components |
| Meshroom / AliceVision | Photogrammetry and 3D reconstruction | https://github.com/alicevision/meshroom | Check each repository and dependency license |
| Nerfstudio | NeRF and 3D reconstruction research pipelines | https://github.com/nerfstudio-project/nerfstudio | Check plugins, model methods and training-data rights |
| gsplat | Gaussian splatting rasterization/training tools | https://github.com/nerfstudio-project/gsplat | Check license and model/data assets |
| Instant-NGP | Neural graphics primitives and reconstruction | https://github.com/NVlabs/instant-ngp | NVIDIA source license; read restrictions before redistribution |
| Kaolin | 3D deep learning and geometry utilities | https://github.com/NVIDIAGameWorks/kaolin | Verify current NVIDIA license and dependency terms |
| Trimesh | Python mesh processing and geometry utilities | https://github.com/mikedh/trimesh | MIT repository listing; inspect optional backends |
| PyMeshLab | Mesh cleaning, repair and processing | https://github.com/cnr-isti-vclab/PyMeshLab | Verify package and bundled MeshLab terms |
| MeshLab | Mesh inspection, cleaning and processing | https://github.com/cnr-isti-vclab/meshlab | GPL project; dependencies have separate terms |
| Blender | Mesh editing, sculpting, UVs, rendering and asset export | https://github.com/blender/blender | GPL; add-ons, fonts and assets separate |
| Instant-NGP / Nerfstudio | Neural radiance fields and scene reconstruction | Links above | Compare source, checkpoint and dataset rights independently |

## Mesh QA checklist

- Units, scale, coordinate system and object origin.
- Watertightness and manifoldness where required.
- Self-intersections, holes, degenerate faces and duplicate vertices.
- Face winding, normals, smoothing and hard edges.
- Polygon count, topology flow and deformation suitability.
- UV layout, overlaps, texel density and texture seams.
- PBR maps: base color, normal, roughness, metallic, opacity.
- Collision proxy, LODs, naming, hierarchy and export format.
- Reproducible source images/scans, camera calibration and processing parameters.

## 3D representations

Keep the distinction explicit:
- Meshes: vertices, edges, faces and materials.
- Point clouds: sampled spatial points with optional attributes.
- Gaussian splats: spatially oriented/colored Gaussian primitives.
- NeRFs: neural scene/radiance representations.
- Voxels / sparse voxels: volumetric occupancy or features.
- CAD solids: parametric, dimensioned boundary-representation geometry.
- Scene graphs: transforms, hierarchy, lights, cameras and assets.

Do not assume conversion between representations is lossless.
