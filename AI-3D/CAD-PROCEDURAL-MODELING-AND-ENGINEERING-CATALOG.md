# CAD, Procedural Modeling and Engineering Catalog

## Open engineering and procedural design tools

| Project | Capability | Upstream | Intake note |
|---|---|---|---|
| FreeCAD | Parametric mechanical CAD, assemblies, FEM workflows | https://github.com/FreeCAD/FreeCAD | LGPL/GPL components and add-ons; inspect exact release and bundled libraries |
| OpenSCAD | Script-driven solid modeling | https://github.com/openscad/openscad | GPL project; review libraries and exported assets |
| build123d | Python parametric CAD and geometry construction | https://github.com/gumyr/build123d | Apache-2.0 project listing; check dependencies |
| CadQuery | Python-based parametric CAD | https://github.com/CadQuery/cadquery | Apache-2.0 project listing; check geometry-kernel terms |
| Open CASCADE Technology | Geometry kernel, B-rep and CAD exchange | https://github.com/Open-Cascade-SAS/OCCT | LGPL 2.1 with exception; review exception and linked components |
| OpenUSD | Scene description, interchange and pipeline framework | https://github.com/PixarAnimationStudios/OpenUSD | Apache-2.0; plug-ins and assets separate |
| Blender Geometry Nodes | Procedural modeling and node-based geometry | https://github.com/blender/blender | GPL; assets and add-ons separate |
| Sverchok | Node-based procedural geometry for Blender | https://github.com/nortikin/sverchok | Verify current license and compatibility |
| CadQuery-editor | Browser-based CadQuery editor | https://github.com/CadQuery/CQ-editor | Check current maintenance and license |
| OpenVDB | Sparse volumetric data structures | https://github.com/AcademySoftwareFoundation/openvdb | MPL-2.0 project; dependencies separate |

## AI-assisted CAD workflow

1. Convert requirements into explicit dimensions, units, materials and constraints.
2. Generate a parametric script (build123d, CadQuery or OpenSCAD) rather than opaque geometry where possible.
3. Execute in an isolated environment with resource and file-system limits.
4. Recompute geometry and run validity checks.
5. Export STEP for CAD exchange and STL/3MF for fabrication only after review.
6. Compare dimensions and tolerances against the source specification.
7. Run finite-element, thermal, motion or manufacturability checks as appropriate.
8. Require qualified human review before using geometry in safety-critical or load-bearing applications.

## CAD interchange and engineering checks

Track STEP, IGES, STL, 3MF, DXF, glTF/GLB and USD separately. Record units, coordinate frames, tolerances, material assumptions, revision, kernel version and export settings. A visually correct mesh is not proof of a dimensionally valid CAD solid or certified part.
