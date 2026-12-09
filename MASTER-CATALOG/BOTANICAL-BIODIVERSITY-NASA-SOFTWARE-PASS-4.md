# Botanical Data, Biodiversity APIs & NASA Software — Research Pass 4

**Research date:** 2026-12-09  
**Status:** Official sources and preliminary software leads catalogued; no third-party data or source trees imported.

## 1. Botanical taxonomy and biodiversity

| Source | What it provides | Access and data-handling notes |
|---|---|---|
| Kew — Plants of the World Online (POWO) | Worldwide vascular-plant taxonomy, identification, images, distribution, traits, threat status, molecular phylogenies and uses | https://powo.science.kew.org/ ; digitized information is contributed by Kew and partner institutions; confirm terms for reuse or bulk redistribution |
| GBIF | Global biodiversity occurrence records and dataset discovery | https://www.gbif.org/ ; API documentation: https://techdocs.gbif.org/en/openapi/ |
| GBIF occurrence API | Query occurrence records, metadata and downloads | https://techdocs.gbif.org/en/openapi/v1/occurrence ; search pagination has limits; use asynchronous download for larger datasets |
| GBIF download API | Registered-user bulk downloads in Simple CSV, Darwin Core Archive and other formats | https://techdocs.gbif.org/en/data-use/api-downloads ; retain DOI, citations and record-level rights metadata |
| USDA PLANTS Database | U.S. plant names, taxonomy, symbols, checklists, distributions, characteristics, images and references | https://plants.sc.egov.usda.gov/home/ ; public checklist downloads are available at https://plants.sc.egov.usda.gov/downloads |
| World Flora Online | Global plant checklist and taxonomic reference | https://www.worldfloraonline.org/ |
| Kew — Plants of the World Online about | Describes the scope and partner-contributed data model | https://powo.science.kew.org/about |

### Botanical research data model

Store these as distinct, linked entities:
- Taxon names and synonyms, with taxonomic authority and accepted-name status
- Occurrence observations, specimen records and collection metadata
- Herbarium vouchers, images and geospatial provenance
- Plant traits, habitats, range and conservation status
- Chemical constituents and analytical evidence
- Traditional-use reports and ethnobotanical citations
- Preclinical studies, clinical trials and systematic reviews

Do not collapse traditional-use claims, in-vitro results, animal studies and human clinical evidence into one undifferentiated “medicinal” field. Preserve study type, species identification, plant part, preparation, dose, route, population, outcome, limitations and citation. Include toxicity, contraindications and interaction flags only when supported by reliable evidence.

### Bulk-download controls

- GBIF bulk downloads require an authenticated registered account and are asynchronous.
- Retain the download DOI and citation metadata.
- GBIF Darwin Core Archive packages can include rights and citations files; preserve them alongside the data.
- Never remove original dataset attribution or license statements when combining occurrence records.
- USDA public plant checklist files are useful for a first U.S.-focused taxonomic index, but they are not a global medicinal-plant evidence database.

## 2. NASA software catalog and release controls

NASA's Software Catalog: https://software.nasa.gov/

Useful categories include propulsion, materials and processes, structures and mechanisms, autonomous systems, design/integration tools, electronics/electrical power, testing, aeronautics, environmental science and data processing.

Important access distinction:
- NASA describes catalog software as available at no charge, but no-cost access does not mean every item is open source or unrestricted.
- Each entry has a release type. Examples include General Public Release, Open Source Release, U.S. Release Only, U.S. and Foreign Release, and U.S. Government Purpose Release.
- Some entries require an account and a software request routed to a Software Release Authority.
- Some are limited to government contractors or specific government purposes; some have export or other access restrictions.
- Only treat an item as an open-source import when its specific listing identifies an appropriate open-source release and provides license/terms.

NASA's Propulsion category includes engine and motor performance analysis and propellant/cryogenic software. Some listed products are marked U.S. Release Only, so they must not be catalogued as universally downloadable open source without checking the individual record.

Useful pages:
- https://software.nasa.gov/
- https://software.nasa.gov/software/category/propulsion
- https://www.nasa.gov/software/

## 3. GitHub discovery results — preliminary only

The GitHub repository search connector returned no strong, clearly established repositories for GBIF Python tooling, phytochemistry datasets, NASA propulsion simulation or magnetometer analysis in this pass.

Preliminary leads:
| Candidate | Upstream | Assessment |
|---|---|---|
| Plant Database / Plant Identification API | https://github.com/toolsappsinfo/plant-database-plant-identification-api | Search result only; inspect repository contents, license, provenance, data source and maintenance before considering import |
| Trefle API directory record | https://github.com/api-evangelist/trefle | Directory/metadata lead, not verified as the official Trefle API implementation; do not treat as primary data source |

For production ingestion, prefer the official GBIF API and source datasets over third-party wrappers until a wrapper's provenance, license, security and maintenance are verified.

## 4. Next actions

1. Identify official Kew/POWO data access and reuse terms before any automated export.
2. Create a GBIF download workflow that stores DOI, citations, rights, query predicate, checklist key, retrieval date and source dataset keys.
3. Build a USDA PLANTS taxonomy import prototype from the published checklist, retaining original fields and source file.
4. Find and assess authoritative phytochemistry resources separately from taxonomic data.
5. Search NASA Software Catalog entries one at a time; record release type, license, export restrictions, eligibility and request procedure.
6. Search GitHub/GitLab/Bitbucket using exact API/client names and inspect candidate source files before cataloguing them as mature projects.

## 5. Status

- Official botanical and biodiversity sources: catalogued.
- NASA software release policy and propulsion category: catalogued.
- Third-party GitHub leads: preliminary and unverified.
- No bulk datasets copied.
- No software source trees copied.
- No license or access restrictions waived.
