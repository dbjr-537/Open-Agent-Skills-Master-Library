# Rights, redistribution and mirroring policy

## Access is not the same as a reuse license

NTRS contains public records, but an individual record may have:
- public metadata with no downloadable document;
- a downloadable document with third-party copyright;
- public-use-permitted U.S. Government work;
- limits on distribution or redistribution;
- export-control indicators or other restrictions.

Check each record's current metadata and the actual document's copyright page before mirroring.

## Default collection behavior

1. Preserve the official NTRS citation URL and document ID.
2. Store metadata and a concise subject classification.
3. Do not mirror metadata-only records as full text.
4. Do not mirror records marked DO_NOT_DISTRIBUTE or whose dissemination status is NONE or METADATA_ONLY.
5. Do not mirror export-controlled material; the harvester rejects records with EAR/ITAR flags other than NO.
6. Treat third-party content as link-only unless the rightsholder's permission or license clearly permits redistribution.
7. Even where the API's copyright determination is PUBLIC_USE_PERMITTED, inspect the document for third-party figures, excerpts, standards, photographs or other content with separate rights.
8. Check the NTRS redistributions endpoint at least weekly. If a record becomes unavailable, remove mirrored copies and update the index.
9. Respect the NTRS API's 500 requests per 15 minutes and 10,000-record query cap. Do not parallelize requests to evade limits.

## Attribution

NASA asks users to credit the NASA Scientific and Technical Information Program:
"Data provided by NASA Scientific and Technical Information Program (https://ntrs.nasa.gov/api/openapi/)."

This policy is a conservative project workflow, not legal advice. When rights are unclear, keep the citation link and do not redistribute the file.
