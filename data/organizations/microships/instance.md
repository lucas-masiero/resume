# Microships — Software Engineered as Circuitry

**Role:** Founder & Software Architect

**Links:** [microships.org](https://microships.org) · [studio.microships.org](https://studio.microships.org) · [assembly.microships.org](https://assembly.microships.org)

## Overview

- **WHAT:** A platform for specifying, editing, simulating and assembling microservices as integrated circuits. Its two editors share a schematic language and exchange designs between code and visual views.
- **WHY:** Modern microservice architectures often suffer from implicit boundaries, tangled infrastructure coupling, and documentation that drifts away from implementation. Microships makes ports, component contracts, dependencies, and composition explicit from architectural schematic down to runtime wiring.
- **HOW:** Core defines component contracts. Studio provides the schematic language, Render and Live engines, and hosted editors. Assembly binds dependencies at startup. Documentation publishes technical references. The SDK installs versioned tools, and Workit coordinates repositories.

---

## Current platform and interoperability

- Render and Live share MSN 2.1.0. Render provides the parser, semantic analysis and traffic model. Live uses Go and Ebitengine to edit schematics and play back traffic, including capacity limits, queue growth and saturation. The conformance suite exercises 10 shared, 9 historical and 6 reference inputs.
- The MSA specification remains a draft. MUA supplies a Go runtime and CLI for assembly, including factory bindings, environment selection, scoped secret injection and validation before serving traffic. The draft suite covers seven acceptance cases.
- MSDK manages versions of MUS (Studio), MUA (Assembly) and MUD (Documentation). Workit records repository dependencies and supports declarative synchronization and dry runs. The December 2026 workspace lists 21 repositories and 48 directed dependencies.
- The hosted Studio combines the two TypeScript editors with Firebase authentication, D1 persistence, Polar billing and restricted R2 distribution. The earlier implementation notes below retain their original package names and version numbers.

## Key Engineering Highlights

### 1. Protocol, DSL & Deterministic Rendering Engine (`msp`, `msn`, `msn-engine`)
- Authored **MSP (`v0.1.1`)**, a formal architectural specification modeling microservices as $m = (I, C, O)$ (IN provided contracts, CORE flows/rules, OUT required ports bound through a single composition root).
- Designed **MSN (Microship Schematic Notation, `v0.2.0`)**, a versioned declarative DSL supporting typed circuit components, flow traces, controller wrappers, and fractal scaled sub-grids (`scale: iso | aniso | expand`, sparse `1000×1000` grids).
- Engineered **`msn-engine`** in pure Go stdlib (zero external dependencies): custom lexer/parser, semantic validator, weighted A* orthogonal PCB channel router with pin spreading and crossing bridges, theme/palette engine, and SVG renderer compiled to both native Go and paired **multi-version WebAssembly** bundles (`v0.2.0` + frozen `v0.1.0`) verified for byte-for-byte parity.

### 2. Reusable Microfrontend & Hosted SaaS Workbench (`msn-studio`, `studio-site`)
- Built **`msn-studio` (`v0.2.0`)**, a framework-agnostic TypeScript 3×1 microfrontend (`<msn-studio>` Custom Element + Web Worker WASM adapter) with live multi-version engine switching, 50,000× fractional vector zoom, a Scale Navigator HUD, live theme/style customization, and SVG/PNG export.
- Architected and shipped **Hosted Studio (`studio.microships.org`, `v0.2.1`)** as a dual-target **Astro 6 SSR** application (`@astrojs/node` locally, `@astrojs/cloudflare` in production) adhering strictly to hexagonal $m = (I, C, O)$ boundaries:
  - **Auth & Security:** Firebase Auth (Google + Email/Password with enforced email verification) verified via Google RS256 JWKS using Web Standards Crypto (`crypto.subtle`) and `HttpOnly` sessions.
  - **Billing & Entitlements:** Polar.sh Merchant of Record (trials, subscriptions, pre-authenticated Customer Portal, idempotent `HMAC-SHA256` Standard Webhooks, fail-closed UTC entitlement checks with boundary resync).
  - **Protected Asset Delivery:** Multi-version private **Cloudflare R2** WASM delivery gated by authenticated server routes (`Cache-Control: private, no-store`), never exposed in static build assets.
  - **Environments & Ops:** Strict `local` / `stage` / `production` isolation with fail-fast guards, Cloudflare Zero Trust–shielded staging (`studio-stage.microships.org`), dedicated staging Firebase project, and config-driven environment tooling.

### 3. Standalone SDK CLI Suite & Distributed Documentation (`msdk`, `msa`, `msu`, `msd`)
- **`msdk` (`v0.1.0`):** Pure Go stdlib package manager installing, pinning, switching (`use`), updating, and verifying (`doctor` with SHA-256 checksums) independent SDK tools under `~/.msp/bin/` and `~/.msp/msdk/` without becoming a runtime dependency.
- **`msa` (`v0.1.0`):** Pure Go stdlib assembly CLI + reusable `pkg/msa` library implementing language-agnostic `.msa/` workspaces (`config.toml`, `environment/`, `secrets/`, and `[entries]`/`[outros]` TOML port profiling) plus offline hexagonal Go project scaffolding (`msa layout go`, `msa library go`).
- **`msu` (`v0.1.1`):** Zero-dependency Node.js CLI managing local multi-version `msn-engine` + `msn-studio` bundles under `~/.msp/msu/`, an offline loopback Live workbench (`msu studio live`), and headless Static CI `vet`/`render` using `worker_threads` for clean multi-version WASM isolation.
- **`msd` (`0.1.0`):** MIT-licensed documentation CLI compiling Markdown + KaTeX + syntax-highlighted code + theme-aware inline SVGs into self-contained HTML and Playwright-rendered PDFs — powering versioned MSN docs on `studio.microships.org/msn/` and localized SDK specs synced into `microships.org/sdk/`.

### 4. AI-Native & Agentic Engineering Workflow
- Designed a **context-engineered, multi-repository workspace** (`workspace` + `arch/` self-model + `AGENTS.md` + localized repository specs) so LLM coding agents can onboard deterministically, respect strict domain boundaries, and navigate from high-level architecture down to targeted repo implementations without context bloat.
- Directed end-to-end delivery through **spec-driven, phase-gated execution**: architectural planning, strict domain separation, automated unit/integration/E2E verification (Go tests, Node test runner, Playwright browser verification), `stage` → `main` promotion, and SSH-signed semantic releases across 10+ independent repositories.

---

## Tech Stack & Technical Skills

- **Languages:** Go (stdlib-first CLI, compilers/DSLs, WASM, concurrency), TypeScript, JavaScript (ESM / Node.js 22+), SQL (SQLite / D1), HTML5 / CSS3 / SVG, TOML, Markdown / LaTeX (KaTeX)
- **Architecture & Systems Design:** Hexagonal / Ports & Adapters ($m = (I, C, O)$), DSL & Compiler Design (lexing, parsing, semantic validation), Graph & Pathfinding Algorithms (weighted A* orthogonal PCB routing), Fractal / Hierarchical Spatial Layout, Microfrontends & Web Components, Multi-Repository Ecosystem Orchestration, Context Engineering for AI Agents
- **Frontend & Visualization:** Astro 6 (Static & SSR), Web Workers, WebAssembly (Go/WASM runtime & multi-version isolation), Interactive Vector Graphics (50,000× SVG zoom/pan), Custom Elements, Playwright E2E Testing
- **Backend, Cloud & Infrastructure:** Cloudflare Workers, Cloudflare D1 (SQLite), Cloudflare R2 (private object storage), Cloudflare Zero Trust, Firebase Authentication (RS256 JWKS), Web Crypto API (`crypto.subtle`), Polar.sh (MoR billing, webhooks, HMAC-SHA256)
- **Developer Tooling & Delivery:** CLI & Package Manager Engineering (`~/.msp/`, symlinks, SHA-256 verification), Node `worker_threads`, Workit multi-repo management, Git (`stage`/`main` workflows, SSH-signed tags), Automated Technical Publishing (HTML + headless PDF)
