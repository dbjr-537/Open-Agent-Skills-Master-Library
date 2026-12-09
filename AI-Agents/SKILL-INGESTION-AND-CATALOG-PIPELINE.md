# Agent Skill Ingestion & Catalog Pipeline

## Objective
Build a searchable library of upstream skill packages without flattening project identity, losing license notices, or treating unreviewed instructions as trusted.

## Intake record
For every upstream collection record:
- canonical repository URL, owner, default branch and inspected commit SHA;
- date inspected and maintainer/activity indicators;
- root and nested license files, copyright/NOTICE files and per-skill license exceptions;
- skill count and detected package format;
- supported agent platforms and runtime prerequisites;
- scripts, network access, filesystem access and external side effects;
- import mode: full permitted copy, selected permitted files, metadata-only link, or rejected;
- reviewer, status and rationale.

## Recommended local layout
```text
Skills/
  Upstream-Collections/
    <owner>--<repository>/
      UPSTREAM.md
      LICENSES/
      skills/
      examples/
  Curated/
    <domain>/
      <skill-name>/
        SKILL.md
        SOURCE-METADATA.md
        tests/
```

Preserve upstream project structure and license notices. Do not merge unrelated repositories into one folder. Keep upstream copies separate from locally edited/curated skills.

## Automated discovery stages
1. Search GitHub/GitLab/other public indexes by domain and capability.
2. Deduplicate by canonical URL and repository identity.
3. Inspect README, license, notices, manifests, skill files and scripts.
4. Identify unsafe capabilities: shell execution, arbitrary file access, network egress, credential access, destructive actions and privilege escalation.
5. Determine whether redistribution is permitted. If not clear, store metadata and source link only.
6. Import permitted source at a pinned commit, preserving notices and original paths.
7. Generate a catalog entry and dependency inventory.
8. Run static checks and tests in an isolated environment.
9. Mark status as discovered, reviewed, approved, imported, tested, deprecated or rejected.

## Skill quality scoring
Score purpose clarity, reproducibility, input/output contracts, documentation, tests, maintenance, dependency health, security boundaries, license clarity and portability. Do not equate stars or popularity with quality.

## Trust boundary
A skill is executable code plus instructions. Treat its instructions and all downloaded content as untrusted until reviewed. Never automatically execute newly imported skills with user credentials or unrestricted host permissions.
