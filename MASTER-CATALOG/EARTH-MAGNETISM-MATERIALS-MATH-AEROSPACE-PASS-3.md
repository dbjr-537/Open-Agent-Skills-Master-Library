# Earth, Magnetism, Materials, Mathematics & Aerospace — Research Pass 3

**Research date:** 2026-12-09  
**Status:** Sources and candidate leads catalogued; no third-party source trees or datasets imported by this pass.

This pass prioritizes authoritative data providers, documented APIs, open learning materials, and candidate software leads. A public download or API does not automatically grant permission to mirror or redistribute the complete data. Check each source's license, terms, attribution requirements, rate limits, and export restrictions before bulk copying.

## 1. Earth science and geomagnetism

| Resource | Coverage / useful material | Access / intake notes |
|---|---|---|
| USGS Geomagnetism data | Ground observatory magnetic-field measurements, derived products, geomagnetic disturbance research | API supports JSON and IAGA2002; request limits apply. API documentation: https://www.usgs.gov/tools/web-service-geomagnetism-data |
| USGS Geomagnetism data portal | Data downloads, plots, programmatic access and specialized data requests | Start here: https://www.usgs.gov/programs/geomagnetism/data |
| USGS observatories | Observatory locations and measurement context | https://www.usgs.gov/programs/geomagnetism/science/observatories |
| NOAA NCEI Geomagnetism | Geomagnetic archives, IGRF, WMM/WMMHR, magnetic anomaly and airborne/marine magnetic products | https://www.ncei.noaa.gov/products/geomagnetic-data ; check current cloud-migration notices before relying on access |
| NASA Earthdata | Earth observation datasets and science data tools | https://www.earthdata.nasa.gov/ |
| NASA Open Data | NASA public datasets and APIs | https://data.nasa.gov/ |
| USGS data catalog | Earth, land, water, geology and geospatial data | https://data.usgs.gov/ |
| NOAA data catalog | Weather, climate, ocean and environmental datasets | https://www.noaa.gov/information-technology/open-data-dissemination |

### Magnetic research subdirectory

Organize future material under:
- Earth's main magnetic field and secular variation
- Geomagnetic observatory time series
- Magnetic storms, disturbances and space weather
- Magnetic declination, inclination and field intensity
- Crustal magnetic anomalies and geophysical surveys
- Magnetotellurics and natural electromagnetic fields
- Geoelectric fields and geomagnetically induced currents
- Magnetometers, calibration, noise and signal processing
- Magnetic materials, hysteresis, permeability and coercivity
- Electromagnetic theory, coils, motors, generators and sensors
- Spectrometry and measurement methods

Keep measured observations, modeled fields, simulations and theoretical papers in separate categories. Record units, coordinate reference frame, sampling interval, instrument, calibration, uncertainty and provenance.

## 2. Elements, chemistry and materials

| Resource | Coverage / useful material | Access / intake notes |
|---|---|---|
| NIST Periodic Table | Critically evaluated atomic properties for the elements | https://www.nist.gov/pml/periodic-table-elements ; NIST page identifies June 2024 as its last update |
| PubChem | Chemical substances, compounds, structures and bioassay information | https://pubchem.ncbi.nlm.nih.gov/ ; review PUG REST/API terms and record-level provenance |
| NIST Chemistry WebBook | Thermochemical and spectroscopic reference data | https://webbook.nist.gov/chemistry/ |
| Materials Project | Computed inorganic materials structures and properties | https://materialsproject.org/ ; free data access through APIs, account API key required |
| Materials Project API client | Python client for programmatic Materials Project access | https://github.com/materialsproject/api ; install and version pin the official `mp-api` client |
| Materials Project bulk data | Download methods and data access documentation | https://docs.materialsproject.org/downloading-data/how-do-i-download-the-materials-project-database |
| NOMAD | Materials science data repository and analysis ecosystem | https://nomad-lab.eu/ |
| Crystallography Open Database | Open-access crystal structures | https://www.crystallography.net/cod/ |

### Materials and magnetism topics

- Element properties, isotopes, electron configuration and atomic spectra
- Chemical bonds, reactions, thermodynamics and kinetics
- Crystal structures, phase diagrams and defects
- Ferromagnetic, ferrimagnetic, antiferromagnetic and paramagnetic materials
- Magnetic domains, hysteresis loops and temperature dependence
- Superconductivity and magnetic levitation research
- Electromagnetic properties, dielectric response and conductivity
- Alloy design, composites, ceramics, polymers and metamaterials
- Computational methods: DFT, molecular dynamics and finite-element analysis

Do not treat computed properties as experimental measurements. Preserve calculation method, functional, pseudopotential, convergence settings, source structure and uncertainty where available.

## 3. Mathematics and technical learning

