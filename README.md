# Lucas Masiero — Resume

| File | Role |
| --- | --- |
| [`data/core/profile.json`](data/core/profile.json) | Personal data, professional experience under `job`, education and technical practice, HomeSolution, the Cohesian role, and personal contributions. |
| [`data/core/organization.json`](data/core/organization.json) | Cohesian's identity, purpose, tools, publications, Funds, and Git provenance. |
| [`data/resume.json`](data/resume.json) | Generated native Resumy CV assembled from the two core files. |

Profile keeps technical skills, LeetCode practice, university studies, and
independent reading under `education`. The `organization.id` in Profile links
to the organization file. The CV entry presents Cohesian's publishing architecture, daily-use tools, editorial focus, and Funds pilot. The full personal contributions live in Profile for reuse by the portfolio.
The portrait path in Profile is relative to the repository root.

## CV layout

| Sidebar | Main column |
| --- | --- |
| Profile | Professional Experience |
| Technical Skills | Projects |
| LeetCode Practice | Organization |
| Interests | Education |

Resumy CV v1 lets each section specify its placement. `data/resume.json`
can be passed directly to Resumy with `resumy cv --config cfg.toml --data
data/resume.json`. The portfolio consumes both core files and the verified PDF.

## Validate and build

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

## Refresh Cohesian

The refresh command traverses the committed `ws-organization/.workit.toml`
index and reads the Git revisions of Cohesian Core, Gateway, Architecture,
and Funds Architecture. Each source records its repository, commit, and path.
Arch supplies tool roles, the Essays focus, publication workflows, and Funds
details. The Funds overview also retains the original Spanish wording from its
source. Edit personal founder contributions in `data/core/profile.json`.

```sh
python3 scripts/resume.py fetch-organization
python3 scripts/resume.py build
```

Use `--workspace` for a `ws-organization` checkout in a different location.
`--check` verifies the saved organization data against the checked-out revisions.

See [SOURCE.md](SOURCE.md) for the reconciliation with the portfolio.
