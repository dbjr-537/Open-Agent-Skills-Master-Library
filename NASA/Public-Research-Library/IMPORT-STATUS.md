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
