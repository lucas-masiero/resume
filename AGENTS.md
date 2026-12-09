# Personal resume workspace

Read README.md and SOURCE.md. The authoritative phase-1 sources are
`data/profile/instance.json` and the individual instances and Markdown files
under `data/organizations/`. Validate against the colocated profile schema and
shared organization schema. Preserve grounded employment and education facts,
the exact organization Markdown, and distinctions between implemented and
planned work. Profile excludes standalone projects and organization affiliations;
organization roles and contributions belong to the individual organization.

Phase 2 will migrate validation, compilation, tests and consumers, generating
`input/resume.json` from the profile and both organizations. Phase 3 will render
`output/resume.pdf` using the configured Resumy checkout. Do not perform a later
phase without authorization.

Legacy core inputs, schemas, scripts and generated artifacts are temporarily
retained for compatibility. Do not refresh or treat the old Cohesian snapshot
as authoritative for the new model. Do not remove compatibility files until
their consumers are migrated. Preserve unrelated files and history.

Sign authorized commits with -S when available. Pushes, visibility,
publication, and deployment require user authorization.
