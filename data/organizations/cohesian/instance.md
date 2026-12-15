# Cohesian — Knowledge Through Structure and Composition

**Role:** Founder, Software Engineer & Independent Researcher

**Links:** [cohesian.org](https://cohesian.org) · [Library](https://cohesian.org/library/) · [Lab](https://cohesian.org/lab/) · [GitHub Organization](https://github.com/cohesian)

## Overview

- **WHAT:** An independent education and research organization dedicated to exploring knowledge through relations, composition, structure, and scale — combining an intellectual library of technical books and research papers with a collection of purpose-built software instruments for mathematical exploration, knowledge representation, technical authoring, and automated publishing.
- **WHY:** Complex subjects are often taught through isolated concepts and fragmented explanations, obscuring the underlying structures that connect them. Cohesian develops a first-principles approach to understanding and communicating knowledge through mathematical formalization, compositional reasoning, visual representations, and executable examples.
- **HOW:** Designed Cohesian as a cohesive organizational cell composed of four functional domains (**Essays**, **Tools**, **Funds**, **Front**), coordinated through a multi-repository operational workspace (`Workit`) and a formal architectural self-model (`arch/`). Established independent manuscript lifecycles, reusable engineering instruments, agent-assisted research workflows, and a centralized publication infrastructure that separates intellectual production from public presentation.

---

## Engineering and publication results

- The three Bookly Up publications cover booking, payment and authentication design. Five interactive labs model competing requests, cancellations, payment and refund reconciliation, and related consistency constraints. These are architecture studies and simulations.
- Josly uses file locks, revision checks and atomic replacement of individual records. K-graph supports ordered traversal and persistent node identifiers. Tether resolves references across stores and checks SHA-256 digests. Glyph and Booker compile structured technical content for HTML and PDF.
- The Go textbook draft contains 14 chapters with five lessons and six exercises each. It includes 18 lecture questions in chapter one, 20 in each subsequent chapter and ten assessment questions per chapter.
- Gridy uses backtracking and independent uniqueness checks. The 11 edition repositories each contain 126 generated puzzle and solution records, totaling 1,386 pairs. Workit now belongs to Microships and Resumy is maintained under the author's personal namespace.

## Key Research & Engineering Highlights

### 1. Organizational Architecture & Operational Intelligence (`workspace`, `arch`, `workit`)

- Formalized Cohesian as a functional organizational cell modeled through:

  $\mathcal{C}=(\mathcal{E},\mathcal{T},\mathcal{F},\mathcal{I};\mathcal{R})$

  where Essays ($\mathcal{E}$) represents intellectual production, Tools ($\mathcal{T}$) reusable capabilities, Funds ($\mathcal{F}$) financial sustainability, Front ($\mathcal{I}$) the external interface, and Relations ($\mathcal{R}$) the interactions between functional domains.

- Designed a distributed organizational knowledge architecture in which `workspace` acts as the operational brain, `arch` as the conceptual self-model, and independent repositories as localized units of knowledge, behavior, and implementation.
- Engineered **Workit (`v0.2.0`)**, a Go-based multi-repository orchestration CLI built with Cobra and TOML, managing independent Git repositories through a declarative hierarchical `.workit.toml` manifest:
  - Context-sensitive subtree selection based on the current working directory.
  - Workspace index and filesystem reconciliation.
  - Scoped Git status, fetch, pull, and push operations.
  - Read-only planning, dry-run execution, destructive-operation confirmation, and recoverable quarantine.
  - Independent repository lifecycles without monorepo coupling or mandatory repository-local orchestration metadata.
- Applied context engineering through hierarchical `README.md`, `AGENTS.md`, architectural contracts, and localized implementation documentation, allowing AI coding agents to discover organizational context progressively without loading unrelated repositories.

### 2. Technical Books & Educational Systems (`essays/books`)

Authored a collection of English-language technical books combining software architecture, mathematical notation, engineering diagrams, interactive visualizations, and executable examples.

#### Bookly Up — Architecture of Booking Systems

- **First Edition A — Technical Specification:** A formal architectural treatment of booking systems decomposed into Auth, Booking, and Payment modules, covering logical data schemas, state transitions, operation contracts, temporal allocation, credential verification, durable inter-module handoffs, payment collection, refund decisions, and settlement.
- **First Edition B — Case Study:** An end-to-end executable reasoning case following a resource through registration, publication, competing booking offers, Smart Lock interval admission, checkout, payment capture, cancellation, and refund reconciliation.
  - Developed **9 technical figures and 5 interactive simulation labs** covering temporal constraint inspection, concurrent booking races, counterfactual cancellation branches, refund ledger reconciliation, and end-to-end packet replay.
  - Established a 12-point invariant audit connecting concrete system behavior to the formal specification in Edition A.
- **Second Edition — Auth:** A dedicated exploration of authentication architecture in Go, including `in / flows / core / out` decomposition, normalized relational schemas, multidimensional IAM composition, typed adapters, configuration-driven factories, and compare-and-set concurrency exercises.

#### Introduction to Golang

- Developed an introductory Go textbook centered on language fundamentals, standard-library essentials, structured lectures, executable examples, interactive quizzes, exercises, and assessments.
- Designed independent full and teaser edition graphs with reusable content identities, explicit reading-order relationships, portable HTML, and PDF distributions.
- Implemented validation and compilation workflows preserving consistency between shared educational content and independently distributed editions.

### 3. Independent Research & Mathematical Formalization (`essays/papers`)

Authored five research-oriented manuscripts exploring mathematical and computational structures underlying software systems, information representation, and composition.

- **Structural Information Compression — A Generative Algebra for Information Spaces, Relations and Graph Structures:** Investigates Cartesian spaces, relational subsets, selection and projection, combinatorial spans, recursive decision trees, residual-state DAGs, frontier conservation, and structural folding/unfolding. Explores a declarative generative notation for representing and constraining information structures, with applications to puzzle generation, IAM, and cross-layer software architecture.
- **Dimensional Invariance — Multidimensional Functional Spaces in Software Architecture:** Explores multidimensional functional organization, structural invariance, typed selection, binding identity, and implementation substitution, supported by a runnable Go IAM case study.
- **The Shape of Composition:** Examines typed interfaces, graph topologies, combinatorial configuration spaces, and the distinction between abstraction and concrete composition in Go. Develops the principle that abstraction preserves combinatorial potential while composition realizes structure.
- **Compositional Morphodynamics — From Structural Invariants to Emergent Complexity:** Investigates typed component relations, locality, control, structural adaptation, neural plasticity, reusable components, and the recurrence of algebraic laws across organizational scales. Structured as a 23-node knowledge graph with mathematical exposition, SVG figures, and runnable Go examples.
- **The Exponential Ladder — Rational Exponents, Branching Depth, and Hidden Generators:** An interactive mathematical essay exploring rational exponents, branching structures, and underlying generative relationships through theme-aware, keyboard-accessible SVG laboratories.

Research manuscripts distinguish mathematical derivations, proposed models, illustrative analogies, and experimental applications from independently established or empirically validated results.

### 4. Knowledge Representation & Technical Publishing Instruments (`tool-k-graph`, `glyph`, `booker`)

- Engineered **K-graph (`v2.0.0`)**, a Node.js library and CLI for representing structured knowledge as portable, explicitly connected graphs:
  - Topic / Chapter / Lecture nodes identified by immutable UUIDs.
  - Explicit Grouping, Linear, and Related (**G/L/R**) relationships.
  - Directed acyclic grouping structures supporting shared nodes independently of filesystem hierarchy.
  - Graph validation, identity indexing, portable archive import/export, and ordered document assembly.
  - Separation between graph merging and representation conversion (`Markdown → HTML → PDF`).
  - Independent full-document and graph-oriented representations, preserving authored Markdown and publication identities.
- Developed **Glyph (`v0.2.1`)**, a general-purpose technical publishing CLI compiling indexed Markdown manuscripts into portable HTML and browser-rendered PDF:
  - LaTeX mathematics through KaTeX, syntax-highlighted code, embedded fonts, HTML, SVG, and interactive educational figures.
  - TOML-based source ordering, configurable themes, typography, page width, and reader appearance controls.
  - Self-contained offline HTML distributions without a server or external rendering runtime.
  - Optional Chromium-based PDF rendering through Playwright.
- Developed **Booker (`v0.4.0`)**, an earlier graph-structured educational publishing instrument supporting Topic / Chapter / Lecture organization, mathematical content, diagrams, multiple-choice assessments, and HTML/PDF compilation.
- Established source-first editorial workflows where manuscripts remain authoritative and generated HTML/PDF artifacts are independently reviewed, versioned distributions.

### 5. Reusable Engineering & Scientific Visualization Tools

Designed and developed a broader collection of reusable software instruments supporting research, education, engineering, and operational workflows.

- **Typy (`v0.2.0`):** Modular Go toolbox providing generic pointer helpers, layered error metadata and matching, optional values, explicit nullable states, and JSON/BSON serialization.
- **Resumy (`v0.3.0`):** Local Python CLI generating professional CVs and cover letters from validated structured JSON, with typed document models, configurable TOML themes, vector graphics, independent layout engines, and automatic PDF pagination using ReportLab and Pillow.
- **Loci (`v1.2.0`):** Python abstraction layer over Manim for creating educational mathematical animations involving geometry, functions, waves, and graph systems. Separated reusable rendering capabilities, project initialization, plugin management, and rendering orchestration into independent library and CLI repositories.
- **Josly (`v0.2.1`):** Standard-library Python instrument for typed local JSON volumes, portable schemas, validated property queries, schema relationships, and filesystem-backed structured data management.
- **Tether (`v0.3.0`):** Versioned resource-addressing and resolution protocol connecting logical knowledge graph targets to contributor-owned physical stores, using hierarchical resource keys, SHA-256 content digests, and explicit compatibility between protocol versions.

### 6. Combinatorial Generation & Automated Editorial Production (`gridy`, `gridy-svg`, `generator-bk`)

- Engineered **Gridy**, a zero-external-dependency Go library and CLI for generating, solving, validating, and exporting combinatorial grid puzzles:
  - Sudoku, regional Queens, and Tango.
  - Seed-based reproducible generation.
  - Four difficulty classifications.
  - Independent solution verification and uniqueness validation.
  - Versioned JSON contracts representing problem/solution pairs.
- Developed **Grid SVG**, a framework-independent JavaScript rendering library and CLI translating structured grid contracts into standalone, themeable SVG representations for Node.js and browser environments.
- Formalized an automated editorial production pipeline (`generator-bk`) using multidimensional indexing:

  $B \times T \times P \times L \times I$

  representing book editions, visual themes, puzzle types, difficulty levels, and individual instances.

- Designed ordered projections separating problem and solution views while preserving a shared logical instance identity, reproducible generation seeds, pinned tool revisions, structured provenance, and printable HTML/PDF production.
- Established Cohesian Funds as a supporting domain intended to turn reusable engineering capabilities into potential financially sustainable educational products.

### 7. Public Digital Library & Publication Infrastructure (`site`, `site-data`)

- Architected and developed **cohesian.org** as a centralized digital library using Astro, Node.js, and Cloudflare, separating the presentation layer from an independently maintained, schema-validated publication catalog.
- Designed two complementary public environments:
  - **Library:** Categorized bookshelves containing approved technical book editions.
  - **Lab:** Categorized research boards containing mathematical and computational papers.
- Implemented a publication architecture based on permanent UUIDs, structured metadata, publication-specific licensing, front covers, book spines, paper edges, and explicit spatial placement within configurable display grids.
- Established a shared **JSON Schema Draft 2020-12** contract validating publication identities, metadata, assets, and content references.
- Engineered a snapshot-based deployment pipeline:
  - Explicit `npm run fetch` retrieves the authoritative Site Data catalog over Git.
  - Incoming catalogs are validated before replacing the local snapshot.
  - Failed retrieval or validation preserves the previous publication state.
  - Static builds consume committed data without private-repository credentials or manuscript recompilation.
  - Build-time checks verify published assets and catalog consistency.
- Implemented persistent light/dark appearance preferences, independent publication reader themes, legacy URL compatibility, and Cloudflare static asset delivery.
- Maintained separation between software licenses, original intellectual works, individual publication licenses, branding, and third-party attribution.

### 8. AI-Native Research & Engineering Workflow

- Designed an agent-assisted operational environment based on **centralized knowledge, localized behavior, and generalized execution**.
- Established progressive context discovery from organizational identity and architectural relationships to repository-specific contracts, agent instructions, source material, and implementation details.
- Applied AI coding agents across independent research, technical authoring, mathematical visualization, CLI development, testing, and publication workflows while retaining explicit architectural boundaries and human editorial approval.
- Coordinated 16 registered working repositories, excluding the workspace root, within a broader organization of independent engineering and intellectual-production repositories.
- Preserved independent Git histories, versioned contracts, stable publication identities, reproducible build inputs, and controlled publication lifecycles.

---

## Tech Stack & Technical Skills

- **Languages:** Go (generics, interfaces, CLI engineering, algorithms), Python 3.11+, JavaScript (ESM / Node.js), HTML5 / CSS3 / SVG, TOML, JSON, YAML, Markdown / LaTeX.
- **Mathematics & Research:** Discrete Mathematics, Graph Theory, Combinatorics, Cartesian Spaces, Relational Structures, Recursive Composition, Structural Invariants, State Machines, Constraint-Based Reasoning, Multidimensional Modeling.
- **Architecture & Systems Design:** Compositional Architecture, Hexagonal / Ports & Adapters, Typed Interfaces, Knowledge Graph Modeling, DAG-Based Content Organization, Declarative Contracts, Multi-Repository Orchestration, Content-Addressed Resources.
- **Knowledge Engineering & Publishing:** K-graph, Markdown Compilers, KaTeX, Highlight.js, Interactive SVG, Graph-Based Authoring, JSON Schema Draft 2020-12, Edition Management, Portable HTML, Automated PDF Rendering.
- **Scientific & Educational Visualization:** Manim, Python-Based Mathematical Animation, Vector Graphics, Interactive Educational Laboratories, Algorithm Visualization, Theme-Aware Rendering.
- **Frontend & Infrastructure:** Astro, Cloudflare Workers, Static Asset Delivery, Schema-Driven Content Architecture, AJV, Browser-Based Interaction, Persistent Theme Management.
- **Developer Tooling:** Go Cobra, Node.js Commander, Python CLI Development, ReportLab, Pillow, Playwright, Chromium, Git, SSH, npm, Python Packaging, TOML Configuration, SHA-256 Verification.
- **AI & Agentic Engineering:** Context Engineering, Distributed Agent Knowledge, Architecture Self-Models, Hierarchical Agent Instructions, Spec-Driven Development, Human-in-the-Loop Editorial Workflows.
- **Quality & Delivery:** Go Race Detection, Unit and Integration Testing, Node.js Test Runner, Browser Verification, Reproducible Generation, Versioned Publication Snapshots, Data Validation, License and Provenance Management.
