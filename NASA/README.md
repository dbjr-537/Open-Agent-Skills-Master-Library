# NASA Free and Open-Source Software Research

Research date: 2026-12-09

Scope: official NASA catalogs, NASA APIs, NASA technical publications, and NASA-maintained open-source listings. This is a discovery register, not a claim that every item is unrestricted or commercially reusable.

## Primary official catalogs

- NASA Software Catalog: https://software.nasa.gov/
  - Hundreds of software products are offered at no charge.
  - A no-cost listing is not automatically open source or unrestricted. Check each entry's release type and any Software Usage Agreement or access requirements.
  - Categories include Autonomous Systems, Data and Image Processing, Data Servers/Processing/Handling, Design and Integration Tools, Materials and Processes, Operations, Structures and Mechanisms, System Testing, and Aeronautics.
- NASA Open Source Code Catalog: https://code.nasa.gov/
  - Catalog of NASA code approved for open-source release by a NASA Software Release Authority.
- NASA Open-Source-Catalog source repository: https://github.com/nasa/Open-Source-Catalog
  - Official NASA-maintained metadata catalog; contains catalog.json and project metadata/schema files.
- NASA API portal: https://api.nasa.gov/
  - Developer-friendly NASA APIs; unauthenticated exploration is available, and a developer key increases default rate limits.
- NASA Technical Reports Server (NTRS): https://ntrs.nasa.gov/
  - NASA technical reports and publications available for public discovery/download at no charge.
- NASA books and publications directory: https://www.nasa.gov/headquarters/library/find/books/

## Verified AI / machine-learning / autonomy leads

| Project | What it does | Source / access notes |
|---|---|---|
| Interactive Data Analyzer and Reviewer for Machine Learning Systems (NPO-51147-1) | Lightweight framework for inspecting data and operationalizing machine-learning systems | NASA Software Catalog entry identifies release type as Open Source: https://software.nasa.gov/software/NPO-51147-1 |
| ACCEPT — Adverse Condition & Critical Event Prediction Toolbox | Open-source machine-learning code for model development, including regression, detection, and fidelity analysis | NASA code catalog search result links a downloadable archive: https://code.nasa.gov/?q=m |
| ADAPT — Advanced Diagnostics and Prognostics Testbed | Diagnostics/prognostics testbed and associated data lead | NASA code catalog search result: https://code.nasa.gov/?q=m ; inspect the project record and archive contents before importing |
| AprilNav | Mobile indoor real-time landmark navigation system | Listed in NASA's open-source catalog under autonomous systems/navigation: https://code.nasa.gov/?tag=Tools ; source repository: https://github.com/nasa/AprilNav |
| Mission Simulation Toolkit (MST) | Mission simulation toolkit | Listed under NASA autonomous systems: https://code.nasa.gov/?tag=Autonomous+Systems ; project page: https://ti.arc.nasa.gov/opensource/projects/mission-simulation-toolkit/ |
| xGDS — Exploration Ground Data Systems | Web software for integrating sensor, robot, ROV, mobile-device, and human-observation data into maps and collaborative displays | NASA catalog lists Apache License 2.0: https://code.nasa.gov/?tag=Ground+Data+Systems ; source organization: https://github.com/xgds |

## Other NASA software worth evaluating

- Mixed Reality Engineering Toolkit (MRET): AR/VR tools for spacecraft design integration, mission telemetry, hardware integration/testing, and tele-robotic operations. Catalog entry: https://software.nasa.gov/
- WINGDES2: wing design and analysis code for subsonic and supersonic applications. Catalog entry: https://software.nasa.gov/
- NASA Open-Source-Catalog data: https://github.com/nasa/Open-Source-Catalog/blob/master/catalog.json
- NASA software catalog download: use the official download link on https://software.nasa.gov/ and retain each item's release metadata.

## API and data integration leads

- NASA API portal: https://api.nasa.gov/
- NASA Image and Video Library API: documented through the NASA API portal; supports media search and asset retrieval.
- NASA Open Science Data Repository API: searchable study metadata and downloadable data-file metadata; documentation is linked from the NASA API portal.
- NASA data catalog: https://data.nasa.gov/
- NASA Earthdata: https://www.earthdata.nasa.gov/
- NASA Science data archives and API directory: https://www.nasa.gov/research-archives-tools-research-archives/

## Books, manuals, and technical learning material

- NASA Technical Reports Server: https://ntrs.nasa.gov/ — search for AI/ML, autonomy, robotics, software engineering, guidance/navigation/control, simulation, materials, and systems engineering.
- NASA History publications and books: https://www.nasa.gov/headquarters/library/find/books/
- NASA Software Catalog FAQ and release rules: https://software.nasa.gov/

## AI models, LLMs, agents, GenAI, and bots — findings

This search surfaced NASA machine-learning tools, autonomy/navigation software, simulation systems, data integration tools, and APIs. It did **not** verify a NASA-hosted general-purpose foundation LLM, openly downloadable general chat model, or packaged multi-agent/GenAI chatbot platform in the official NASA catalogs reviewed. Keep searching NASA project metadata, NASA GitHub repositories, and NTRS for specialized scientific ML models, trained weights, inference code, and research prototypes. Do not label ordinary ML toolkits as LLMs or agents.

## Import and compliance rules for this collection

1. Import complete upstream repositories only when their license and redistribution terms permit it; preserve LICENSE, NOTICE, attribution, and original directory structure.
2. For NASA Software Catalog entries, record release type exactly. Separate Open Source Release from General Public Release, U.S. Release Only, U.S. and Foreign Release, and U.S. Government Purpose Release.
3. Do not mirror restricted software, export-controlled material, or software requiring a government contract unless the required authorization is established.
4. For datasets and model weights, record source, terms, size, version, checksum where available, and download instructions. Prefer links or manifests for very large assets.
5. Record each project as one of: verified open source; free but access-controlled; public data/API; publication/manual; or lead requiring further verification.

## Official references

- https://software.nasa.gov/
- https://code.nasa.gov/
- https://github.com/nasa/Open-Source-Catalog
- https://api.nasa.gov/
- https://ntrs.nasa.gov/
- https://data.nasa.gov/dataset/open-source-and-general-resource-software
