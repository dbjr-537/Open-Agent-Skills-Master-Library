# Generative 3D Model Catalog

**Scope:** image/text-to-3D, shape generation, texture generation, reconstruction and scene/world generation. Catalog entries are discovery records, not imported assets.

## Image-to-3D and generative shape models

| Project | Capability / output | Upstream | License and intake status |
|---|---|---|---|
| Microsoft TRELLIS.2 | Image-to-3D; high-fidelity textured meshes and PBR assets | https://github.com/microsoft/TRELLIS.2 | MIT code/model release stated upstream; dependencies such as nvdiffrast/nvdiffrec have separate terms. Catalogued only. |
| Microsoft TRELLIS | Structured 3D generation; image-conditioned and earlier text-conditioned variants | https://github.com/microsoft/TRELLIS | Verify exact branch/checkpoint and its dependencies. Catalogued only. |
| Tencent Hunyuan3D-2.1 | Image-to-shape plus PBR texture generation | https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1 | Tencent Hunyuan 3D 2.1 Community License, not an OSI license; excludes EU, UK and South Korea territory. Catalogued only. |
| TripoSR | Single-image 3D reconstruction; mesh with vertex colors / optional texture baking | https://github.com/VAST-AI-Research/TripoSR | MIT repository license. Catalogued only. |
| Stable Fast 3D | Fast image-to-3D with UV/material output | https://github.com/Stability-AI/stable-fast-3d | Stability AI Community License; commercial use requires compliance/registration and revenue threshold conditions. Catalogued only. |
| TripoSG | Image-to-3D shape generation | https://github.com/VAST-AI-Research/TripoSG | Verify repository and checkpoint terms. Catalogued only. |
| InstantMesh | Single-image reconstruction and textured mesh generation | https://github.com/TencentARC/InstantMesh | Apache-2.0 repository listing reported; verify checkpoint and dependency terms. Catalogued only. |
| Wonder3D | Single-image multi-view diffusion and 3D reconstruction | https://github.com/xxlong0/Wonder3D | Verify exact code, pretrained weights and dataset terms. Catalogued only. |
| Shap-E | Text/image-conditioned 3D asset generation | https://github.com/openai/shap-e | MIT code; older research project, verify maintenance and model/data terms. Catalogued only. |
| DreamCraft3D | Hierarchical text-to-3D research | https://github.com/deepseek-ai/DreamCraft3D | Check code, base models and training assets separately. Catalogued only. |
| HunyuanWorld | Text/image-conditioned explorable 3D world generation | https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0 | Verify exact release license, weights and output restrictions. Catalogued only. |

## Text-to-3D routes

Text-to-3D is not one uniform capability. Evaluate each pipeline honestly:
1. Direct text-conditioned 3D model.
2. Text-to-image followed by image-to-3D reconstruction.
3. Text-to-code followed by procedural geometry or CAD execution.
4. Text-to-scene graph followed by renderer/engine assembly.

Record which route is used; do not label an image-conditioned model as direct text-to-3D.

## Model intake fields

Record exact model and repository revision, checkpoint hash, input type, output representation, topology quality, UV support, PBR channels, mesh scale/units, geometry limits, VRAM/RAM, inference time, dependencies, license for code, license for weights, dataset provenance and commercial-use constraints.

## Asset validation

A generated mesh is a draft asset, not automatically a manufacturable or animation-ready model. Check watertightness, non-manifold edges, normals, self-intersections, polygon density, UV overlap, texture seams, scale, units, topology, rig deformation and target-engine import.
