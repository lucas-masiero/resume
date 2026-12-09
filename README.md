# Lucas Masiero — Resume

## Architecture

```text
data/
  profile/
    schema.json
    instance.json
  organizations/
    schema.json
    cohesian/
      instance.json
      instance.md
    microships/
      instance.json
      instance.md
input/
  resume.json
output/
  resume.pdf        # phase 3 — pending
```

- Profile owns personal data, professional experience (`job`), education and technical practice; no Projects or organization affiliations.
- Each organization owns its complete Markdown, structured highlights and technical skills, plus a concise `resume` projection (summary and bullets). The Markdown remains unchanged; edit the projection when preparing CV-specific wording.
- The native input assembles Profile and both organizations (Microships first), using the Resumy CV v1 schema. Full organization descriptions remain in the sources for the portfolio.
- The portrait path is relative to the repository root in Profile, and relative to `input/` in native Resumy JSON.

## Phase 2 — Validate and compile

Requires Python 3.11+ and jsonschema (`python3 -m pip install -r requirements.txt` installs all existing dependencies).

```sh
python3 scripts/resume.py build
python3 scripts/resume.py check
python3 -m unittest discover -s tests
```

Build validates all source instances and the native Resumy schema, then atomically writes `input/resume.json` if changed. Check verifies the committed input is current without writing. Neither command loads Resumy or renders a PDF.

| Sidebar | Main |
| --- | --- |
| Profile | Professional Experience |
| Technical Skills | Organizations |
| LeetCode Practice | Education |
| Interests | |

## Phase 3 — Output (pending)

Render `output/resume.pdf` from `input/resume.json` using Resumy. The existing PDF and its provenance files under `output/pdf/` are historical compatibility artifacts until phase 3; do not mistake them for the new input.

## Compatibility

The old `data/core/profile.json`, `data/core/organization.json`, `data/resume.json` and legacy schemas remain frozen for existing external portfolio consumers whose migration has not been verified. The new compiler does not read them. The obsolete organization refresh script is retired. Do not update these compatibility files from the new pipeline.

See [SOURCE.md](SOURCE.md).
