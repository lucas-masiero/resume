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
  resume.json       # byte-for-byte copy of input/resume.json
  resume.pdf        # verified PDF
  resume-source.json # SHA-256 hashes of the inputs and PDF
```

- Profile owns personal data, professional experience (`job`), education and technical practice.
- Each organization owns its complete Markdown, structured highlights and technical skills, plus a concise `resume` projection (summary and bullets). Edit the projection for CV-specific wording.
- The native input assembles Profile and both organizations (Microships first), using the Resumy CV v1 schema. Full organization descriptions remain in the sources for the portfolio.
- The portrait path is relative to the repository root in Profile, and relative to `input/` in native Resumy JSON.

## Local workflow

Use Python 3.11+ and uv. By default the build uses the sibling
[Resumy](https://github.com/lucas-masiero/resumy) checkout configured in
`build.config.json`. From this directory run

```sh
make setup  # once, creates .venv and installs requirements with uv
make build  # compile native input only
make check  # validate sources and detect stale input
make test
make cv     # build, check, test and publish the verified pair locally
```

`make pdf` and `make all` are aliases for the same pipeline. To build without
a sibling checkout, use the tagged release. This requires SSH access to the
private Resumy repository. The PyPI package of the same name is unrelated.

```sh
make setup
uv tool install 'git+ssh://git@github.com/lucas-masiero/resumy.git@v0.4.0'
make cv RESUMY=resumy
```

You can also set `RESUMY` to the executable's absolute path.

## Rendering and portfolio

Edit facts in the source instances. The compiler converts
`personalData.portrait = "assets/profile.png"` to
`person.profile_pic = "../assets/profile.png"`, relative to the native JSON.
`cfg.toml` selects A4, the slate theme and the editorial layout (Resumy 0.4.0).
The main column contains Professional Experience, Organizations and Education.
Profile, Technical Skills, LeetCode Practice and Interests go on the right.

The PDF command verifies the staged PDF and rechecks sources before moving
the pair into output. It writes the hash manifest last. Review the PDF before
committing the three files. Consumers can compare `output/resume.json` with
`input/resume.json` and verify the files listed in `output/resume-source.json`
against their SHA-256 hashes. Use the site's README for its import commands.

## Compatibility

The old `data/core/profile.json`, `data/core/organization.json`, `data/resume.json` and legacy schemas remain frozen for existing external portfolio consumers whose migration has not been verified. The new compiler does not read them. The obsolete organization refresh script is retired. Do not update these compatibility files from the new pipeline.

See [SOURCE.md](SOURCE.md).
