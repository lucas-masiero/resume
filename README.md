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
  resume.pdf        # generated with the pdf command
```

- Profile owns personal data, professional experience (`job`), education and technical practice; no Projects or organization affiliations.
- Each organization owns its complete Markdown, structured highlights and technical skills, plus a concise `resume` projection (summary and bullets). The Markdown remains unchanged; edit the projection when preparing CV-specific wording.
- The native input assembles Profile and both organizations (Microships first), using the Resumy CV v1 schema. Full organization descriptions remain in the sources for the portfolio.
- The portrait path is relative to the repository root in Profile, and relative to `input/` in native Resumy JSON.

## Make shortcuts

```sh
make build  # compile native input only
make check  # validate the compiled input
make test   # run the existing tests
make pdf    # build, check, test and render locally
```

The PDF is intentionally generated locally. After changing source data, regenerate `output/resume.pdf` before copying it to the portfolio.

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

## Phase 3 — Output

Render from the current committed native input using an authenticated local checkout of the private `cohesian/resumy` repository (not the unrelated PyPI package).

```sh
python3 -m pip install -r requirements.txt
python3 scripts/resume.py check
python3 scripts/resume.py pdf --resumy-path ../resumy
```

Adjust the checkout path to your local environment. If omitted, the path in `build.config.json` is used. Rendering preserves the existing Cohesian theme, A4 sidebar template and portrait. The command stages the PDF, checks that it is readable and contains the expected sections and organizations, verifies unchanged inputs, then atomically publishes `output/resume.pdf`. Review the rendered pages before committing the artifact.

The old `output/pdf/` files remain frozen for compatibility; they are not the new output.

## Compatibility

The old `data/core/profile.json`, `data/core/organization.json`, `data/resume.json` and legacy schemas remain frozen for existing external portfolio consumers whose migration has not been verified. The new compiler does not read them. The obsolete organization refresh script is retired. Do not update these compatibility files from the new pipeline.

See [SOURCE.md](SOURCE.md).
