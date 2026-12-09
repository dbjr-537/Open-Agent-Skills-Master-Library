# NASA Public Research Library

A subject-organized research collection built from NASA's publicly accessible Scientific and Technical Information (STI) records, especially the NASA Technical Reports Server (NTRS).

## Scope

This collection covers robotics; autonomous systems; engines and propulsion; aircraft and aerodynamics; automotive and electrified transport; materials, elements, alloys and composites; light, lasers, optics and photonics; sound, acoustics, vibration and ultrasound; electromagnetic fields, RF, microwave and transmission; manufacturing, testing and nondestructive evaluation; and books, manuals and historical technical reports.

## Folder map

- `01_Robotics_and_Autonomous_Systems/`
- `02_Engines_Combustion_and_Propulsion/`
- `03_Aircraft_Aerodynamics_and_Flight_Systems/`
- `04_Automotive_Electric_Vehicles_and_Motors/`
- `05_Materials_Elements_Alloys_and_Composites/`
- `06_Light_Lasers_Optics_Photonics_and_LiDAR/`
- `07_Sound_Acoustics_Vibration_and_Ultrasound/`
- `08_Magnetic_Electromagnetic_RF_and_Transmission/`
- `09_Manufacturing_Testing_and_NDE/`
- `10_Books_Handbooks_and_Historical_Reports/`
- `catalog/`
- `scripts/`
- `policy/`

## Start here

- `catalog/SEED_CATALOG.md`: curated initial reading list with NTRS document IDs and official citation links.
- `catalog/seed_records.json`: machine-readable seed metadata.
- `scripts/ntrs_harvester.py`: respectful NTRS API metadata harvester; document downloads are opt-in and require rights checks.
- `policy/rights-and-mirroring.md`: public availability, copyright, export-control, redistribution and attribution rules.

## Important distinctions

"Public" in NTRS means the record is publicly accessible. It does not automatically mean the full text is public domain or may be republished. Some records are metadata-only, third-party copyrighted, or later redistributed with changed availability. This library therefore stores citation records and official links by default. Full-text files should be mirrored only when the individual record's rights and current redistribution status allow it.

NASA's STI API documentation says its public API is limited to 500 requests per 15 minutes and 10,000 records per query; it also expects redistribution checks at least weekly and recommends citation URLs rather than full-text copies whenever possible.

## Official sources

- NTRS: https://ntrs.nasa.gov/
- NTRS public API documentation: https://sti.nasa.gov/docs/20221122_OpenAPI_Documentation.pdf
- NASA STI portal: https://sti.nasa.gov/
- NASA Open Data: https://data.nasa.gov/

NASA STI attribution requested by NASA: "Data provided by NASA Scientific and Technical Information Program (https://ntrs.nasa.gov/api/openapi/)."

## Current import status

Initial curated index and harvesting tools are committed. This is the beginning of the collection, not a claim that all 650,000+ NTRS records or all full-text documents have been downloaded.
