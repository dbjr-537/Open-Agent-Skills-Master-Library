# NASA software catalog — access, release classes and import rules

## Official entry points
- NASA Software Catalog: https://software.nasa.gov/
- NASA open-source catalog repository: https://github.com/nasa/Open-Source-Catalog
- NASA code-sharing instructions: https://github.com/nasa/instructions
- NASA open data record for Open Source and General Resource Software: https://data.nasa.gov/dataset/open-source-and-general-resource-software

The NASA Software Catalog offers software at no charge, but no-cost availability does not mean every item is open source or unrestricted. NASA assigns a release class to each software package.

## Release classes to preserve in the catalog

| Release class | Meaning / handling |
|---|---|
| General Public Release | Broad public release; check item-specific terms. |
| Open Source Release | Approved for open-source collaboration under its stated license. Preserve license and upstream notices. |
| U.S. Release Only | U.S.-person restriction; do not mirror publicly or transfer onward unless the terms explicitly permit it. |
| U.S. and Foreign Release | Access may be subject to export-control eligibility and restrictions. |
| U.S. Government Purpose Release | Restricted to use on behalf of the U.S. government under applicable agreements. |
| Project / Interagency / NASA release | Access is limited to the named contract, agency or NASA personnel/contractors, as applicable. |

Some catalog entries provide direct download links; others require an account, a request to the relevant NASA Software Release Authority, and a signed Software Usage Agreement. The catalog FAQ says a granted download may be time-limited. Never automate restricted downloads or copy usage agreements into the public mirror without authorization.

## Import policy for this library

1. Store metadata for every discovered package: title, NASA case number, category, release class, center, version, source URL, license, access requirements and retrieval date.
2. For open-source releases, import source only when the repository/license allows redistribution; preserve complete upstream history where feasible, license files, notices and attribution.
3. For general-public releases, inspect the package's specific rights and terms before redistribution.
4. For restricted classes, store a metadata record and official request URL only. Do not store binaries, source, credentials or signed agreements.
5. Keep "free of charge", "publicly downloadable", "public domain" and "open source" as separate fields. They are not interchangeable.
6. Record SHA-256 checksums and source version for every binary that is legitimately mirrored.

## Useful NASA category filters
Aeronautics; autonomous systems; business/project management; crew/life support; data/image processing; data servers/handling; design/integration; electronics/electrical power; environmental science; materials/processes; operations; propulsion; structures/mechanisms; system testing; vehicle management.

## Import status
This is a policy and discovery guide. The existing `NASA/Official-Open-Source-Catalog/` folder contains the baseline NASA open-source catalog files. This guide does not claim that every item in the broader NASA Software Catalog has been downloaded or is eligible for redistribution.