# NASA Public Research Library — Import Status

Updated: 2026-12-09

## Committed

- Research library structure with ten subject collections.
- Curated seed index of 23 NASA NTRS research records.
- Machine-readable seed metadata.
- NASA NTRS API harvester for topic searches and catalog generation.
- Rights and redistribution policy.
- Harvester's optional PDF mode is disabled by default and now requires the API metadata to explicitly say `PUBLIC_USE_PERMITTED`, `PUBLIC`, `DOCUMENT_AND_METADATA`, no EAR/ITAR controls, and `thirdPartyContentCondition=NO`. Even then, inspect the PDF for third-party material and monitor redistribution changes.

## Scope of initial seed index

Robotics/autonomy; aircraft engines and propulsion; electrified aircraft; automotive hybrid and electric drivetrains; composite materials and manufacturing; acoustic/ultrasonic NDE; and laser/LiDAR/photonics.

## What has not been copied

- No complete NTRS archive has been downloaded.
- No PDFs have been mirrored in this commit.
- No restricted or registered-only records are included.
- No record is assumed reusable solely because its NTRS page is public.

The initial research index is a starting batch. The NTRS service describes a much larger archive; broad automated harvesting must be run in bounded queries and kept synchronized with NASA's redistribution endpoint.

## Links

- [Seed catalog](catalog/SEED_CATALOG.md)
- [Machine-readable seed records](catalog/seed_records.json)
- [NTRS harvester](scripts/ntrs_harvester.py)
- [Rights and mirroring policy](policy/rights-and-mirroring.md)
- [NASA NTRS](https://ntrs.nasa.gov/)
- [NASA STI API documentation](https://sti.nasa.gov/docs/20221122_OpenAPI_Documentation.pdf)


## Expansion batches committed on 2026-12-09

- `01_Robotics_and_Autonomous_Systems/EXPANSION-BATCH-02.md`: nine additional 2024–2026 records covering LASAR robotic laser welding, ABDOM-N, soft-robot control, ARMADAS multi-agent construction and Valkyrie humanoid demonstrations.
- `02_Engines_Combustion_and_Propulsion/EXPANSION-BATCH-03.md`: eight records on hybrid-electric turbofans, engine transient control, distributed electric propulsion, superconducting electrical systems and low-NOx combustors.
- `07_Sound_Acoustics_Vibration_and_Ultrasound/EXPANSION-BATCH-04.md`: four records/resources on lithium battery ultrasonic/guided-wave NDE, NASA NDE capabilities, EMAT and ceramic matrix composites.
- Machine-readable indexes: `catalog/robotics-expansion-batch-02.json` and `catalog/propulsion-waves-materials-batches-03-04.json`.

These are catalog/index additions. No new PDF, PPTX or video binaries were copied in these batches. Records with Public Use Permitted metadata are identified as candidates for later mirroring, subject to inspecting the full document for third-party material and checking current redistribution status.


- `05_Materials_Elements_Alloys_and_Composites/EXPANSION-BATCH-05.md`: eleven additional records on CFRP pressure vessels, cryogenic composite durability, polymer fracture toughness, aluminum-lithium alloys, niobium alloys and additive manufacturing readiness.
- `06_Light_Lasers_Optics_Photonics_and_LiDAR/EXPANSION-BATCH-05.md`: lidar, laser modulation, fiber-optic wavefront sensing and coherent optical communications.
- Machine-readable index: `catalog/materials-optics-expansion-batch-05.json`.

These are research indexes and citations. No new binaries were downloaded in this batch. Metadata-only rights screening is conservative; full document inspection remains necessary before reuse.


## Expansion batches 06–07 — 2026 AI/autonomy and propulsion

- Added `11_AI_ML_Agents_LLMs_and_Autonomy/EXPANSION-BATCH-06.md` with eight NASA NTRS records covering multi-agent swarms, NASA engineering AI, lunar construction autonomy, locally hosted LLM/edge robotics (REACH), distributed spacecraft autonomy, GenAI, and AI-assisted verification.
- Added `catalog/ai-autonomy-expansion-batch-06.json` with machine-readable records for the AI/autonomy batch.
- Added `02_Engines_Combustion_and_Propulsion/EXPANSION-BATCH-07.md` with five NASA NTRS records covering nuclear propulsion readiness, high-power nuclear electric propulsion, Hall thrusters, and electrified aircraft thrust allocation.
- All items in these two batches were indexed with official NTRS source links and checked for Public Use Permitted in the NTRS record metadata at time of review.
- These are metadata/source-link imports only. No PDF binaries were downloaded or mirrored in these batches.
- The new AI/autonomy folder expands the collection from ten to eleven subject collections.


## Expansion batches 08–10 — spacecraft and end-to-end space transportation

- Added `12_Spacecraft_Engineering_Design_and_Development/EXPANSION-BATCH-08.md`: spacecraft technology surveys, systems/structures design, spacecraft thermal architecture, orbital-transfer vehicle design, low-thrust trajectory design, and a historical spacecraft configuration engineering drawing source.
- Added `13_Launch_Vehicles_Rockets_Engines_and_Testing/EXPANSION-BATCH-09.md`: rotating-detonation rocket engine research, SLS/RS-25 development, solid motor performance, Artemis flight-test lessons, launch-vehicle structures and manufacturing.
- Added `14_Rocket_Propellants_Cryogenics_and_In_Space_Refueling/EXPANSION-BATCH-10.md`: solid-propellant evaluation, cryogenic propellant transfer, low-gravity LOX flow modeling, no-vent fill, tank boil-off control, CFD validation and microgravity gas-free fluid transfer.
- Added `catalog/space-transport-expansion-batches-08-10.json` with structured records and official NASA NTRS links.
- The three new collections expand the research library to fourteen subject collections.
- These are metadata/source-link imports only. No PDF, DOCX, PPTX or blueprint-image binaries were copied in these batches.
- Rights vary by record. Items with government-use-only language, possible third-party copyright, or unclear terms remain linked rather than mirrored.


## Expansion batch 11 — spacecraft GN&C and propulsion component testing

- Added `15_Spacecraft_Guidance_Control_and_Propulsion_Testing/EXPANSION-BATCH-11.md` with NASA NTRS records on spacecraft guidance/navigation/control, small-spacecraft technology, nuclear-propulsion cold-flow validation, rocket injectors, gas generators, thrust chambers, turbopumps, launch-vehicle staging and flight-test correlation.
- Added `catalog/spacecraft-gnc-propulsion-testing-batch-11.json` with 15 structured source records.
- This adds a fifteenth subject collection to the NASA Public Research Library.
- The batch is an index/source-link import. No new PDFs, CAD files or image binaries were copied. Records with uncertain or third-party rights remain link-only; even Public Use Permitted records require full-document review before mirroring.


## Expansion batch 12 — NASA CAD, engineering drawings, blueprints and 3D models

- Added `16_CAD_Engineering_Drawings_Blueprints_and_3D_Models/README.md` with official NASA source portals for 3D models, spacecraft visuals, historical rocket-engine test-facility drawings, HAER documentation, facility systems and propulsion test capabilities.
- Added `catalog/cad-drawings-blueprints-3d-models.json` with nine structured source records.
- This expands the NASA Public Research Library to sixteen subject collections.
- Source links are indexed only; no CAD, STL, STEP, PDF or image binaries were downloaded or copied in this batch. Per-asset rights, units, scale, revision and engineering validity must be checked before reuse.


## Expansion batches 13–14 — magnetics and Earth system science

- Added `17_Magnetics_Electromagnetic_Manipulation_and_Spectrometry/EXPANSION-BATCH-13.md` covering magnetic levitation, active/passive bearings, electromagnetic reaction spheres, magnetic fluid/propellant manipulation, magnetometer families, magnetic fluctuations, plasma waves, calibration and the Alpha Magnetic Spectrometer.
- Added `catalog/magnetics-electromagnetic-spectrometry-batch-13.json` with 17 structured NASA technical and mission records.
- Added `18_Earth_System_Science_Geophysics_and_Motion/README.md` organizing Earth-system sources across atmosphere, climate, land, hydrology, oceans, cryosphere, solid Earth/geodesy, biosphere, Sun–Earth interactions and hazards. It also indexes NASA Earthdata, DAACs, geomagnetic observations, GOES and MMS magnetometer data.
- Added `catalog/earth-system-geophysics-motion-batch-14.json` with ten official NASA data and source portals.
- These additions expand the NASA Public Research Library to eighteen subject collections.
- These are source-index/documentation additions, not bulk downloads of data archives or report binaries. Record-level rights and dataset-specific citation/usage conditions remain in force.


## Expansion batches 15–17 — magnetic engineering, engine dynamics and Earth observation

- Added `17_Magnetics_Electromagnetic_Manipulation_and_Spectrometry/EXPANSION-BATCH-15.md` with NASA records on magnetic actuator modeling, superconducting/magnetostrictive systems, magnetic suspension, magnetic gearing and high-field electromagnets.
- Added `19_Engine_Dynamics_Frequency_Vibration_and_Resonance/README.md` as a nineteenth subject collection. It indexes NASA research on rotor dynamics, whirl, critical speeds, modal analysis, blade forced response, flutter, unsteady turbomachinery flow and vibration measurement.
- Added `18_Earth_System_Science_Geophysics_and_Motion/EXPANSION-BATCH-17.md` with mission-level Earthdata entry points for GRACE/GRACE-FO, SWOT, ICESat-2, radar deformation and geospatial data ingestion.
- The NASA Public Research Library now has nineteen subject collections.
- These are research indexes/source links, not raw dataset or binary imports. No new PDFs, CAD, HDF5, netCDF, GeoTIFF or sensor files were copied. Check rights and collection metadata before mirroring or automated downloads.


## NASA 3D asset source integration

- Added `NASA/Upstream-Assets/README.md` and `.gitmodules`.
- Pinned `NASA/Upstream-Assets/NASA-3D-Resources` to the official `nasa/NASA-3D-Resources` repository at upstream revision `11ebb4ee043715aefbba6aeec8a61746fad67fa7`.
- The Git submodule retains upstream history and asset structure. Clone with `git clone --recurse-submodules` to retrieve the models.
- This is a source integration, not a claim that the model binaries have been copied into the main repository. Review NASA usage guidance and asset-specific notices before commercial redistribution.