| Resource | Coverage | Access |
|---|---|---|
| MIT OpenCourseWare Mathematics | Calculus, differential equations, probability, statistics, algebra, topology and more | https://ocw.mit.edu/search/?d=Mathematics |
| MIT OpenCourseWare online textbooks | Free course materials and selected textbooks | https://ocw.mit.edu/courses/ |
| OpenStax | Open textbooks including algebra, calculus, statistics and physics | https://openstax.org/subjects/math |
| Mathematics LibreTexts | Open mathematics textbooks and references | https://math.libretexts.org/ |
| AIM Open Textbooks | Curated open mathematics textbooks | https://www.aimath.org/textbooks/ |

Suggested learning taxonomy:
- Arithmetic, algebra, geometry and trigonometry
- Calculus: single-variable, multivariable and vector
- Linear algebra, matrices, tensors and numerical methods
- Differential equations, dynamical systems and control
- Probability, statistics, uncertainty and experimental design
- Discrete mathematics, logic, graph theory and algorithms
- Complex analysis, Fourier analysis and signal processing
- Optimization, operations research and scientific computing

For every book/course, capture author, institution, edition, license, source URL, downloadable formats and whether redistribution or adaptation is allowed.

## 4. Aerospace, spacecraft and propulsion research

| Resource | Coverage / useful material | Access / intake notes |
|---|---|---|
| NASA Technical Reports Server (NTRS) | NASA/NACA reports, papers, books, conference papers, patents and multimedia | https://ntrs.nasa.gov/ ; inspect each record's access and rights metadata |
| NASA Software Catalog | NASA-developed software and software release information | https://software.nasa.gov/ ; software availability and license vary by item |
| NASA Open Data | Public NASA datasets and APIs | https://data.nasa.gov/ |
| NASA ADS | Aerospace and astrophysics scholarly literature discovery | https://ui.adsabs.harvard.edu/ |
| ESA Open Access | European Space Agency publications and open resources | https://www.esa.int/ |

### Aerospace report taxonomy

- Spacecraft systems engineering and mission architecture
- Structures, materials, thermal control and radiation protection
- Guidance, navigation, control and attitude determination
- Orbital mechanics, trajectory analysis and mission design
- Propulsion system architecture and performance analysis
- Rocket engine thermodynamics and combustion research
- Nozzle flow, turbomachinery and feed-system engineering
- Cryogenic fluid management and propellant storage
- Electric propulsion and plasma systems
- Vibration, acoustics, fatigue and structural dynamics
- Testing, instrumentation, reliability and failure analysis
- Space environment, magnetic fields and charged-particle interactions

Collect reports and educational/simulation software as research resources. Preserve report identifiers, authors, publication dates, contract/grant numbers, abstracts, full-text links, rights statements and source metadata. Do not assume every NASA-hosted item is public domain or redistributable; verify the specific item.

## 5. GitHub candidate discovery — preliminary leads

The GitHub repository search connector returned weak or empty matches for several specialized queries in this pass. The following are **discovery leads only**, not endorsed or license-verified imports:

| Candidate | Upstream | Status |
|---|---|---|
| Materials Project API | https://github.com/materialsproject/api | Official client lead; inspect license, releases and dependencies before import |
| Rocket Pogo Effect Simulation | https://github.com/Rishit-katiyar/Rocket_Pogo_Effect_Simulation | Search result lead; inspect code, documentation, license and technical validity |
| rocket-propulsion-simulation | https://github.com/ghostsyntax-28/rocket-propulsion-simulation | Search result lead; inspect code, documentation, license and technical validity |
| aerospace-sim | https://github.com/ntnnnnnn/aerospace-sim | Search result lead; inspect code, documentation, license and technical validity |
| Periodic-table-database | https://github.com/Rabb-hemery/periodic-table-database | Search result lead; inspect source data provenance and license |

No relevant GitHub results were verified in this search for a high-quality geomagnetism observatory dataset, botanical phytochemistry database or general computational-materials platform. Prefer the official USGS, NOAA, NIST, PubChem, Materials Project, NOMAD and Kew/GBIF sources over weakly documented clones until stronger repository candidates are found.

## 6. Next discovery queue

1. Search GitHub, GitLab and Bitbucket for geomagnetic observatory ingestion, magnetometer analysis, magnetic-field modeling and electromagnetic simulation.
2. Search for periodic-table datasets with explicit source provenance and redistribution licenses.
3. Identify mature open-source computational chemistry/materials tools and their test suites.
4. Identify plant taxonomy, herbarium, phytochemistry and medicinal-plant datasets; distinguish traditional-use records from clinical evidence.
5. Find high-quality aerospace simulation projects and NASA reports with accessible full text and clear rights.
6. Build reproducible download scripts only after confirming API terms, authentication, rate limits and data versioning.
7. Add source-specific metadata and import logs for every actual file or repository copied.

## 7. Import and quality status

- This pass adds research references and preliminary candidate URLs only.
- No third-party repository source tree was cloned or copied by this pass.
- No bulk dataset mirror was created.
- License and provenance checks remain mandatory before redistribution.
- Keep every imported upstream project in its own folder and retain its original notices.
