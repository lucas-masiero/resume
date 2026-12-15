# Resume sources

The personal portfolio's `content/portfolio.json` supplied the preferred
wording and facts for the Profile. Work experience follows its four entries,
including all six Mercado Libre details. Name, headline, location, email,
GitHub, LinkedIn, the portfolio URL, toolkit labels, and HomeSolution's project
notes also come from the portfolio. The systems-design description in the
Profile is drawn from its About section.

The prior CV supplied the phone, portrait, interests, the Mercado Libre
location, and additional skill groups. Its separate education dates,
completion details, and independent-study notes agree with the flattened
education descriptions in the portfolio. English C1 and the LeetCode practice
summary are present in both sources. HomeSolution's gasfitter workflow is
implemented. Other trades need rubrics, and ranking and additional caching
remain planned.

The supplied three-page historical PDF was the source for the original CV
transcription and portrait. Its SHA-256 is
`027174fe096d2b4dd3a56f8fcf7f182a0d49ee3da6621a406a154838da299dbb`.
The employment and academic dates carried forward are still for the author's
review.

`data/core/organization.json` records the Cohesian snapshot’s Git provenance.
Profile owns the personal Cohesian role and contributions. These draw from the
previous portfolio account of the publishing architecture and the current
Workit, Glyph, Typy, K-Graph, and Essays sources.

## Phase 1 source migration

The new profile instance preserves personal, employment and education data from
`data/core/profile.json` while excluding standalone projects and the obsolete
single-organization affiliation. The HomeSolution entry remains in Git history
and the temporary compatibility profile, not the new profile.

The organization instances derive from the complete Microships and Cohesian
portfolio descriptions committed before this migration. Their Markdown files
are moved without modification. The former combined organizations JSON is
split into separate instances with a shared schema. The historical Cohesian
snapshot is retained solely for compatibility until phase 2.

## Phase 2 input compilation

The native Resumy input is now input/resume.json. The compiler reads only the
new profile and organization instances. Each organization has an explicit CV
projection derived from its full portfolio description; the original Markdown
and full structured highlights remain unchanged. No Projects section is
compiled. Legacy input and PDF artifacts are frozen pending consumer migration
and phase 3. No PDF was generated in phase 2.

## Phase 3 rendering

The PDF command consumes the exact current native input and existing theme, using a local checkout of the private Resumy engine. The new PDF is not yet rendered in the remote environment. Legacy output is unchanged.

## Fulfillment Inbounds experience update

The profile now records the author's December 2026 account of live OLTP migration, legacy-compatible Go APIs, duplicate prevention, schema consistency and feature-flag-driven rollout. The portfolio URL is the author-confirmed https://lucas.cohesian.org. The native input reflects the updated source; PDF generation is deferred to the author. Frozen compatibility files remain unchanged.

## Current portfolio export

`make cv` renders through the local lucas-masiero/resumy checkout by default.
The installed v0.4.0 release produced the same three-page PDF. The native JSON,
PDF and verification manifest under `output/` are ready for portfolio import.
The historical compatibility files remain unchanged.

## Freelance experience and frontend skills

The author clarified the freelance period as February through December 2020.
Upwork was a channel for Python scripting work. NOUNOU was a client of the
freelance practice. The Go and React work is described as a prototype.
The frontend selection reflects the author's current focus, with Next.js
limited to authentication components. React remains in the historical entry.

## Mercado Libre backend contributions

The author's December 14, 2026 account in Experiencia_Mercado_Libre.docx
clarifies that the inbound team's responsibility ended at warehouse receipt.
The author designed and implemented the configurable validator and identified
the event publication bug. The Grails migration, regional rollout and database
migration were team efforts. The 10% figure describes the canary rollout.
The account does not quantify savings or claim exactly-once event delivery.

## Organizations and engineering metrics

The December 2026 review uses the current roles and keeps earlier release notes
in each organization's Markdown. Microships' Workit manifest lists 21 child
repositories (including one video repository) and 48 dependencies. The MSN
conformance check covered 10 shared, 9 historical and 6 reference examples.
The MSA draft passed seven example checks in MUA. The Assembly site replaces
the old Store link.

Cohesian's 11 puzzle edition repositories contain 126 puzzle and solution
records each under gridy-assets/json. The Go textbook draft documents five
lessons and six exercises in each of 14 chapters. The 418 questions include
18 in the first chapter's lectures, 20 in each remaining chapter's lectures
and 10 per chapter test. The three Bookly Up publications include a case study
with five interactive labs. These describe system designs and simulations.
