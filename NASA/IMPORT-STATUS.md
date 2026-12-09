# NASA Import Status

Updated: 2026-12-09

## Actual files copied into this repository

### NASA official open-source catalog
Source: https://github.com/nasa/Open-Source-Catalog (branch: master)

Copied to `NASA/Official-Open-Source-Catalog/`:
- `README.md`
- `catalog.json` (821,159 characters; full upstream catalog JSON)
- `code-nasa-schema.json`
- `required_fields_project_template.json`

The upstream repository did not expose a root LICENSE file through the GitHub contents API. The upstream README and the source catalog's project-specific license metadata are retained. Each project must still be checked individually before redistribution.

### NASA OnAIR
Source: https://github.com/nasa/OnAIR (branch: main)

Copied selected upstream files to `NASA/Projects/nasa--OnAIR/`:
- README, COPYRIGHT, driver, environment definition
- agent/reasoning and cognitive interfaces
- sample configuration files and CSV data-source modules
- documentation guides and tutorial

License: upstream README points to NASA Open Source Agreement (NOSA), GSC-19165-1, in the upstream PDF. The PDF itself is not mirrored here; see https://github.com/nasa/OnAIR/blob/main/NOSA%20GSC-19165-1%20OnAIR.pdf . Copyright notice is preserved. This is a partial source import, not a complete mirror.

### NASA JPL ROSA
Source: https://github.com/nasa-jpl/rosa (branch: main)

Copied selected upstream files to `NASA/Projects/nasa-jpl--rosa/`:
- README, LICENSE, pyproject
- core ROSA agent and prompt modules
- ROS1 and ROS2 integrations
- calculation/log/system tools
- turtle-agent LLM bridge, prompts, and robot tools

Upstream license file is preserved. This is a partial source import; other repository files, tests, examples, and supporting assets remain at the upstream source.

## Not yet imported as full source trees
- NASA AprilNav: https://github.com/nasa/AprilNav
- NASA F Prime: https://github.com/nasa/fprime
- NASA F Prime GDS: https://github.com/nasa/fprime-gds
- NASA Trick Simulation Environment: https://github.com/nasa/trick
- NASA xGDS: https://github.com/xgds
- NASA Mission Simulation Toolkit: https://ti.arc.nasa.gov/opensource/projects/mission-simulation-toolkit/

These are retained as candidate projects pending their own source/license review and batch import.

## Scope and exclusions
- This import is not a claim that every NASA software catalog item is open source, free for unrestricted redistribution, or commercially reusable.
- No model weights or large binary/data assets have been imported.
- No API keys, secrets, or environment files were copied.
- NASA Software Catalog entries that are free but restricted, export-controlled, patent-encumbered, or access-controlled must remain link-only unless authorization and redistribution terms are verified.
- The upstream source URLs and directory boundaries are retained so later audits can compare versions and fill in omitted files.
