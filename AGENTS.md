# Personal resume workspace

Read README.md and SOURCE.md. Authoritative sources are data/profile/instance.json
and data/organizations/{microships,cohesian}/instance.json and instance.md.
Validate against the colocated schemas. Preserve grounded personal facts,
the complete organization Markdown, and distinctions between implemented and
planned work. No standalone Projects or organization affiliations in Profile.
Keep organization CV projections (resume.summary and resume.bullets) grounded in
their full structured descriptions and Markdown.

Run python3 scripts/resume.py build, python3 scripts/resume.py check, and
python3 -m unittest discover -s tests. Build writes input/resume.json only.
Main column order: Professional Experience, Organizations, Education.
Render only when authorized: python3 scripts/resume.py pdf --resumy-path /path/to/resumy. Verify and visually review output/resume.pdf before committing. Do not install the unrelated PyPI resumy package.

Legacy core sources, schemas, native input and old PDF artifacts are frozen
compatibility files until their consumers are migrated. Do not use them as
authoritative inputs or refresh the obsolete Cohesian model. Preserve unrelated
files and history. Sign authorized commits with -S when available.
