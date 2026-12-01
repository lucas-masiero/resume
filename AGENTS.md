# Personal resume workspace

Read README.md and SOURCE.md. Edit data/core/profile.json as the source of
personal facts. Preserve grounded employment and education details and the
scope of implemented and planned work. Profile owns a Cohesian ID reference.

Refresh data/core/organization.json with python3 scripts/resume.py
fetch-organization. The fetch follows the committed ws-organization index
and records the source revisions. The portfolio owns its presentation, and
personal Cohesian contributions are a later authoring task.

Run python3 scripts/resume.py check, python3 scripts/resume.py build, and
python3 -m unittest discover -s tests. Keep the generated data/resume.json
and the PDF/JSON pair under output/pdf/ versioned with the input fingerprint.
The build reuses current artifacts and the explicit pdf command regenerates
them. Keep Professional Experience, Projects, Organization, and Education in
the main column in that order.

Use the configured Resumy checkout. Sign authorized commits with -S. Pushes,
visibility, publication, and deployment require user authorization.
