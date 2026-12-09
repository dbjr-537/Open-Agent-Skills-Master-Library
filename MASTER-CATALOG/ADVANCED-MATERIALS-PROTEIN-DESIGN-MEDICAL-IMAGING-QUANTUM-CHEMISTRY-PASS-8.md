# Advanced Materials, Protein Design, Medical Imaging & Quantum Chemistry — Research Pass 8

**Research date:** 2026-12-09  
**Status:** catalog and rights screening. No third-party source trees, model weights, datasets, or binaries imported.

## A. Computational materials science and materials discovery

| Project | Upstream | Capability | License / intake |
|---|---|---|---|
| pymatgen | https://github.com/materialsproject/pymatgen | Python materials analysis: structures, phase diagrams, electronic structure and materials data workflows | Candidate; exact license file and dependency notices still need verification. |
| atomate2 | https://github.com/materialsproject/atomate2 | Reusable computational materials-science workflows, commonly composed with jobflow and atomistic simulation engines | Root license file fetched; its notice is a Berkeley Lab/Regents copyright notice. Preserve complete license terms and inspect dependencies before import. |
| Materials Project API | https://github.com/materialsproject/api | Programmatic access to computed materials data | Code and data terms are distinct; API use, data attribution, rate limits and dataset terms must be recorded separately. |
| jobflow | https://github.com/materialsproject/jobflow | Workflow framework for computational science and materials workflows | Candidate; verify exact current license before import. |
| Open-source molecular modeling directory | https://github.com/OpenSourceMolecularModeling/OpenSourceMolecularModeling.github.io | Discovery index for quantum chemistry and molecular modeling programs | Directory only; each linked program must be independently verified. |

## B. Quantum chemistry and quantum-classical chemistry

| Project | Upstream | Capability | License / intake |
|---|---|---|---|
| PySCF | https://github.com/pyscf/pyscf | Python-based electronic-structure and quantum-chemistry simulations | Root Apache-2.0 LICENSE fetched. |
| Microsoft QDK/Chemistry | https://github.com/microsoft/qdk-chemistry | C++/Python toolkit spanning molecular setup, classical electronic structure and quantum algorithm simulation | Public repository and MIT license are identified by GitHub; root LICENSE file path was not found in this spot-check. Verify canonical license file and all model/data dependencies. |
| PSI4 | https://github.com/psi4/psi4 | Open-source quantum chemistry package | Candidate; exact current license and component dependencies need verification. |
| CP2K | https://github.com/cp2k/cp2k | Atomistic simulations and electronic-structure methods | Candidate; verify exact license and bundled third-party library obligations. |
| ABINIT | https://github.com/abinit/abinit | First-principles electronic-structure calculations and materials properties | Candidate; verify exact license and current upstream revision. |

## C. Protein structure prediction and design

| Project | Upstream | Capability | License / intake |
|---|---|---|---|
| AlphaFold 2 | https://github.com/google-deepmind/alphafold | Protein structure prediction inference pipeline | Root Apache-2.0 code license fetched. Model parameters, databases and other assets have separate access/use terms. |
| AlphaFold 3 | https://github.com/google-deepmind/alphafold3 | Biomolecular interaction structure prediction | Root code LICENSE fetched as Apache-2.0; README explicitly restricts model parameter access to parameters received directly from Google and subjects use to separate WEIGHTS_TERMS_OF_USE. Do not treat model weights as unrestricted open source. |
| ProteinMPNN | https://github.com/dauparas/ProteinMPNN | Protein sequence design conditioned on backbone structures | Root MIT LICENSE fetched. Model weights and training-data provenance still need separate review. |
| Boltz | https://github.com/jwohlwend/boltz | Biomolecular structure and interaction prediction model family | Candidate; verify current official repository, code license, model-weight terms, and datasets before any import. |
| ColabFold | https://github.com/sokrypton/ColabFold | Accessible protein-folding workflow built around established prediction methods | Candidate; inspect current license, model sources, databases, and service terms. |
| ProteinGym | https://github.com/OATML-Markslab/ProteinGym | Benchmark suite for protein fitness prediction | Benchmark code, benchmark data and underlying experimental datasets require separate rights and citation records. |

## D. Medical imaging, neuroimaging and image computing

| Project | Upstream | Capability | License / intake |
|---|---|---|---|
| MONAI | https://github.com/Project-MONAI/MONAI | Open-source AI toolkit for medical imaging, deep learning and imaging workflows | Root Apache-2.0 LICENSE fetched. |
| TorchIO | https://github.com/TorchIO-project/torchio | Medical-image loading, preprocessing, augmentation and patch-based sampling | Root Apache-2.0 LICENSE fetched. |
| Nilearn | https://github.com/nilearn/nilearn | Statistical learning, functional connectivity and visualization for neuroimaging | Root BSD-style license fetched. |
| 3D Slicer | https://github.com/Slicer/Slicer | Medical image visualization, segmentation, registration and image computing | Candidate; verify current license, extension ecosystem and bundled components. |
| NiBabel | https://github.com/nipy/nibabel | Read/write neuroimaging data formats such as NIfTI and GIFTI | Candidate; verify exact current license. |
| FreeSurfer | https://github.com/freesurfer/freesurfer | Structural and functional neuroimaging analysis | License is not a simple permissive OSI license; review current license and use conditions before redistribution. |
| MRIQC | https://github.com/nipreps/mriqc | Automated MRI quality control and reports | Candidate; verify exact license and model/data dependencies. |

## E. Multicellular and physiological simulation

| Project | Upstream | Capability | License / intake |
|---|---|---|---|
| PhysiCell | https://github.com/MathCancer/PhysiCell | Physics-based agent-based simulation of 3D multicellular systems and tissue environments | README and code located; root LICENSE file was not found in this check. Metadata-only until exact licensing is confirmed. |

## F. Rights, safety and reproducibility requirements

1. **Code is not data.** Keep separate license/provenance entries for source code, model weights, pretrained checkpoints, databases, benchmark sets, experimental data, images, papers and external APIs.
2. AlphaFold 3 is a key example: the code repository's Apache-2.0 license does not make the model parameters freely downloadable or unrestricted. The upstream README limits model-parameter access and points to separate terms.
3. Protein-design and biomedical models produce hypotheses and predictions, not proof of function, safety, efficacy or clinical validity. Require experimental validation and domain review.
4. Never use generated protein sequences, compounds, or biomedical outputs as evidence of safety or suitability for human use without appropriate experimental and regulatory review.
5. For clinical images and biomedical datasets, track consent, privacy, de-identification, provenance, permitted purpose, jurisdiction and data-use agreements. Do not place patient data in a public repository.
6. Pin releases/commits and record environment lockfiles, accelerator requirements, tests, model checksums and dataset versions.
7. Preserve original upstream directories and notices. Import full source trees only when the applicable license and all material third-party notices permit redistribution.

## Research references

- Materials Project organization: https://github.com/materialsproject
- Open-source molecular modeling catalog: https://github.com/OpenSourceMolecularModeling/OpenSourceMolecularModeling.github.io
- Bioinformatics software directory: https://github.com/yuanx749/awesome-bioinformatics-software
- MRI software directory: https://github.com/sbu-physics-mri/mri-repos
- Open Source Imaging project catalog: https://www.opensourceimaging.org/projects/projects-categorized/
- Protein design GitHub topic: https://github.com/topics/protein-design

