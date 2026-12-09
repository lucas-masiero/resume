# Lucas Masiero — Resume

## Source layout (phase 1)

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
  resume.json       # phase 2 — not generated yet
output/
  resume.pdf        # phase 3 — not generated yet
```

- Profile owns personal data, professional experience (`job`), education and technical practice. No standalone projects or organization affiliations belong in the profile.
- Each organization owns its structured instance and complete Markdown description. Both instances share one schema; the document path is relative to the instance directory.
- Preserve the Markdown text and keep the structured overview, highlights, links and technical skills synchronized with it.
- The portrait path remains relative to the repository root.

## Migration phases

1. **Sources:** establish the new schemas and instances.
2. **Input:** migrate validation and compilation to the new sources and generate `input/resume.json` in the native Resumy format from the profile and both organizations. Retire legacy core sources and schemas after migrating their consumers.
3. **Output:** render `output/resume.pdf` using Resumy.

During phase 1 the existing `data/core/profile.json`, `data/core/organization.json`, `data/resume.json`, legacy schemas, scripts, tests and `output/pdf/` are retained solely for compatibility with the existing pipeline and portfolio. They are not the new source of truth. Do not regenerate the old output or refresh the obsolete organization model as part of phase 1.

## Legacy workflow (until phase 2)


Install dependencies in a Python 3.11+ environment. `build.config.json`
points to Resumy in the sibling `ws-organization` checkout.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/resume.py check
python3 scripts/resume.py build
python3 -m unittest discover -s tests
```

`check` validates the core documents and the assembled CV against their
schemas. `build` reuses current artifacts and regenerates them when the
rendered inputs change. `pdf` forces a fresh render. The build uses the saved
organization data, the portrait, and the theme in `cfg.toml`.

- `output/pdf/lucas-masiero-resume.pdf` is the themed CV.
- `output/pdf/lucas-masiero-resume.json` is the exact native JSON used by the PDF.
- `output/pdf/resume-source.json` records hashes of the core files, native JSON, theme, and portrait.

See [SOURCE.md](SOURCE.md) for source provenance and migration notes.
