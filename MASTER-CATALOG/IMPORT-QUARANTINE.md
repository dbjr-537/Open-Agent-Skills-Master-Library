# Import Quarantine Register

**Purpose:** record upstream repositories that must not be mirrored until a specific risk is resolved.

## Huginn

- **Upstream:** https://github.com/huginn/huginn
- **Destination:** GitHub/huginn--huginn
- **Status:** quarantined / excluded from automated source imports.
- **Reason:** GitHub push protection rejected the attempted import because a file at app/models/agents/google_calendar_publish_agent.rb:28 was detected as containing Google Cloud service-account credentials.
- **Action:** the importer now skips this repository before cloning. Do not bypass GitHub push protection. Reconsider only after manual upstream review establishes that the flagged content is a harmless placeholder or the source can be safely sanitized without misrepresenting upstream provenance.
- **Important:** no claim is made that Huginn was imported successfully.

## Policy

Any source snapshot rejected by secret scanning is excluded from automated import until reviewed. Keep the upstream URL and rejection reason in this register; do not store the detected credential value in this file or any report. A blocked push is a security control, not an obstacle to work around.
